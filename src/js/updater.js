/**
 * AceGuide OTA 实时更新引擎（同时支持原生 Android APK 与 PWA）：
 * - 多源自动测速与容灾切换（优先国内安卓直连友好的 jsDelivr，其次 GitHub Pages / Raw）
 * - 场景库（scenes.json）、百科（glossary.json）、图片署名（credits.json）与新增图片热更新
 * - 通过 IndexedDB 持久化存储热更新数据包与新增图片 Blob，断网永久可用、无需重装 APK
 * - 检测整包 appVersion 大版本升级，提供 GitHub Releases 直链一键下载新版 APK
 */

const DB_NAME = 'aceguide_ota_db';
const DB_VERSION = 1;
const STORE_JSON = 'json_data';
const STORE_IMAGES = 'image_blobs';

const DEFAULT_MIRRORS = [
  'https://cdn.jsdelivr.net/gh/starGaojiahao/aceguide@main/',
  'https://stargaojiahao.github.io/aceguide/',
  'https://raw.githubusercontent.com/starGaojiahao/aceguide/main/',
];

const FETCH_TIMEOUT_MS = 9000;

function openDB() {
  return new Promise((resolve, reject) => {
    if (!('indexedDB' in window)) {
      reject(new Error('IndexedDB unavailable'));
      return;
    }
    const req = indexedDB.open(DB_NAME, DB_VERSION);
    req.onupgradeneeded = () => {
      const db = req.result;
      if (!db.objectStoreNames.contains(STORE_JSON)) db.createObjectStore(STORE_JSON);
      if (!db.objectStoreNames.contains(STORE_IMAGES)) db.createObjectStore(STORE_IMAGES);
    };
    req.onsuccess = () => resolve(req.result);
    req.onerror = () => reject(req.error);
  });
}

async function idbGet(storeName, key) {
  try {
    const db = await openDB();
    return await new Promise((resolve, reject) => {
      const tx = db.transaction(storeName, 'readonly');
      const req = tx.objectStore(storeName).get(key);
      req.onsuccess = () => resolve(req.result ?? null);
      req.onerror = () => reject(req.error);
    });
  } catch {
    return null;
  }
}

async function idbSet(storeName, key, val) {
  const db = await openDB();
  return await new Promise((resolve, reject) => {
    const tx = db.transaction(storeName, 'readwrite');
    tx.objectStore(storeName).put(val, key);
    tx.oncomplete = () => resolve();
    tx.onerror = () => reject(tx.error);
  });
}

async function idbClearAll() {
  const db = await openDB();
  return await new Promise((resolve, reject) => {
    const tx = db.transaction([STORE_JSON, STORE_IMAGES], 'readwrite');
    tx.objectStore(STORE_JSON).clear();
    tx.objectStore(STORE_IMAGES).clear();
    tx.oncomplete = () => resolve();
    tx.onerror = () => reject(tx.error);
  });
}

async function fetchWithTimeout(url, options = {}, timeoutMs = FETCH_TIMEOUT_MS) {
  const ctrl = new AbortController();
  const timer = setTimeout(() => ctrl.abort(), timeoutMs);
  try {
    const resp = await fetch(url, { ...options, cache: 'no-store', signal: ctrl.signal });
    if (!resp.ok) throw new Error(`HTTP ${resp.status}`);
    return resp;
  } finally {
    clearTimeout(timer);
  }
}

function compareSemver(a = '0.0.0', b = '0.0.0') {
  const pa = String(a).replace(/^v/i, '').split('.').map((n) => parseInt(n, 10) || 0);
  const pb = String(b).replace(/^v/i, '').split('.').map((n) => parseInt(n, 10) || 0);
  for (let i = 0; i < 3; i++) {
    if ((pa[i] || 0) > (pb[i] || 0)) return 1;
    if ((pa[i] || 0) < (pb[i] || 0)) return -1;
  }
  return 0;
}

const blobUrlCache = new Map();

export const updater = {
  isNativeApk() {
    return Boolean(window.Capacitor && typeof window.Capacitor.isNativePlatform === 'function' && window.Capacitor.isNativePlatform());
  },

  /**
   * 优先加载已热更新到 IndexedDB 的本地数据；若无则回退至 APK/PWA 内置打包数据。
   */
  async loadBundledAndOtaData() {
    const [bundledVersion, bundledScenes, bundledGlossary, bundledCredits] = await Promise.all([
      fetch('./data/version.json').then((r) => (r.ok ? r.json() : null)).catch(() => null),
      fetch('./data/scenes.json').then((r) => (r.ok ? r.json() : [])).catch(() => []),
      fetch('./data/glossary.json').then((r) => (r.ok ? r.json() : null)).catch(() => null),
      fetch('./assets/images/credits.json').then((r) => (r.ok ? r.json() : {})).catch(() => ({})),
    ]);

    const otaMeta = await idbGet(STORE_JSON, 'meta');
    const otaScenes = await idbGet(STORE_JSON, 'scenes');
    const otaGlossary = await idbGet(STORE_JSON, 'glossary');
    const otaCredits = await idbGet(STORE_JSON, 'credits');

    // 如果用户新安装了比之前 OTA 更新的 APK，则以新 APK 内置数据优先
    const useOta = Boolean(
      otaMeta &&
        Array.isArray(otaScenes) &&
        otaScenes.length > 0 &&
        (!bundledVersion || compareSemver(otaMeta.forAppVersion || '0.0.0', bundledVersion.appVersion) >= 0)
    );

    const activeScenes = useOta ? otaScenes : bundledScenes;
    const activeGlossary = useOta && otaGlossary ? otaGlossary : bundledGlossary;
    const activeCredits = useOta && otaCredits ? otaCredits : bundledCredits;

    // 还原通过 OTA 下载到 IndexedDB 的新增图片 Blob URL
    await this.hydrateOtaImageUrls(activeScenes);

    return {
      bundledVersion: bundledVersion || { appVersion: '1.2.0', dataVersion: 'builtin', sceneCount: bundledScenes.length },
      activeDataVersion: useOta ? otaMeta.dataVersion : bundledVersion?.dataVersion || 'builtin',
      usingOta: useOta,
      otaUpdatedAt: useOta ? otaMeta.updatedAt : null,
      scenes: activeScenes,
      glossary: activeGlossary,
      credits: activeCredits,
    };
  },

  async hydrateOtaImageUrls(scenes) {
    if (!Array.isArray(scenes)) return;
    for (const sc of scenes) {
      const lp = sc?.image?.localPath;
      if (!lp) continue;
      if (blobUrlCache.has(lp)) {
        sc.image.runtimeSrc = blobUrlCache.get(lp);
        continue;
      }
      const blob = await idbGet(STORE_IMAGES, lp);
      if (blob instanceof Blob) {
        const objUrl = URL.createObjectURL(blob);
        blobUrlCache.set(lp, objUrl);
        sc.image.runtimeSrc = objUrl;
      } else {
        sc.image.runtimeSrc = './' + lp.replace(/^\.\//, '');
      }
    }
  },

  /**
   * 自动轮询多镜像源获取远端最新 version.json
   */
  async checkForUpdates(bundledVersion, activeDataVersion) {
    const mirrors = (bundledVersion?.mirrors && bundledVersion.mirrors.length)
      ? bundledVersion.mirrors
      : DEFAULT_MIRRORS;

    let remote = null;
    let activeMirror = null;
    let lastError = null;

    const bust = `?t=${Date.now()}`;
    for (const base of mirrors) {
      try {
        const resp = await fetchWithTimeout(`${base}data/version.json${bust}`);
        const json = await resp.json();
        if (json && json.appVersion && json.dataVersion) {
          remote = json;
          activeMirror = base;
          break;
        }
      } catch (err) {
        lastError = err;
      }
    }

    if (!remote) {
      return {
        ok: false,
        error: lastError ? String(lastError.message || lastError) : '所有更新节点暂时无法连接',
      };
    }

    const hasAppUpdate = compareSemver(remote.appVersion, bundledVersion?.appVersion || '1.0.0') > 0;
    const hasDataUpdate = remote.dataVersion !== activeDataVersion;

    return {
      ok: true,
      mirror: activeMirror,
      remote,
      hasAppUpdate,
      hasDataUpdate,
    };
  },

  /**
   * 从可用镜像实时拉取最新 scenes.json、glossary.json、credits.json 及新增场景图，存入 IndexedDB
   */
  async applyDataHotUpdate(checkResult, currentScenes, onProgress) {
    const { mirror, remote } = checkResult;
    const bust = `?v=${encodeURIComponent(remote.dataVersion)}`;
    const report = (pct, text) => onProgress && onProgress(pct, text);

    report(10, '正在下载最新旅游场景与参数库...');
    const [scenesResp, glossaryResp, creditsResp] = await Promise.all([
      fetchWithTimeout(`${mirror}data/scenes.json${bust}`, {}, 15000),
      fetchWithTimeout(`${mirror}data/glossary.json${bust}`, {}, 15000),
      fetchWithTimeout(`${mirror}assets/images/credits.json${bust}`, {}, 15000).catch(() => null),
    ]);

    const newScenes = await scenesResp.json();
    const newGlossary = await glossaryResp.json();
    const newCredits = creditsResp ? await creditsResp.json() : {};

    if (!Array.isArray(newScenes) || newScenes.length === 0) {
      throw new Error('远端场景库数据为空，已中止更新以保护本地数据');
    }

    // 找出内置 APK 里尚未存在的新增场景图（避免重复下载已有本地图，节省流量）
    const existingSet = new Set((currentScenes || []).map((s) => s?.image?.localPath).filter(Boolean));
    const newImgPaths = [];
    for (const sc of newScenes) {
      const lp = sc?.image?.localPath;
      if (!lp) continue;
      if (!existingSet.has(lp)) {
        const alreadyCached = await idbGet(STORE_IMAGES, lp);
        if (!alreadyCached) newImgPaths.push(lp);
      }
    }

    if (newImgPaths.length > 0) {
      let done = 0;
      for (const lp of newImgPaths) {
        const pct = 30 + Math.round((done / newImgPaths.length) * 60);
        report(pct, `正在缓存新增实拍参考图 (${done + 1}/${newImgPaths.length})...`);
        try {
          const imgResp = await fetchWithTimeout(`${mirror}${lp.replace(/^\.\//, '')}`, {}, 15000);
          const blob = await imgResp.blob();
          await idbSet(STORE_IMAGES, lp, blob);
        } catch {
          // 单张图失败不阻塞文本参数热更新
        }
        done++;
      }
    }

    report(95, '正在写入手机本地离线数据库...');
    await Promise.all([
      idbSet(STORE_JSON, 'scenes', newScenes),
      idbSet(STORE_JSON, 'glossary', newGlossary),
      idbSet(STORE_JSON, 'credits', newCredits),
      idbSet(STORE_JSON, 'meta', {
        dataVersion: remote.dataVersion,
        forAppVersion: remote.appVersion,
        updatedAt: new Date().toISOString(),
        mirror,
      }),
    ]);

    await this.hydrateOtaImageUrls(newScenes);
    report(100, '热更新完成！');

    return {
      scenes: newScenes,
      glossary: newGlossary,
      credits: newCredits,
      dataVersion: remote.dataVersion,
    };
  },

  async resetToBundledData() {
    await idbClearAll();
    for (const url of blobUrlCache.values()) {
      try { URL.revokeObjectURL(url); } catch {}
    }
    blobUrlCache.clear();
  },
};

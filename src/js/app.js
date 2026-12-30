/**
 * AceGuide 主控制器 — 整合搜场景、3步问诊、详情抽屉、我的预设本、小白百科与 OTA 实时更新中心
 */

import { storage } from './storage.js';
import { cameraBridge } from './cameraBridge.js';
import { updater } from './updater.js';
import { createExploreController } from './search.js';
import { createWizardController } from './wizard.js';
import { createSceneDetailController } from './sceneDetail.js';
import { createPresetsController } from './presets.js';
import { createGlossaryController } from './glossary.js';

const SW_CACHE_NAME = 'aceguide-v1.3-offline-ota';

const state = {
  activeTab: 'explore',
  scenes: [],
  sceneMap: new Map(),
  glossary: null,
  credits: {},
  bundledVersion: { appVersion: '1.2.0', dataVersion: 'builtin', sceneCount: 50 },
  activeDataVersion: 'builtin',
  usingOta: false,
  otaUpdatedAt: null,
  updateCheck: { status: 'idle', result: null, error: null },
  hotUpdate: { running: false, pct: 0, text: '' },
  deferredInstallPrompt: null,
  isNative: updater.isNativeApk(),
  isStandalone:
    updater.isNativeApk() ||
    window.matchMedia('(display-mode: standalone)').matches ||
    window.navigator.standalone === true,
  cacheStats: { cached: 0, total: 75, syncing: false },
};

let exploreCtrl = null;
let wizardCtrl = null;
let detailCtrl = null;
let presetsCtrl = null;
let glossaryCtrl = null;

export function showToast(msg) {
  const el = document.getElementById('toast');
  if (!el) return;
  el.textContent = msg;
  el.classList.add('show');
  clearTimeout(showToast._timer);
  showToast._timer = setTimeout(() => el.classList.remove('show'), 2500);
}

function updateFavBadge() {
  const count = storage.getFavorites().length;
  const badge = document.getElementById('favCountBadge');
  if (!badge) return;
  if (count > 0) {
    badge.textContent = String(count);
    badge.classList.remove('hidden');
  } else {
    badge.classList.add('hidden');
  }
}

function updateHeaderUpdateIndicator() {
  const dot = document.getElementById('updateDot');
  const lbl = document.getElementById('pwaBtnLabel');
  const res = state.updateCheck.result;
  const hasAnyUpdate = Boolean(res && res.ok && (res.hasDataUpdate || res.hasAppUpdate));

  if (dot) dot.classList.toggle('hidden', !hasAnyUpdate);
  if (lbl) {
    if (hasAnyUpdate) lbl.textContent = '有更新';
    else if (state.deferredInstallPrompt && !state.isNative) lbl.textContent = '安装/更新';
    else lbl.textContent = '更新';
  }
}

function updateBrandSubtitle() {
  const sub = document.querySelector('.brand-sub');
  if (!sub) return;
  const cnt = state.scenes.length || 50;
  if (navigator.onLine) {
    sub.textContent = `${cnt} 场景 · v${state.bundledVersion.appVersion}${state.usingOta ? ' (已热更新)' : ''}`;
  } else {
    sub.innerHTML = `<span style="color:var(--accent);font-weight:700;">● 离线模式运行中 · ${cnt} 场景可用</span>`;
  }
}

function rerenderAllViews() {
  exploreCtrl?.render();
  wizardCtrl?.render();
  presetsCtrl?.render();
  glossaryCtrl?.render();
  updateBrandSubtitle();
}

function switchTab(tabName) {
  if (!['explore', 'wizard', 'presets', 'glossary'].includes(tabName)) tabName = 'explore';
  state.activeTab = tabName;
  document.querySelectorAll('.tab-item').forEach((btn) => {
    btn.classList.toggle('active', btn.dataset.tab === tabName);
  });
  document.querySelectorAll('.tab-view').forEach((view) => {
    view.classList.toggle('hidden', view.id !== `view-${tabName}`);
  });

  if (tabName === 'presets' && presetsCtrl) presetsCtrl.render();
  if (tabName === 'explore' && exploreCtrl) exploreCtrl.refreshCards();
  if (tabName === 'glossary' && glossaryCtrl) glossaryCtrl.render();

  window.scrollTo({ top: 0, behavior: 'instant' });
}

function openSceneById(sceneId) {
  const sc = state.sceneMap.get(sceneId);
  if (!sc || !detailCtrl) return;
  detailCtrl.open(sc);
}

function handleFavChange(added) {
  updateFavBadge();
  showToast(added ? '已收藏到「我的预设」' : '已取消收藏');
  if (state.activeTab === 'presets' && presetsCtrl) presetsCtrl.render();
  if (exploreCtrl) exploreCtrl.refreshCards();
}

async function runUpdateCheck(silent = false) {
  if (!navigator.onLine) {
    state.updateCheck = { status: 'error', result: null, error: '当前处于离线状态，联网后再检查更新' };
    if (!silent) {
      renderUpdateModal();
      showToast('当前无网络连接');
    }
    return;
  }

  state.updateCheck = { status: 'checking', result: null, error: null };
  if (!silent) renderUpdateModal();

  const res = await updater.checkForUpdates(state.bundledVersion, state.activeDataVersion);
  if (!res.ok) {
    state.updateCheck = { status: 'error', result: null, error: res.error };
    if (!silent) {
      renderUpdateModal();
      showToast('更新节点连接失败，请稍后重试');
    }
    return;
  }

  state.updateCheck = { status: 'done', result: res, error: null };
  updateHeaderUpdateIndicator();

  if (!silent) {
    renderUpdateModal();
    if (res.hasDataUpdate || res.hasAppUpdate) {
      showToast('发现新版本！可立即在线更新');
    } else {
      showToast('当前已是最新版本');
    }
  } else if (res.hasDataUpdate || res.hasAppUpdate) {
    showToast('发现 AceGuide 新版本，点右上角「有更新」升级');
  }
}

async function runHotUpdate(force = false) {
  let checkRes = state.updateCheck.result;
  if (!checkRes || !checkRes.ok) {
    await runUpdateCheck(false);
    checkRes = state.updateCheck.result;
  }
  if (!checkRes || !checkRes.ok) return;
  if (!force && !checkRes.hasDataUpdate) {
    showToast('当前场景库已是最新');
    return;
  }

  state.hotUpdate = { running: true, pct: 5, text: '正在连接高速更新节点...' };
  renderUpdateModal();

  try {
    const updated = await updater.applyDataHotUpdate(checkRes, state.scenes, (pct, text) => {
      state.hotUpdate = { running: true, pct, text };
      renderUpdateModal();
    });

    state.scenes = updated.scenes;
    state.sceneMap = new Map(updated.scenes.map((s) => [s.id, s]));
    state.glossary = updated.glossary;
    state.credits = updated.credits;
    state.activeDataVersion = updated.dataVersion;
    state.usingOta = true;
    state.otaUpdatedAt = new Date().toISOString();
    if (state.updateCheck.result) {
      state.updateCheck.result.hasDataUpdate = false;
    }

    state.hotUpdate = { running: false, pct: 100, text: '已完成热更新！' };
    updateHeaderUpdateIndicator();
    rerenderAllViews();
    renderUpdateModal();
    showToast(`场景库热更新完成（共 ${state.scenes.length} 个场景，已离线保存）！`);
  } catch (err) {
    state.hotUpdate = { running: false, pct: 0, text: '' };
    renderUpdateModal();
    showToast(`热更新失败：${err.message || err}`);
  }
}

async function triggerNativeInstall() {
  if (!state.deferredInstallPrompt) {
    openUpdateModal();
    return;
  }
  state.deferredInstallPrompt.prompt();
  const { outcome } = await state.deferredInstallPrompt.userChoice;
  if (outcome === 'accepted') {
    showToast('正在安装 AceGuide 到手机桌面...');
    document.getElementById('installBanner')?.classList.add('hidden');
  }
  state.deferredInstallPrompt = null;
  updateHeaderUpdateIndicator();
  if (document.getElementById('pwaModal')?.classList.contains('open')) {
    renderUpdateModal();
  }
}

async function inspectOfflineCache() {
  const total = 25 + state.scenes.length;
  if (!('caches' in window)) {
    state.cacheStats = { cached: 0, total, syncing: false };
    return state.cacheStats;
  }
  try {
    const keys = await caches.keys();
    let count = 0;
    for (const k of keys) {
      if (!k.startsWith('aceguide-')) continue;
      const cache = await caches.open(k);
      const entries = await cache.keys();
      count = Math.max(count, entries.length);
    }
    state.cacheStats = { cached: Math.min(count, total), total, syncing: false };
  } catch {
    state.cacheStats = { cached: 0, total, syncing: false };
  }
  return state.cacheStats;
}

async function warmUpAllOfflineAssets() {
  if (!('caches' in window) || !state.scenes.length) {
    showToast('当前环境不支持浏览器缓存');
    return;
  }
  state.cacheStats.syncing = true;
  renderUpdateModal();

  const coreUrls = [
    './',
    './index.html',
    './manifest.json',
    './assets/icons/icon.svg',
    './assets/icons/icon-192.png',
    './assets/icons/icon-512.png',
    './assets/icons/icon-maskable-512.png',
    './src/css/tokens.css',
    './src/css/base.css',
    './src/css/components.css',
    './src/js/app.js',
    './src/js/storage.js',
    './src/js/cameraBridge.js',
    './src/js/updater.js',
    './src/js/search.js',
    './src/js/wizard.js',
    './src/js/sceneDetail.js',
    './src/js/framingOverlay.js',
    './src/js/presets.js',
    './src/js/glossary.js',
    './data/camera_constraints.json',
    './data/version.json',
    './data/scenes.json',
    './data/glossary.json',
    './assets/images/credits.json',
    ...state.scenes.map((s) => './' + s.image.localPath.replace(/^\.\//, '')),
  ];

  const total = coreUrls.length;
  let done = 0;
  try {
    const cache = await caches.open(SW_CACHE_NAME);
    const chunk = 8;
    for (let i = 0; i < coreUrls.length; i += chunk) {
      const slice = coreUrls.slice(i, i + chunk);
      await Promise.allSettled(
        slice.map(async (u) => {
          const hit = await cache.match(u);
          if (!hit) await cache.add(u);
          done++;
        })
      );
      state.cacheStats = { cached: done, total, syncing: true };
      renderUpdateModal();
    }
    state.cacheStats = { cached: done, total, syncing: false };
    renderUpdateModal();
    showToast(`离线缓存已完成 (${done}/${total})，可放心断网旅游！`);
  } catch {
    state.cacheStats.syncing = false;
    renderUpdateModal();
    showToast('部分资源缓存失败，请确认网络畅通后重试');
  }
}

function closeUpdateModal() {
  const modal = document.getElementById('pwaModal');
  if (!modal) return;
  modal.classList.remove('open');
  modal.setAttribute('aria-hidden', 'true');
}

function renderUpdateModal() {
  const sheet = document.getElementById('pwaModalSheet');
  if (!sheet) return;

  const { cached, total, syncing } = state.cacheStats;
  const pct = total > 0 ? Math.min(100, Math.round((cached / total) * 100)) : 0;
  const isSecure = location.protocol === 'https:' || location.hostname === 'localhost' || location.hostname === '127.0.0.1';
  const canPrompt = Boolean(state.deferredInstallPrompt);
  const uc = state.updateCheck;
  const res = uc.result;
  const hu = state.hotUpdate;

  const mirrorLabel = res?.mirror
    ? res.mirror.includes('jsdelivr')
      ? 'jsDelivr 国内加速节点'
      : res.mirror.includes('github.io')
      ? 'GitHub Pages 节点'
      : 'GitHub Raw 节点'
    : '';

  let updateStatusHtml = '';
  if (uc.status === 'checking') {
    updateStatusHtml = `<div style="font-size:12.5px;color:var(--accent);margin:8px 0;">⏳ 正在自动测速并连接云端检查最新版本...</div>`;
  } else if (uc.status === 'error') {
    updateStatusHtml = `<div style="font-size:12px;color:#ff8082;margin:8px 0;">⚠️ 检查失败：${uc.error}</div>`;
  } else if (uc.status === 'done' && res) {
    const notes = (res.remote.releaseNotes || []).map((n) => `<li>${n}</li>`).join('');
    if (res.hasDataUpdate || res.hasAppUpdate) {
      updateStatusHtml = `
        <div style="margin:8px 0;padding:10px;border-radius:10px;background:var(--accent-soft);border:1px solid var(--accent-border);">
          <div style="font-size:13px;font-weight:800;color:var(--accent);">
            🎉 发现新版本！（云端 App v${res.remote.appVersion} · ${res.remote.sceneCount} 个场景）
          </div>
          <div style="font-size:11px;color:var(--text-secondary);margin-top:2px;">已连通：${mirrorLabel}</div>
          ${notes ? `<ul style="margin:6px 0 0;padding-left:18px;font-size:12px;color:var(--text-primary);">${notes}</ul>` : ''}
          <div style="display:flex;flex-direction:column;gap:8px;margin-top:10px;">
            ${
              res.hasDataUpdate
                ? `<button class="btn btn-primary btn-block" id="hotUpdateNowBtn" ${hu.running ? 'disabled' : ''}>
                    ⚡ 立即热更新场景库与图片（免重装 APK）
                  </button>`
                : ''
            }
            ${
              res.hasAppUpdate
                ? `<a class="btn btn-secondary btn-block" href="${res.remote.apkDownloadUrl}" target="_blank" rel="noopener" style="text-decoration:none;">
                    📦 下载新版安卓 APK 安装包 (v${res.remote.appVersion})
                  </a>`
                : ''
            }
          </div>
        </div>
      `;
    } else {
      updateStatusHtml = `
        <div style="margin:8px 0;padding:9px 10px;border-radius:10px;background:var(--success-soft);border:1px solid rgba(45,212,136,0.35);font-size:12px;color:var(--success);">
          ✅ 当前已是最新版（App v${res.remote.appVersion} · 场景库 ${res.remote.dataVersion}）
          <div style="font-size:11px;color:var(--text-secondary);margin-top:2px;">已连通：${mirrorLabel}</div>
        </div>
      `;
    }
  }

  sheet.innerHTML = `
    <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:12px;">
      <div style="font-size:16px;font-weight:800;">🔄 实时更新与离线中心</div>
      <button class="icon-btn" id="closePwaModalBtn" aria-label="关闭">✕</button>
    </div>

    <!-- 1. 在线实时热更新与 APK 升级 -->
    <div style="padding:12px;border-radius:14px;background:var(--bg-surface-2);border:1px solid var(--accent-border);margin-bottom:12px;">
      <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;">
        <span style="font-size:13.5px;font-weight:800;">☁️ 实时下载更新（免重装热同步）</span>
        <span class="spec-chip highlight">v${state.bundledVersion.appVersion}</span>
      </div>
      <div style="font-size:11.5px;color:var(--text-secondary);margin-top:4px;">
        当前场景库：<code>${state.activeDataVersion}</code>（${state.scenes.length} 场景 · ${state.usingOta ? '已应用在线热更新' : 'APK/内置出厂包'}）
      </div>

      ${updateStatusHtml}

      ${
        hu.running
          ? `<div style="margin:8px 0;">
              <div style="font-size:12px;color:var(--accent);margin-bottom:4px;">${hu.text} (${hu.pct}%)</div>
              <div class="progress-track"><div class="progress-fill" style="width:${hu.pct}%"></div></div>
            </div>`
          : ''
      }

      <div style="display:flex;gap:8px;margin-top:10px;">
        <button class="btn btn-primary btn-sm" id="checkUpdateBtn" style="flex:1;" ${uc.status === 'checking' || hu.running ? 'disabled' : ''}>
          ${uc.status === 'checking' ? '检查中...' : '立即检查更新'}
        </button>
        <button class="btn btn-secondary btn-sm" id="forceSyncBtn" ${hu.running ? 'disabled' : ''}>
          强制同步场景库
        </button>
      </div>

      <div style="display:flex;justify-content:space-between;align-items:center;margin-top:10px;padding-top:8px;border-top:1px solid var(--border-subtle);font-size:11.5px;">
        <a href="${state.bundledVersion.apkDownloadUrl || 'https://github.com/starGaojiahao/aceguide/releases/latest'}" target="_blank" rel="noopener" style="color:var(--info);text-decoration:none;font-weight:600;">
          📦 前往下载最新直链 APK ↗
        </a>
        ${
          state.usingOta
            ? `<button id="resetOtaBtn" style="color:var(--text-muted);font-size:11.5px;text-decoration:underline;">恢复内置出厂数据</button>`
            : `<span style="color:var(--text-muted);">新增场景无需重装 APK</span>`
        }
      </div>
    </div>

    <!-- 2. 运行形态与离线缓存状态 -->
    ${
      state.isNative
        ? `<div style="padding:12px;border-radius:14px;background:var(--bg-surface-2);border:1px solid rgba(45,212,136,0.4);margin-bottom:10px;">
            <div style="font-size:13px;font-weight:700;color:var(--success);">✅ 当前正在原生 Android APK 中离线运行</div>
            <div style="font-size:12px;color:var(--text-secondary);margin-top:4px;">内置 50 个场景与高清参考图已全部保存在本机，热更新后的新场景也会自动持久化存入手机离线数据库。</div>
          </div>`
        : `<div style="padding:12px;border-radius:14px;background:var(--bg-surface-2);border:1px solid var(--border-subtle);margin-bottom:10px;">
            <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:6px;">
              <span style="font-size:13px;font-weight:700;">✈️ 网页 / PWA 离线缓存包</span>
              <span class="spec-chip ${pct >= 98 ? 'highlight' : ''}">${cached} / ${total} 项 (${pct}%)</span>
            </div>
            <div class="progress-track"><div class="progress-fill" style="width:${pct}%"></div></div>
            <div style="display:flex;gap:8px;margin-top:10px;">
              ${
                canPrompt
                  ? `<button class="btn btn-primary btn-sm" id="modalInstallNowBtn" style="flex:1;">装到手机桌面</button>`
                  : ''
              }
              <button class="btn btn-secondary btn-sm" id="warmCacheBtn" style="flex:1;" ${syncing || !isSecure ? 'disabled style="opacity:0.6"' : ''}>
                ${syncing ? `缓存中 (${cached}/${total})...` : pct >= 98 ? '刷新离线缓存' : '一键离线缓存 (4.2MB)'}
              </button>
            </div>
          </div>`
    }

    <div style="font-size:11px;color:var(--text-muted);text-align:center;">
      AceGuide v${state.bundledVersion.appVersion} · 专为一代 Insta360 Ace Pro 打造 · 收藏与笔记本地永不丢失
    </div>
  `;

  sheet.querySelector('#closePwaModalBtn')?.addEventListener('click', closeUpdateModal);
  sheet.querySelector('#checkUpdateBtn')?.addEventListener('click', () => runUpdateCheck(false));
  sheet.querySelector('#hotUpdateNowBtn')?.addEventListener('click', () => runHotUpdate(false));
  sheet.querySelector('#forceSyncBtn')?.addEventListener('click', () => runHotUpdate(true));
  sheet.querySelector('#modalInstallNowBtn')?.addEventListener('click', () => triggerNativeInstall());
  sheet.querySelector('#warmCacheBtn')?.addEventListener('click', () => warmUpAllOfflineAssets());
  sheet.querySelector('#resetOtaBtn')?.addEventListener('click', async () => {
    await updater.resetToBundledData();
    const loaded = await updater.loadBundledAndOtaData();
    state.scenes = loaded.scenes;
    state.sceneMap = new Map(loaded.scenes.map((s) => [s.id, s]));
    state.glossary = loaded.glossary;
    state.credits = loaded.credits;
    state.activeDataVersion = loaded.activeDataVersion;
    state.usingOta = false;
    rerenderAllViews();
    renderUpdateModal();
    showToast('已恢复内置出厂场景库');
  });
}

async function openUpdateModal() {
  const modal = document.getElementById('pwaModal');
  if (!modal) return;
  if (!state.isNative) await inspectOfflineCache();
  renderUpdateModal();
  modal.classList.add('open');
  modal.setAttribute('aria-hidden', 'false');
}

function bindGlobalEvents() {
  document.querySelectorAll('.tab-item').forEach((btn) => {
    btn.addEventListener('click', () => switchTab(btn.dataset.tab));
  });

  document.getElementById('modelBadge')?.addEventListener('click', () => {
    const cap = cameraBridge.getCapabilitySummary();
    showToast(`一代 Ace Pro 参数已锁定 · ${cap.supported ? '原生直连就绪' : '离线手势引导'}`);
  });

  window.addEventListener('beforeinstallprompt', (e) => {
    e.preventDefault();
    state.deferredInstallPrompt = e;
    if (!state.isNative) {
      document.getElementById('installBanner')?.classList.remove('hidden');
    }
    updateHeaderUpdateIndicator();
  });

  window.addEventListener('appinstalled', () => {
    state.isStandalone = true;
    state.deferredInstallPrompt = null;
    document.getElementById('installBanner')?.classList.add('hidden');
    updateHeaderUpdateIndicator();
    showToast('AceGuide 已成功安装到手机桌面！');
  });

  document.getElementById('installBtn')?.addEventListener('click', () => triggerNativeInstall());
  document.getElementById('pwaStatusBtn')?.addEventListener('click', () => openUpdateModal());
  document.getElementById('pwaModal')?.addEventListener('click', (e) => {
    if (e.target.id === 'pwaModal') closeUpdateModal();
  });

  window.addEventListener('online', () => {
    updateBrandSubtitle();
    showToast('已恢复网络连接');
  });
  window.addEventListener('offline', () => {
    updateBrandSubtitle();
    showToast('已切换离线模式，全部场景与参考图照常可用！');
  });

  window.addEventListener('hashchange', () => {
    const h = location.hash.replace('#', '');
    if (['explore', 'wizard', 'presets', 'glossary'].includes(h)) {
      switchTab(h);
    }
  });
}

async function init() {
  bindGlobalEvents();
  updateFavBadge();

  try {
    const loaded = await updater.loadBundledAndOtaData();
    state.bundledVersion = loaded.bundledVersion;
    state.activeDataVersion = loaded.activeDataVersion;
    state.usingOta = loaded.usingOta;
    state.otaUpdatedAt = loaded.otaUpdatedAt;
    state.scenes = loaded.scenes;
    state.sceneMap = new Map(loaded.scenes.map((s) => [s.id, s]));
    state.glossary = loaded.glossary;
    state.credits = loaded.credits;
  } catch (err) {
    console.error('数据加载失败:', err);
  }

  detailCtrl = createSceneDetailController({
    drawerEl: document.getElementById('detailDrawer'),
    innerEl: document.getElementById('detailInner'),
    getCredits: () => state.credits,
    onFavChange: handleFavChange,
    showToast,
  });

  exploreCtrl = createExploreController({
    container: document.getElementById('view-explore'),
    getScenes: () => state.scenes,
    onOpenScene: openSceneById,
    onOpenWizard: () => switchTab('wizard'),
    onFavChange: handleFavChange,
  });

  wizardCtrl = createWizardController({
    container: document.getElementById('view-wizard'),
    getScenes: () => state.scenes,
    onOpenScene: openSceneById,
  });

  presetsCtrl = createPresetsController({
    container: document.getElementById('view-presets'),
    getScenes: () => state.scenes,
    onOpenScene: openSceneById,
    onFavChange: handleFavChange,
    showToast,
  });

  glossaryCtrl = createGlossaryController({
    container: document.getElementById('view-glossary'),
    getGlossary: () => state.glossary,
  });

  rerenderAllViews();

  const initHash = location.hash.replace('#', '');
  if (['wizard', 'presets', 'glossary'].includes(initHash)) {
    switchTab(initHash);
  }

  if (!state.isNative && 'serviceWorker' in navigator && location.protocol !== 'file:') {
    navigator.serviceWorker.register('./sw.js').catch(() => {});
  }

  // 启动 2.5 秒后静默检查一次云端更新（不打扰首屏加载）
  if (navigator.onLine) {
    setTimeout(() => runUpdateCheck(true), 2500);
  }
}

init();

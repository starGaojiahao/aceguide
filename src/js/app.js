/**
 * AceGuide 主控制器 — 整合搜场景、3步问诊、详情抽屉、我的预设本与小白百科
 */

import { storage } from './storage.js';
import { cameraBridge } from './cameraBridge.js';
import { createExploreController } from './search.js';
import { createWizardController } from './wizard.js';
import { createSceneDetailController } from './sceneDetail.js';
import { createPresetsController } from './presets.js';
import { createGlossaryController } from './glossary.js';

const state = {
  activeTab: 'explore',
  scenes: [],
  sceneMap: new Map(),
  glossary: null,
  credits: {},
  deferredInstallPrompt: null,
  isStandalone: window.matchMedia('(display-mode: standalone)').matches || window.navigator.standalone === true,
  cacheStats: { cached: 0, total: 73, syncing: false },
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
  showToast._timer = setTimeout(() => el.classList.remove('show'), 2200);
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
    document.getElementById('installBanner')?.classList.remove('hidden');
    const lbl = document.getElementById('pwaBtnLabel');
    if (lbl) lbl.textContent = '一键安装';
  });

  window.addEventListener('appinstalled', () => {
    state.isStandalone = true;
    state.deferredInstallPrompt = null;
    document.getElementById('installBanner')?.classList.add('hidden');
    const lbl = document.getElementById('pwaBtnLabel');
    if (lbl) lbl.textContent = '已安装';
    showToast('AceGuide 已成功安装到手机桌面！');
  });

  document.getElementById('installBtn')?.addEventListener('click', () => triggerNativeInstall());
  document.getElementById('pwaStatusBtn')?.addEventListener('click', () => openPwaModal());
  document.getElementById('pwaModal')?.addEventListener('click', (e) => {
    if (e.target.id === 'pwaModal') closePwaModal();
  });

  if (state.isStandalone) {
    const lbl = document.getElementById('pwaBtnLabel');
    if (lbl) lbl.textContent = '离线就绪';
  }

  // 实时监测网络状态，让用户在离线旅途中直观知道 App 依然满血可用
  const updateNetStatus = () => {
    const sub = document.querySelector('.brand-sub');
    if (!sub) return;
    if (navigator.onLine) {
      sub.textContent = '50 场景 · 已支持离线';
    } else {
      sub.innerHTML = '<span style="color:var(--accent);font-weight:700;">● 离线模式运行中 · 50 场景可用</span>';
    }
  };
  window.addEventListener('online', () => {
    updateNetStatus();
    showToast('已恢复网络连接');
  });
  window.addEventListener('offline', () => {
    updateNetStatus();
    showToast('已切换离线模式，50 个场景与参考图照常可用！');
  });
  updateNetStatus();

  // 支持浏览器返回键或 hash 跳转
  window.addEventListener('hashchange', () => {
    const h = location.hash.replace('#', '');
    if (['explore', 'wizard', 'presets', 'glossary'].includes(h)) {
      switchTab(h);
    }
  });
}

async function triggerNativeInstall() {
  if (!state.deferredInstallPrompt) {
    openPwaModal();
    return;
  }
  state.deferredInstallPrompt.prompt();
  const { outcome } = await state.deferredInstallPrompt.userChoice;
  if (outcome === 'accepted') {
    showToast('正在安装 AceGuide 到手机桌面...');
    document.getElementById('installBanner')?.classList.add('hidden');
  }
  state.deferredInstallPrompt = null;
  if (document.getElementById('pwaModal')?.classList.contains('open')) {
    renderPwaModal();
  }
}

async function inspectOfflineCache() {
  const total = 23 + state.scenes.length;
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
    showToast('当前环境不支持离线缓存（需 HTTPS 或 localhost 访问）');
    return;
  }
  state.cacheStats.syncing = true;
  renderPwaModal();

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
    './src/js/search.js',
    './src/js/wizard.js',
    './src/js/sceneDetail.js',
    './src/js/framingOverlay.js',
    './src/js/presets.js',
    './src/js/glossary.js',
    './data/camera_constraints.json',
    './data/scenes.json',
    './data/glossary.json',
    './assets/images/credits.json',
    ...state.scenes.map((s) => './' + s.image.localPath.replace(/^\.\//, '')),
  ];

  const total = coreUrls.length;
  let done = 0;
  try {
    const cache = await caches.open('aceguide-v1.2-offline-50scenes');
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
      renderPwaModal();
    }
    state.cacheStats = { cached: done, total, syncing: false };
    renderPwaModal();
    showToast(`离线缓存已完成 (${done}/${total})，现在可放心断网旅游！`);
  } catch {
    state.cacheStats.syncing = false;
    renderPwaModal();
    showToast('部分资源缓存失败，请确认网络畅通后重试');
  }
}

function closePwaModal() {
  const modal = document.getElementById('pwaModal');
  if (!modal) return;
  modal.classList.remove('open');
  modal.setAttribute('aria-hidden', 'true');
}

function renderPwaModal() {
  const sheet = document.getElementById('pwaModalSheet');
  if (!sheet) return;
  const { cached, total, syncing } = state.cacheStats;
  const pct = total > 0 ? Math.min(100, Math.round((cached / total) * 100)) : 0;
  const isSecure = location.protocol === 'https:' || location.hostname === 'localhost' || location.hostname === '127.0.0.1';
  const canPrompt = Boolean(state.deferredInstallPrompt);

  sheet.innerHTML = `
    <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:12px;">
      <div style="font-size:16px;font-weight:800;">📲 安卓 Chrome 安装与离线状态</div>
      <button class="icon-btn" id="closePwaModalBtn" aria-label="关闭">✕</button>
    </div>

    <!-- 1. 桌面安装状态 -->
    <div style="padding:12px;border-radius:14px;background:var(--bg-surface-2);border:1px solid ${state.isStandalone ? 'rgba(45,212,136,0.45)' : 'var(--accent-border)'};margin-bottom:12px;">
      ${
        state.isStandalone
          ? `<div style="font-size:13.5px;font-weight:700;color:var(--success);">✅ 已以独立桌面 App 模式运行</div>
             <div style="font-size:12px;color:var(--text-secondary);margin-top:4px;">以后直接从手机桌面点击 AceGuide 图标即可全屏秒开！</div>`
          : canPrompt
          ? `<div style="font-size:13.5px;font-weight:700;color:var(--accent);margin-bottom:8px;">✨ 检测到当前浏览器支持一键安装</div>
             <button class="btn btn-primary btn-block" id="modalInstallNowBtn">立即安装 AceGuide 到手机桌面</button>`
          : !isSecure
          ? `<div style="font-size:13px;font-weight:700;color:#ff8082;">⚠️ 当前为局域网 HTTP 预览模式</div>
             <div style="font-size:12px;color:var(--text-secondary);margin-top:4px;">安卓 Chrome 要求通过 <strong>HTTPS 网址</strong>（如 GitHub Pages / Netlify Drop / Cloudflare Pages）访问，才会启用「安装到桌面」和「彻底离线缓存」。</div>`
          : `<div style="font-size:13px;font-weight:700;color:var(--accent);margin-bottom:6px;">安卓 Chrome 手动 3 步装到桌面：</div>
             <ol style="margin:0;padding-left:18px;font-size:12.5px;color:var(--text-secondary);line-height:1.65;">
               <li>点击 Chrome 浏览器右上角 <strong>⋮（三个点）</strong> 菜单</li>
               <li>点击 <strong>「添加到主屏幕」</strong> 或 <strong>「安装应用」</strong></li>
               <li>点击 <strong>「安装」</strong>，桌面即出现 AceGuide 图标（全屏无地址栏）</li>
             </ol>`
      }
    </div>

    <!-- 2. 离线缓存体检 -->
    <div style="padding:12px;border-radius:14px;background:var(--bg-surface-2);border:1px solid var(--border-subtle);margin-bottom:12px;">
      <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:6px;">
        <span style="font-size:13px;font-weight:700;">✈️ 旅途断网离线缓存包</span>
        <span class="spec-chip ${pct >= 98 ? 'highlight' : ''}">${cached} / ${total} 项 (${pct}%)</span>
      </div>
      <div class="progress-track">
        <div class="progress-fill" style="width:${pct}%"></div>
      </div>
      <div style="font-size:12px;color:var(--text-secondary);margin:8px 0 10px;">
        ${
          !isSecure
            ? '部署到 HTTPS 网址后即可把全部 50 个场景与 50 张高清参考图（约 4.2MB）离线存入手机。'
            : pct >= 98
            ? '✅ 全部 50 个场景与 50 张高清参考图已安全存入本机，飞行模式/山区无网 100% 秒开！'
            : '点击下方按钮一次性把 50 个场景和全部 50 张参考图下载进本机离线缓存（仅约 4.2MB）。'
        }
      </div>
      <button class="btn ${pct >= 98 ? 'btn-secondary' : 'btn-primary'} btn-block" id="warmCacheBtn" ${syncing || !isSecure ? 'disabled style="opacity:0.6"' : ''}>
        ${syncing ? `正在下载离线包 (${cached}/${total})...` : pct >= 98 ? '重新校验 / 刷新离线缓存' : '一键下载全部 50 场景离线包 (4.2MB)'}
      </button>
    </div>

    <div style="font-size:11.5px;color:var(--text-muted);text-align:center;">
      AceGuide v1.1 · 专为一代 Insta360 Ace Pro 打造 · 收藏与笔记全存本机
    </div>
  `;

  sheet.querySelector('#closePwaModalBtn')?.addEventListener('click', closePwaModal);
  sheet.querySelector('#modalInstallNowBtn')?.addEventListener('click', () => triggerNativeInstall());
  sheet.querySelector('#warmCacheBtn')?.addEventListener('click', () => warmUpAllOfflineAssets());
}

async function openPwaModal() {
  const modal = document.getElementById('pwaModal');
  if (!modal) return;
  await inspectOfflineCache();
  renderPwaModal();
  modal.classList.add('open');
  modal.setAttribute('aria-hidden', 'false');
}

async function init() {
  bindGlobalEvents();
  updateFavBadge();

  try {
    const [scenesResp, glossaryResp, creditsResp] = await Promise.all([
      fetch('./data/scenes.json'),
      fetch('./data/glossary.json'),
      fetch('./assets/images/credits.json').catch(() => null),
    ]);

    if (scenesResp.ok) {
      state.scenes = await scenesResp.json();
      state.sceneMap = new Map(state.scenes.map((s) => [s.id, s]));
    }
    if (glossaryResp.ok) {
      state.glossary = await glossaryResp.json();
    }
    if (creditsResp && creditsResp.ok) {
      state.credits = await creditsResp.json();
    }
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

  exploreCtrl.render();
  wizardCtrl.render();
  presetsCtrl.render();
  glossaryCtrl.render();

  // 支持 PWA shortcut 直接打开对应 Tab
  const initHash = location.hash.replace('#', '');
  if (['wizard', 'presets', 'glossary'].includes(initHash)) {
    switchTab(initHash);
  }

  if ('serviceWorker' in navigator && location.protocol !== 'file:') {
    navigator.serviceWorker.register('./sw.js').catch(() => {});
  }
}

init();

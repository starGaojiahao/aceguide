/**
 * 场景详情全屏抽屉（M4 核心模块）：
 * - 实拍参考图 + 7 种实时可切换构图辅助线叠加器
 * - 仿真 Ace Pro 屏幕参数卡（小白极简 / 进阶微调一键切换）
 * - 真机四向滑动步进勾选清单（记住勾选状态）
 * - 新手踩雷警告 + 定制机位 SVG 图解 + 3 步运镜口诀
 * - 个人参数微调笔记 + 开源图片署名信息 + CameraBridge 提示
 */

import { storage } from './storage.js';
import { cameraBridge } from './cameraBridge.js';
import { OVERLAY_OPTIONS, GESTURE_META, renderOverlaySVG, renderPositionSVG } from './framingOverlay.js';

export function createSceneDetailController({ drawerEl, innerEl, getCredits, onFavChange, showToast }) {
  let currentScene = null;
  let activeOverlay = 'thirds';
  let detailMode = storage.getDetailMode();

  function close() {
    drawerEl.classList.remove('open');
    drawerEl.setAttribute('aria-hidden', 'true');
    document.body.style.overflow = '';
    currentScene = null;
  }

  function buildCopyText(sc) {
    const qp = sc.quickParams;
    const ap = sc.advancedParams;
    const spec = qp.fps ? `${qp.resolution} ${qp.fps}fps (${qp.aspectRatio})` : `${qp.resolution} (${qp.aspectRatio})`;
    return [
      `【Ace Pro 一代参数 · ${sc.title}】`,
      `模式：${qp.mode}`,
      `规格：${spec}`,
      `视角 FOV：${qp.fov}`,
      `防抖：${qp.stabilization}`,
      `色彩/锐度：${ap.colorProfile} / 锐度${ap.sharpness}`,
      `曝光EV：${ap.ev} | 白平衡：${ap.whiteBalance}`,
      `音频：${ap.audio} | 曝光预设：${ap.exposurePreset}`,
      ap.activeHdr ? `★ 4K30 自动触发 Active HDR` : '',
      ap.facePriority ? `★ 开启人脸优先测光` : '',
      ap.underwaterMode ? `★ 开启水下模式` : '',
      `构图要点：${sc.framing.compositionTitle}`,
    ]
      .filter(Boolean)
      .join('\n');
  }

  function render() {
    if (!currentScene) return;
    const sc = currentScene;
    const qp = sc.quickParams;
    const ap = sc.advancedParams;
    const isFav = storage.isFavorite(sc.id);
    const checkedSteps = new Set(storage.getCheckedSteps(sc.id));
    const userNote = storage.getNote(sc.id);
    const creditsMap = getCredits() || {};
    const credit = creditsMap[sc.id];
    const specLabel = qp.fps ? `${qp.resolution} / ${qp.fps}fps` : `${qp.resolution} 拍照`;
    const cap = cameraBridge.getCapabilitySummary();

    const specialTags = [];
    if (ap.activeHdr) specialTags.push('Active HDR 自动开启');
    if (ap.facePriority) specialTags.push('人脸优先测光 ON');
    if (ap.underwaterMode) specialTags.push('水下模式 ON');
    if (ap.clarityZoom && !ap.clarityZoom.startsWith('无需') && !ap.clarityZoom.startsWith('不适用')) {
      specialTags.push('2x 清晰变焦');
    }

    innerEl.innerHTML = `
      <div class="detail-topbar">
        <button class="icon-btn" id="detailCloseBtn" aria-label="返回">←</button>
        <div class="detail-topbar-title">${sc.title}</div>
        <button class="icon-btn" id="detailCopyBtn" title="复制参数文字">📋</button>
        <button class="icon-btn" id="detailFavBtn" style="color:${isFav ? 'var(--accent)' : 'var(--text-primary)'};border-color:${isFav ? 'var(--accent-border)' : 'var(--border-subtle)'};" title="收藏场景">
          ${isFav ? '★' : '☆'}
        </button>
      </div>

      <div class="detail-scroll">
        <!-- 1. 交互式构图取景器 -->
        <div class="panel">
          <div class="panel-head">
            <div class="panel-title">📐 取景构图参考 · 实拍示范</div>
            <span class="spec-chip">${sc.lighting}</span>
          </div>
          <div class="viewfinder-box" id="viewfinderBox">
            <img class="viewfinder-img" src="${sc.image.runtimeSrc || './' + sc.image.localPath}" alt="${sc.image.alt}" />
            <div id="overlayHost">${renderOverlaySVG(activeOverlay)}</div>
          </div>
          <div class="overlay-controls no-scrollbar" id="overlayControls">
            ${OVERLAY_OPTIONS.map(
              (o) => `<button class="chip soft ${activeOverlay === o.id ? 'active' : ''}" data-ov="${o.id}">${o.label}</button>`
            ).join('')}
          </div>
          <div style="margin-top:10px;font-size:13.5px;font-weight:700;color:var(--accent);">
            ${sc.framing.compositionTitle}
          </div>
          <ul style="margin:6px 0 0;padding-left:18px;font-size:12.5px;color:var(--text-secondary);">
            ${sc.framing.tips.map((t) => `<li style="margin-bottom:4px;">${t}</li>`).join('')}
          </ul>
          ${
            credit
              ? `<div style="margin-top:8px;font-size:10.5px;color:var(--text-muted);display:flex;justify-content:space-between;gap:8px;flex-wrap:wrap;">
                  <span>样片来源：Wikimedia Commons (${credit.license || 'CC'})</span>
                  <span>${credit.author ? `作者：${credit.author}` : ''}</span>
                </div>`
              : ''
          }
        </div>

        <!-- 2. 仿真 Ace Pro 一代相机参数配置卡 -->
        <div class="panel">
          <div class="panel-head">
            <div class="panel-title">🎛️ Ace Pro 一代参数卡</div>
            <div class="segmented" id="modeSegmented">
              <button class="seg-btn ${detailMode === 'simple' ? 'active' : ''}" data-dmode="simple">小白极简</button>
              <button class="seg-btn ${detailMode === 'advanced' ? 'active' : ''}" data-dmode="advanced">进阶全参数</button>
            </div>
          </div>

          <div class="ace-screen-box">
            <div class="ace-screen-statusbar">
              <span class="ace-mode-pill">● ${qp.mode}</span>
              <span>${specLabel} · ${qp.aspectRatio}</span>
            </div>

            <div class="param-grid">
              <div class="param-cell accent">
                <div class="param-label">拍摄模式</div>
                <div class="param-val">${qp.mode}</div>
              </div>
              <div class="param-cell accent">
                <div class="param-label">分辨率 & 帧率</div>
                <div class="param-val">${specLabel}</div>
              </div>
              <div class="param-cell">
                <div class="param-label">画面比例</div>
                <div class="param-val">${qp.aspectRatio}</div>
              </div>
              <div class="param-cell">
                <div class="param-label">视角 (FOV)</div>
                <div class="param-val">${qp.fov}</div>
              </div>
              <div class="param-cell">
                <div class="param-label">FlowState 防抖</div>
                <div class="param-val">${qp.stabilization}</div>
              </div>
              <div class="param-cell ${ap.ev !== '0' ? 'accent' : ''}">
                <div class="param-label">曝光补偿 (EV)</div>
                <div class="param-val">${ap.ev}</div>
              </div>
            </div>

            ${
              specialTags.length
                ? `<div style="display:flex;flex-wrap:wrap;gap:6px;margin-top:10px;">
                    ${specialTags.map((t) => `<span class="spec-chip highlight">✓ ${t}</span>`).join('')}
                  </div>`
                : ''
            }

            ${
              detailMode === 'advanced'
                ? `
                  <div class="adv-param-list">
                    <div class="param-cell"><div class="param-label">曝光模式</div><div class="param-val">${ap.exposureMode}</div></div>
                    <div class="param-cell"><div class="param-label">ISO 上限</div><div class="param-val">${ap.isoMax}</div></div>
                    <div class="param-cell"><div class="param-label">快门速度</div><div class="param-val">${ap.shutter}</div></div>
                    <div class="param-cell"><div class="param-label">白平衡</div><div class="param-val">${ap.whiteBalance}</div></div>
                    <div class="param-cell"><div class="param-label">色彩配置</div><div class="param-val">${ap.colorProfile}</div></div>
                    <div class="param-cell"><div class="param-label">内置滤镜</div><div class="param-val">${ap.filter}</div></div>
                    <div class="param-cell"><div class="param-label">锐度</div><div class="param-val">${ap.sharpness}</div></div>
                    <div class="param-cell"><div class="param-label">音频收音</div><div class="param-val">${ap.audio}</div></div>
                    <div class="param-cell"><div class="param-label">曝光预设</div><div class="param-val">${ap.exposurePreset}</div></div>
                    <div class="param-cell"><div class="param-label">2x 清晰变焦</div><div class="param-val">${ap.clarityZoom || '按需'}</div></div>
                  </div>
                `
                : `<div style="margin-top:10px;font-size:12px;color:var(--text-secondary);">
                    其余项保持自动即可；重点提示：${ap.extraSwitch || '按下方手势步骤逐项勾选即可开拍'}
                  </div>`
            }
          </div>

          <ul class="reason-list">
            ${sc.paramReasons.map((r) => `<li>${r}</li>`).join('')}
          </ul>
        </div>

        <!-- 3. 真机四向滑动步进勾选清单 -->
        <div class="panel">
          <div class="panel-head">
            <div class="panel-title">👆 真机调参步骤（点一项勾一项）</div>
            <button class="btn btn-secondary btn-sm" id="resetStepsBtn">重置勾选</button>
          </div>
          <div class="step-list" id="menuStepList">
            ${sc.menuSteps
              .map((st, idx) => {
                const gm = GESTURE_META[st.gesture] || { icon: '→', short: '操作' };
                const isDone = checkedSteps.has(idx);
                return `
                  <div class="step-item ${isDone ? 'checked' : ''}" data-step-idx="${idx}">
                    <div class="step-check">${isDone ? '✓' : ''}</div>
                    <div style="flex:1;min-width:0;">
                      <div class="step-gesture-tag">${gm.icon} ${st.label}</div>
                      <div class="step-action">${st.action}</div>
                    </div>
                  </div>
                `;
              })
              .join('')}
          </div>
          <div style="margin-top:10px;padding:8px 10px;border-radius:10px;background:var(--bg-app);border:1px solid var(--border-subtle);font-size:11.5px;color:var(--text-muted);display:flex;justify-content:space-between;align-items:center;gap:8px;">
            <span>${cap.title}</span>
            <button class="btn btn-secondary btn-sm" id="bridgeSyncBtn">${cap.supported ? '下发到相机' : '为什么手动滑?'}</button>
          </div>
        </div>

        <!-- 4. 新手踩雷警告 -->
        <div class="pitfall-box">
          <div class="pitfall-title">⚠️ 新手最容易翻车的坑</div>
          <ul class="pitfall-list">
            ${sc.pitfalls.map((p) => `<li>${p}</li>`).join('')}
          </ul>
        </div>

        <!-- 5. 机位姿势与运镜口诀 -->
        <div class="panel">
          <div class="panel-head">
            <div class="panel-title">🎥 机位姿势 & 拍摄动作步骤</div>
          </div>

          <div class="position-diagram-card">
            <div class="position-svg-wrap">${renderPositionSVG(sc.framing.positionType)}</div>
            <div style="font-size:12.5px;color:var(--text-primary);line-height:1.5;">
              <div style="font-weight:700;color:var(--accent);margin-bottom:2px;">推荐机位与手持</div>
              ${sc.framing.positionDesc}
            </div>
          </div>

          <ol class="movement-list">
            ${sc.framing.movementSteps
              .map(
                (ms, i) => `
                  <li class="movement-step">
                    <span class="movement-num">${i + 1}</span>
                    <span>${ms}</span>
                  </li>`
              )
              .join('')}
          </ol>

          <div style="margin-top:12px;display:flex;flex-wrap:wrap;gap:6px;align-items:center;">
            <span style="font-size:12px;color:var(--text-muted);">推荐配件：</span>
            ${(sc.framing.gear || []).map((g) => `<span class="spec-chip">${g}</span>`).join('')}
          </div>

          ${
            sc.framing.postTip
              ? `<div style="margin-top:10px;padding:9px 11px;border-radius:10px;background:var(--bg-surface-2);font-size:12px;color:var(--text-secondary);">
                  <strong style="color:var(--text-primary);">✨ 成片 / 后期贴士：</strong>${sc.framing.postTip}
                </div>`
              : ''
          }
        </div>

        <!-- 6. 我的个人笔记（离线本地存储） -->
        <div class="panel">
          <div class="panel-head">
            <div class="panel-title">📝 我的实拍笔记（仅存本机）</div>
            <button class="btn btn-primary btn-sm" id="saveNoteBtn">保存笔记</button>
          </div>
          <textarea class="note-textarea" id="sceneNoteInput" placeholder="记录你在这个场景实测的微调心得，例如“下次去三亚 EV -0.5 更好看”...">${userNote}</textarea>
        </div>
      </div>
    `;

    // 绑定事件
    innerEl.querySelector('#detailCloseBtn').addEventListener('click', close);

    innerEl.querySelector('#detailFavBtn').addEventListener('click', () => {
      const added = storage.toggleFavorite(sc.id);
      onFavChange(added);
      render();
    });

    innerEl.querySelector('#detailCopyBtn').addEventListener('click', async () => {
      const txt = buildCopyText(sc);
      try {
        await navigator.clipboard.writeText(txt);
        showToast('已复制该场景参数清单到剪贴板');
      } catch {
        showToast('长按参数或收藏到预设本随时查看');
      }
    });

    innerEl.querySelectorAll('[data-ov]').forEach((btn) => {
      btn.addEventListener('click', () => {
        activeOverlay = btn.dataset.ov;
        innerEl.querySelector('#overlayHost').innerHTML = renderOverlaySVG(activeOverlay);
        innerEl.querySelectorAll('[data-ov]').forEach((b) => b.classList.toggle('active', b === btn));
      });
    });

    innerEl.querySelectorAll('[data-dmode]').forEach((btn) => {
      btn.addEventListener('click', () => {
        detailMode = btn.dataset.dmode;
        storage.setDetailMode(detailMode);
        render();
      });
    });

    innerEl.querySelectorAll('[data-step-idx]').forEach((el) => {
      el.addEventListener('click', () => {
        const idx = Number(el.dataset.stepIdx);
        storage.toggleStep(sc.id, idx);
        render();
      });
    });

    innerEl.querySelector('#resetStepsBtn').addEventListener('click', () => {
      storage.resetSteps(sc.id);
      render();
      showToast('已重置该场景调参勾选');
    });

    innerEl.querySelector('#bridgeSyncBtn').addEventListener('click', async () => {
      const res = await cameraBridge.applyScenePreset(sc);
      showToast(res.message || '请按手势步骤操作真机');
    });

    innerEl.querySelector('#saveNoteBtn').addEventListener('click', () => {
      const val = innerEl.querySelector('#sceneNoteInput').value;
      storage.saveNote(sc.id, val);
      showToast(val.trim() ? '个人笔记已保存到本机' : '已清空该场景笔记');
    });
  }

  function open(scene) {
    currentScene = scene;
    activeOverlay = scene.framing?.overlayDefault || 'thirds';
    detailMode = storage.getDetailMode();
    render();
    drawerEl.classList.add('open');
    drawerEl.setAttribute('aria-hidden', 'false');
    document.body.style.overflow = 'hidden';
  }

  // 支持 ESC 键关闭
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape' && currentScene) close();
  });

  return { open, close };
}

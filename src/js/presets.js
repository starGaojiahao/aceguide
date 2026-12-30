/**
 * 我的预设本：收藏的场景 + 机身 Custom Presets（1~4号槽位）规划 + 个人笔记汇总（M5 模块）
 */

import { storage } from './storage.js';

export function createPresetsController({ container, getScenes, onOpenScene, onFavChange, showToast }) {
  function render() {
    const scenes = getScenes();
    const sceneMap = new Map(scenes.map((s) => [s.id, s]));
    const favIds = storage.getFavorites();
    const favScenes = favIds.map((id) => sceneMap.get(id)).filter(Boolean);
    const camPresets = storage.getCameraPresets();
    const notesObj = storage.getNotes();
    const noteEntries = Object.entries(notesObj).filter(([id]) => sceneMap.has(id));

    container.innerHTML = `
      <!-- 1. Ace Pro 机身自定义预设规划 -->
      <div class="panel">
        <div class="panel-head">
          <div class="panel-title">💾 Ace Pro 机身自定义预设规划</div>
        </div>
        <p style="margin:0 0 10px;font-size:12.5px;color:var(--text-secondary);">
          出发前把下面 4 套最常用参数提前存入 Ace Pro 机身的【预设（Custom Presets）】，旅途中按模式键或下滑一键切档，彻底免去现场反复调参！
        </p>
        <div style="display:flex;flex-direction:column;gap:8px;">
          ${camPresets
            .map((p) => {
              const sc = sceneMap.get(p.sceneId);
              const spec = sc
                ? sc.quickParams.fps
                  ? `${sc.quickParams.mode} · ${sc.quickParams.resolution} ${sc.quickParams.fps}fps`
                  : `${sc.quickParams.mode} · ${sc.quickParams.resolution}`
                : '未绑定';
              return `
                <div style="padding:10px 12px;border-radius:12px;background:var(--bg-surface-2);border:1px solid var(--border-subtle);display:flex;flex-direction:column;gap:6px;">
                  <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;">
                    <strong style="font-size:13.5px;color:var(--accent);">${p.name}</strong>
                    ${sc ? `<button class="btn btn-secondary btn-sm" data-open-preset="${sc.id}">看参数</button>` : ''}
                  </div>
                  <div style="font-size:12px;color:var(--text-secondary);">${spec}</div>
                  <select class="preset-select" data-slot="${p.slot}" style="background:var(--bg-app);border:1px solid var(--border-default);border-radius:8px;padding:6px 8px;font-size:12px;color:var(--text-primary);">
                    ${scenes
                      .map((s) => `<option value="${s.id}" ${s.id === p.sceneId ? 'selected' : ''}>${s.category} · ${s.title}</option>`)
                      .join('')}
                  </select>
                </div>
              `;
            })
            .join('')}
        </div>
      </div>

      <!-- 2. 我收藏的旅游场景 -->
      <div class="section-head">
        <div class="section-title">★ 收藏的旅拍场景（${favScenes.length}）</div>
      </div>
      ${
        favScenes.length
          ? `<div class="scene-list">
              ${favScenes
                .map((sc) => {
                  const qp = sc.quickParams;
                  const spec = qp.fps ? `${qp.resolution} ${qp.fps}fps` : `${qp.resolution}`;
                  return `
                    <article class="scene-card" data-open-fav="${sc.id}" role="button">
                      <div class="scene-card-body" style="flex-direction:row;align-items:center;gap:12px;">
                        <img src="${sc.image.runtimeSrc || './' + sc.image.localPath}" alt="${sc.title}" style="width:92px;height:56px;object-fit:cover;border-radius:10px;flex-shrink:0;" />
                        <div style="flex:1;min-width:0;">
                          <div style="font-size:14px;font-weight:700;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;">${sc.title}</div>
                          <div style="font-size:11.5px;color:var(--accent);margin-top:2px;">${qp.mode} · ${spec}</div>
                        </div>
                        <button class="icon-btn" data-remove-fav="${sc.id}" title="取消收藏" style="color:var(--accent);">★</button>
                      </div>
                    </article>
                  `;
                })
                .join('')}
            </div>`
          : `<div class="panel empty-state" style="padding:24px 14px;">
              <div class="emoji">⭐</div>
              <div style="font-size:13px;">还没有收藏场景。在首页点卡片右上角 ☆，出发前把目的地用得上的场景都收进来！</div>
            </div>`
      }

      <!-- 3. 我的实拍个人笔记 -->
      <div class="section-head">
        <div class="section-title">📝 我的实拍笔记（${noteEntries.length}）</div>
      </div>
      ${
        noteEntries.length
          ? `<div style="display:flex;flex-direction:column;gap:8px;">
              ${noteEntries
                .map(([id, text]) => {
                  const sc = sceneMap.get(id);
                  return `
                    <div class="panel" style="margin-bottom:0;cursor:pointer;" data-open-note="${id}">
                      <div style="font-size:13.5px;font-weight:700;color:var(--accent);margin-bottom:4px;">${sc.title}</div>
                      <div style="font-size:12.5px;color:var(--text-secondary);white-space:pre-wrap;">${text}</div>
                    </div>
                  `;
                })
                .join('')}
            </div>`
          : `<div class="panel" style="font-size:12.5px;color:var(--text-muted);text-align:center;">
              在任意场景详情页底部可以写下你的专属调参笔记，离线保存不丢失。
            </div>`
      }
    `;

    container.querySelectorAll('[data-open-preset], [data-open-fav], [data-open-note]').forEach((el) => {
      el.addEventListener('click', (e) => {
        if (e.target.closest('[data-remove-fav]')) return;
        const sid = el.dataset.openPreset || el.dataset.openFav || el.dataset.openNote;
        onOpenScene(sid);
      });
    });

    container.querySelectorAll('[data-remove-fav]').forEach((btn) => {
      btn.addEventListener('click', (e) => {
        e.stopPropagation();
        storage.toggleFavorite(btn.dataset.removeFav);
        onFavChange(false);
        render();
      });
    });

    container.querySelectorAll('.preset-select').forEach((sel) => {
      sel.addEventListener('change', () => {
        const slot = Number(sel.dataset.slot);
        const sc = sceneMap.get(sel.value);
        if (!sc) return;
        storage.setCameraPreset(slot, `预设 ${slot} · ${sc.title.slice(0, 8)}`, sc.id);
        showToast(`已更新机身预设槽位 ${slot}`);
        render();
      });
    });
  }

  return { render };
}

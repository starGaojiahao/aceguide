/**
 * Ace Pro 一代小白百科模块（M5 模块）：
 * - 交互式 Ace Pro 四向触控手势模拟屏幕
 * - SD 卡录制时长估算小工具
 * - 旅游行前 8 项必查可勾选清单
 * - 12 篇小白高频专业词大白话图鉴
 */

import { storage } from './storage.js';

export function createGlossaryController({ container, getGlossary }) {
  let activeGestureId = 'swipe_down';
  let sdSizeGb = 128;
  let bitrateIdx = 0;
  let openTermId = 'hdr-vs-purevideo';

  function formatDuration(gb, mbps) {
    // 有效容量按标称 92% 计算：GB * 0.92 * 8192 Mb / mbps = 秒
    const totalSeconds = Math.floor((gb * 0.92 * 8192) / mbps);
    const hrs = Math.floor(totalSeconds / 3600);
    const mins = Math.floor((totalSeconds % 3600) / 60);
    return `${hrs} 小时 ${mins} 分钟`;
  }

  function render() {
    const data = getGlossary();
    if (!data) {
      container.innerHTML = `<div class="empty-state">正在加载百科知识库...</div>`;
      return;
    }

    const activeGesture = data.gestures.find((g) => g.id === activeGestureId) || data.gestures[0];
    const checkState = storage.getChecklistState();
    const checkedCount = data.checklist.filter((c) => checkState[c.id]).length;
    const currentBitrate = data.bitrates[bitrateIdx] || data.bitrates[0];

    container.innerHTML = `
      <!-- 1. 交互式四向触控手势模拟屏幕 -->
      <div class="panel">
        <div class="panel-head">
          <div class="panel-title">👆 一代 Ace Pro 屏幕四向手势速查</div>
        </div>
        <p style="margin:0 0 10px;font-size:12px;color:var(--text-secondary);">点击模拟屏幕上、下、左、右或中间按钮，3 秒记住所有菜单入口：</p>

        <div class="gesture-sim">
          <button class="gesture-zone top ${activeGestureId === 'swipe_down' ? 'active' : ''}" data-gid="swipe_down">↓ 顶部下滑</button>
          <button class="gesture-zone bottom ${activeGestureId === 'swipe_up' ? 'active' : ''}" data-gid="swipe_up">↑ 底部上滑</button>
          <button class="gesture-zone left ${activeGestureId === 'swipe_right' ? 'active' : ''}" data-gid="swipe_right">→ 左滑相册</button>
          <button class="gesture-zone right ${activeGestureId === 'swipe_left' ? 'active' : ''}" data-gid="swipe_left">← 右侧左滑</button>
          <button class="chip ${activeGestureId === 'extra_touch' ? 'active' : ''}" data-gid="extra_touch" style="padding:8px 14px;">◎ 点按 / 双击 2x</button>
        </div>

        <div style="padding:11px 12px;border-radius:12px;background:var(--bg-surface-2);border:1px solid var(--accent-border);">
          <div style="font-size:14px;font-weight:800;color:var(--accent);margin-bottom:4px;">${activeGesture.title}</div>
          <div style="font-size:12.5px;color:var(--text-primary);margin-bottom:6px;">${activeGesture.desc}</div>
          <div style="font-size:12px;color:var(--text-secondary);"><strong>什么时候用：</strong>${activeGesture.whenToUse}</div>
        </div>
      </div>

      <!-- 2. SD 卡录制时长估算器 -->
      <div class="panel">
        <div class="panel-head">
          <div class="panel-title">⏱️ 内存卡能录多久估算器</div>
        </div>
        <div style="display:flex;gap:6px;margin-bottom:10px;">
          ${[64, 128, 256, 512]
            .map((sz) => `<button class="chip soft ${sdSizeGb === sz ? 'active' : ''}" data-sd="${sz}" style="flex:1;">${sz}GB</button>`)
            .join('')}
        </div>
        <select id="bitrateSelect" style="width:100%;background:var(--bg-app);border:1px solid var(--border-default);border-radius:10px;padding:9px 10px;font-size:13px;color:var(--text-primary);margin-bottom:10px;">
          ${data.bitrates
            .map((b, i) => `<option value="${i}" ${i === bitrateIdx ? 'selected' : ''}>${b.label}（约 ${b.mbps}Mbps）</option>`)
            .join('')}
        </select>
        <div style="padding:12px;border-radius:12px;background:var(--accent-soft);border:1px solid var(--accent-border);display:flex;justify-content:space-between;align-items:center;">
          <span style="font-size:12.5px;color:var(--text-primary);">预计可连续录制</span>
          <strong style="font-size:19px;color:var(--accent);font-family:var(--font-mono);">${formatDuration(sdSizeGb, currentBitrate.mbps)}</strong>
        </div>
        <div style="margin-top:6px;font-size:11.5px;color:var(--text-muted);">
          注：单块原装电池录 4K30 约 90~100 分钟，4K60 约 65~75 分钟，请搭配快充宝使用。
        </div>
      </div>

      <!-- 3. 旅拍行前 8 项必查清单 -->
      <div class="panel">
        <div class="panel-head">
          <div class="panel-title">🧳 旅游出发前必查清单</div>
          <span class="spec-chip highlight">${checkedCount} / ${data.checklist.length}</span>
        </div>
        <div class="step-list">
          ${data.checklist
            .map((item) => {
              const ok = Boolean(checkState[item.id]);
              return `
                <div class="step-item ${ok ? 'checked' : ''}" data-chk="${item.id}">
                  <div class="step-check">${ok ? '✓' : ''}</div>
                  <div style="flex:1;">
                    <div class="step-action" style="font-size:13px;">${item.title}</div>
                    <div style="font-size:11.5px;color:var(--text-secondary);margin-top:2px;">${item.desc}</div>
                  </div>
                </div>
              `;
            })
            .join('')}
        </div>
      </div>

      <!-- 4. 小白高频词典 -->
      <div class="section-head">
        <div class="section-title">📚 摄影小白 1 分钟词典（点击展开）</div>
      </div>
      <div style="display:flex;flex-direction:column;gap:8px;">
        ${data.terms
          .map((t) => {
            const isOpen = openTermId === t.id;
            return `
              <div class="panel" style="margin-bottom:0;cursor:pointer;" data-term="${t.id}">
                <div style="display:flex;justify-content:space-between;align-items:flex-start;gap:8px;">
                  <div>
                    <span class="spec-chip highlight" style="margin-bottom:5px;display:inline-block;">${t.tag}</span>
                    <div style="font-size:14px;font-weight:700;color:var(--text-primary);">${t.title}</div>
                    <div style="font-size:12px;color:var(--text-secondary);margin-top:3px;">${t.summary}</div>
                  </div>
                  <span style="color:var(--text-muted);font-size:14px;">${isOpen ? '▲' : '▼'}</span>
                </div>
                ${
                  isOpen
                    ? `<div style="margin-top:10px;padding-top:10px;border-top:1px solid var(--border-subtle);font-size:13px;color:var(--text-primary);line-height:1.65;">${t.detail}</div>`
                    : ''
                }
              </div>
            `;
          })
          .join('')}
      </div>
    `;

    container.querySelectorAll('[data-gid]').forEach((btn) => {
      btn.addEventListener('click', () => {
        activeGestureId = btn.dataset.gid;
        render();
      });
    });

    container.querySelectorAll('[data-sd]').forEach((btn) => {
      btn.addEventListener('click', () => {
        sdSizeGb = Number(btn.dataset.sd);
        render();
      });
    });

    container.querySelector('#bitrateSelect')?.addEventListener('change', (e) => {
      bitrateIdx = Number(e.target.value);
      render();
    });

    container.querySelectorAll('[data-chk]').forEach((el) => {
      el.addEventListener('click', () => {
        storage.toggleChecklistItem(el.dataset.chk);
        render();
      });
    });

    container.querySelectorAll('[data-term]').forEach((el) => {
      el.addEventListener('click', () => {
        const tid = el.dataset.term;
        openTermId = openTermId === tid ? null : tid;
        render();
      });
    });
  }

  return { render };
}

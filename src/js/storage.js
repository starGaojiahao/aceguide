/**
 * 本地持久化存储模块（localStorage），支持完全离线保存：
 * - 收藏的场景列表
 * - 机身自定义预设规划（最多建议 4~5 套）
 * - 个人场景微调笔记
 * - 真机手势勾选进度
 * - 用户偏好（极简/进阶模式、行前检查清单勾选）
 */

const PREFIX = 'aceguide_v1_';

function readJSON(key, fallback) {
  try {
    const raw = localStorage.getItem(PREFIX + key);
    return raw ? JSON.parse(raw) : fallback;
  } catch {
    return fallback;
  }
}

function writeJSON(key, value) {
  try {
    localStorage.setItem(PREFIX + key, JSON.stringify(value));
  } catch {
    // 隐私模式或空间已满时静默忽略
  }
}

export const storage = {
  getFavorites() {
    return readJSON('favorites', []);
  },
  toggleFavorite(sceneId) {
    const list = this.getFavorites();
    const idx = list.indexOf(sceneId);
    if (idx >= 0) {
      list.splice(idx, 1);
      writeJSON('favorites', list);
      return false;
    }
    list.unshift(sceneId);
    writeJSON('favorites', list);
    return true;
  },
  isFavorite(sceneId) {
    return this.getFavorites().includes(sceneId);
  },

  getNotes() {
    return readJSON('notes', {});
  },
  getNote(sceneId) {
    return this.getNotes()[sceneId] || '';
  },
  saveNote(sceneId, text) {
    const notes = this.getNotes();
    const trimmed = (text || '').trim();
    if (trimmed) {
      notes[sceneId] = trimmed;
    } else {
      delete notes[sceneId];
    }
    writeJSON('notes', notes);
  },

  getCheckedSteps(sceneId) {
    const all = readJSON('checked_steps', {});
    return all[sceneId] || [];
  },
  toggleStep(sceneId, stepIndex) {
    const all = readJSON('checked_steps', {});
    const set = new Set(all[sceneId] || []);
    if (set.has(stepIndex)) {
      set.delete(stepIndex);
    } else {
      set.add(stepIndex);
    }
    all[sceneId] = Array.from(set);
    writeJSON('checked_steps', all);
    return all[sceneId];
  },
  resetSteps(sceneId) {
    const all = readJSON('checked_steps', {});
    delete all[sceneId];
    writeJSON('checked_steps', all);
  },

  getDetailMode() {
    return readJSON('detail_mode', 'simple'); // 'simple' | 'advanced'
  },
  setDetailMode(mode) {
    writeJSON('detail_mode', mode);
  },

  getChecklistState() {
    return readJSON('checklist', {});
  },
  toggleChecklistItem(itemId) {
    const state = this.getChecklistState();
    state[itemId] = !state[itemId];
    writeJSON('checklist', state);
    return state[itemId];
  },

  getCameraPresets() {
    return readJSON('camera_presets', [
      { slot: 1, name: '预设 1 · 日常旅拍 Vlog', sceneId: 'solo-walking-vlog' },
      { slot: 2, name: '预设 2 · 城市纯净夜景', sceneId: 'neon-city-night-video' },
      { slot: 3, name: '预设 3 · 抖音/小红书竖屏', sceneId: 'vertical-social-reels' },
      { slot: 4, name: '预设 4 · 骑行/运动第一视角', sceneId: 'cycling-motorcycle-pov' },
    ]);
  },
  setCameraPreset(slot, name, sceneId) {
    const list = this.getCameraPresets();
    const idx = list.findIndex((p) => p.slot === slot);
    const item = { slot, name, sceneId };
    if (idx >= 0) list[idx] = item;
    else list.push(item);
    writeJSON('camera_presets', list);
    return list;
  },
};

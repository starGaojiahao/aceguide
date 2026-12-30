/**
 * 智能口语模糊搜索 + 多维筛选 + 场景卡片列表渲染（M3 核心模块）
 */

import { storage } from './storage.js';

const SYNONYMS = {
  黑: ['夜景', '暗光', '晚上', '纯净夜景', '逆光', '脸黑'],
  夜: ['夜景', '夜晚', '夜市', '星空', '烟花', '纯净夜景'],
  暗: ['暗光', '室内', '博物馆', '水族馆', '纯净夜景'],
  糊: ['防抖', '慢动作', '抖动模糊', '夜景', '三脚架'],
  抖: ['防抖', '骑行', '滑雪', '跑步', '冲浪', '抖动模糊'],
  脸黑: ['逆光', '人脸优先', 'vlog', '海边人像'],
  竖屏: ['抖音', '小红书', '自由比例', 'freeframe', '9:16'],
  抖音: ['竖屏', '自由比例', 'freeframe', 'vlog'],
  小红书: ['竖屏', '自由比例', '美食', '咖啡馆', '樱花', '海边人像'],
  水: ['海边', '浮潜', '深潜', '冲浪', '瀑布', '水下', '雨天'],
  海: ['海边', '海岛', '浮潜', '沙滩', '浪花', '游轮', '蓝调'],
  吃: ['美食', '火锅', '烧烤', '夜市', '餐厅', '咖啡馆'],
  花: ['樱花', '油菜花', '花海', '春天'],
  雪: ['雪山', '滑雪', '雪景', '冬天'],
  歪: ['去畸变', '建筑', '古镇', '寺庙', '水平矫正'],
  车: ['自驾', '高铁', '骑行', '摩旅', '车流'],
  猫: ['猫咪', '萌宠', '宠物', '动物'],
};

const HOT_KEYWORDS = [
  '日常Vlog',
  '夜景',
  '逆光脸黑',
  '发抖音竖屏',
  '海边',
  '美食',
  '日落',
  '骑行',
  '浮潜',
  '星空',
];

const MEDIA_LABELS = {
  all: '全部形式',
  video: '视频',
  photo: '照片',
  timelapse: '延时',
  slowmo: '慢动作',
};

const MEDIA_PILL = {
  video: { text: '视频', cls: 'pill-video' },
  photo: { text: '照片', cls: 'pill-photo' },
  timelapse: { text: '延时', cls: 'pill-timelapse' },
  slowmo: { text: '慢动作', cls: 'pill-slowmo' },
};

const CATEGORIES = [
  '全部',
  '自然山海',
  '季节天气',
  '城市人文',
  '人像Vlog',
  '玩水冰雪',
  '户外运动',
  '美食萌宠',
  '交通旅途',
  '演出延时',
];

const LIGHTINGS = ['全部光线', '晴天强光', '日出日落', '柔和阴天', '室内暗光', '夜晚灯光', '漆黑星空'];

export function createExploreController({ container, getScenes, onOpenScene, onOpenWizard, onFavChange }) {
  const filterState = {
    query: '',
    mediaType: 'all',
    category: '全部',
    lighting: '全部光线',
  };

  function expandQueryTokens(raw) {
    const clean = raw.trim().toLowerCase();
    if (!clean) return [];
    const tokens = clean.split(/[\s,，、/+]+/).filter(Boolean);
    const expanded = new Set(tokens);
    for (const tok of tokens) {
      for (const [key, vals] of Object.entries(SYNONYMS)) {
        if (tok.includes(key) || key.includes(tok)) {
          vals.forEach((v) => expanded.add(v.toLowerCase()));
        }
      }
    }
    return Array.from(expanded);
  }

  function scoreScene(scene, rawQuery, tokens) {
    if (!rawQuery) return 1;
    const q = rawQuery.trim().toLowerCase();
    const title = scene.title.toLowerCase();
    const sub = scene.subtitle.toLowerCase();
    const aliases = (scene.aliases || []).join(' ').toLowerCase();
    const extra = [
      scene.category,
      scene.lighting,
      scene.quickParams.mode,
      scene.quickParams.fov,
      scene.framing?.compositionTitle || '',
    ].join(' ').toLowerCase();

    let score = 0;
    if (title.includes(q)) score += 100;
    if (aliases.includes(q)) score += 80;
    if (sub.includes(q)) score += 50;
    if (extra.includes(q)) score += 35;

    for (const t of tokens) {
      if (title.includes(t)) score += 32;
      if (aliases.includes(t)) score += 26;
      if (sub.includes(t)) score += 14;
      if (extra.includes(t)) score += 10;
    }
    return score;
  }

  function getFilteredScenes() {
    const scenes = getScenes();
    const tokens = expandQueryTokens(filterState.query);
    const result = [];

    for (const sc of scenes) {
      if (filterState.mediaType !== 'all' && sc.mediaType !== filterState.mediaType) continue;
      if (filterState.category !== '全部' && sc.category !== filterState.category) continue;
      if (filterState.lighting !== '全部光线' && sc.lighting !== filterState.lighting) continue;

      const score = scoreScene(sc, filterState.query, tokens);
      if (filterState.query.trim() && score <= 0) continue;
      result.push({ scene: sc, score });
    }

    if (filterState.query.trim()) {
      result.sort((a, b) => b.score - a.score);
    }
    return result.map((r) => r.scene);
  }

  function renderCards() {
    const listEl = container.querySelector('#sceneList');
    const countEl = container.querySelector('#sceneResultCount');
    if (!listEl) return;

    const list = getFilteredScenes();
    const total = getScenes().length;
    if (countEl) {
      countEl.textContent = list.length === total ? `共 ${total} 个场景` : `找到 ${list.length} / ${total} 个`;
    }

    if (list.length === 0) {
      listEl.innerHTML = `
        <div class="empty-state">
          <div class="emoji">🔍</div>
          <div style="font-weight:700;color:var(--text-primary);margin-bottom:6px;">没有完全匹配的场景</div>
          <div style="font-size:12.5px;margin-bottom:14px;">试试换个口语词（如“夜景”“海边”“美食”“竖屏”），或直接用 3 步拍照问诊！</div>
          <div style="display:flex;gap:8px;justify-content:center;">
            <button class="btn btn-secondary btn-sm" id="resetFilterBtn">清空筛选</button>
            <button class="btn btn-primary btn-sm" id="emptyToWizardBtn">去 3 步问诊</button>
          </div>
        </div>
      `;
      listEl.querySelector('#resetFilterBtn')?.addEventListener('click', () => {
        filterState.query = '';
        filterState.mediaType = 'all';
        filterState.category = '全部';
        filterState.lighting = '全部光线';
        render();
      });
      listEl.querySelector('#emptyToWizardBtn')?.addEventListener('click', () => onOpenWizard());
      return;
    }

    const favs = new Set(storage.getFavorites());
    listEl.innerHTML = list
      .map((sc) => {
        const pill = MEDIA_PILL[sc.mediaType] || MEDIA_PILL.video;
        const qp = sc.quickParams;
        const specStr = qp.fps ? `${qp.resolution} ${qp.fps}fps` : `${qp.resolution} ${qp.aspectRatio}`;
        const isFav = favs.has(sc.id);
        const hdrTag = sc.advancedParams?.activeHdr ? '<span class="spec-chip highlight">Active HDR</span>' : '';
        const pureTag = qp.mode.includes('纯净夜景') ? '<span class="spec-chip highlight">纯净夜景</span>' : '';
        const freeTag = qp.mode.includes('自由比例') ? '<span class="spec-chip highlight">横竖通吃</span>' : '';

        return `
          <article class="scene-card" data-id="${sc.id}" role="button" tabindex="0">
            <div class="scene-cover-wrap">
              <img class="scene-cover" src="${sc.image.runtimeSrc || './' + sc.image.localPath}" alt="${sc.image.alt}" loading="lazy" />
              <div class="scene-cover-gradient"></div>
              <div class="scene-badges-top">
                <div style="display:flex;gap:6px;align-items:center;">
                  <span class="pill-tag ${pill.cls}">${pill.text}</span>
                  <span class="pill-tag pill-dark">${sc.category}</span>
                </div>
                <button class="icon-btn fav-toggle-btn" data-fav-id="${sc.id}" aria-label="收藏" style="width:30px;height:30px;background:rgba(11,13,16,0.68);border-color:${isFav ? 'var(--accent)' : 'rgba(255,255,255,0.2)'};color:${isFav ? 'var(--accent)' : '#fff'};">
                  ${isFav ? '★' : '☆'}
                </button>
              </div>
              <div class="scene-cover-bottom">
                <h3 class="scene-card-title">${sc.title}</h3>
                <p class="scene-card-sub">${sc.subtitle}</p>
              </div>
            </div>
            <div class="scene-card-body">
              <div class="quick-spec-strip">
                <span class="spec-chip highlight">${specStr}</span>
                ${hdrTag}${pureTag}${freeTag}
                <span class="spec-chip">${qp.fov.split(' ')[0]}</span>
                <span class="spec-chip">${sc.lighting}</span>
              </div>
            </div>
          </article>
        `;
      })
      .join('');

    listEl.querySelectorAll('.scene-card').forEach((card) => {
      card.addEventListener('click', (e) => {
        if (e.target.closest('.fav-toggle-btn')) return;
        onOpenScene(card.dataset.id);
      });
    });

    listEl.querySelectorAll('.fav-toggle-btn').forEach((btn) => {
      btn.addEventListener('click', (e) => {
        e.stopPropagation();
        const added = storage.toggleFavorite(btn.dataset.favId);
        onFavChange(added);
        renderCards();
      });
    });
  }

  function render() {
    container.innerHTML = `
      <div class="search-box">
        <svg class="search-icon" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2">
          <circle cx="11" cy="11" r="7"></circle>
          <path d="M21 21l-4.35-4.35"></path>
        </svg>
        <input id="sceneSearchInput" class="search-input" type="search" value="${filterState.query}"
               placeholder="搜场景或痛点：夜景 / 逆光脸黑 / 海边 / 美食 / 竖屏..." autocomplete="off" />
        <button id="sceneSearchClear" class="search-clear ${filterState.query ? '' : 'hidden'}" aria-label="清空">×</button>
      </div>

      <div class="chip-row no-scrollbar" id="hotChips">
        ${HOT_KEYWORDS.map((kw) => `<button class="chip soft" data-hot="${kw}">#${kw}</button>`).join('')}
      </div>

      <div class="hero-card">
        <div>
          <h3>不知道现场怎么搜？试试 3 步问诊</h3>
          <p>按光线 + 主题点选 3 下，秒配一代 Ace Pro 最稳参数</p>
        </div>
        <button class="btn btn-primary btn-sm" id="heroWizardBtn" style="flex-shrink:0;">立即问诊</button>
      </div>

      <!-- 媒介形式筛选 -->
      <div class="chip-row no-scrollbar" id="mediaFilterRow">
        ${Object.entries(MEDIA_LABELS)
          .map(([k, label]) => `<button class="chip ${filterState.mediaType === k ? 'active' : ''}" data-media="${k}">${label}</button>`)
          .join('')}
      </div>

      <!-- 9 大旅游分类筛选 -->
      <div class="chip-row no-scrollbar" id="catFilterRow">
        ${CATEGORIES.map((c) => `<button class="chip soft ${filterState.category === c ? 'active' : ''}" data-cat="${c}">${c}</button>`).join('')}
      </div>

      <!-- 光线环境筛选 -->
      <div class="chip-row no-scrollbar" id="lightFilterRow">
        ${LIGHTINGS.map((l) => `<button class="chip soft ${filterState.lighting === l ? 'active' : ''}" data-light="${l}">${l}</button>`).join('')}
      </div>

      <div class="section-head">
        <div class="section-title">旅拍场景方案</div>
        <div class="section-meta" id="sceneResultCount"></div>
      </div>

      <div class="scene-list" id="sceneList"></div>
    `;

    const input = container.querySelector('#sceneSearchInput');
    const clearBtn = container.querySelector('#sceneSearchClear');

    input.addEventListener('input', () => {
      filterState.query = input.value;
      clearBtn.classList.toggle('hidden', !filterState.query);
      renderCards();
    });

    clearBtn.addEventListener('click', () => {
      filterState.query = '';
      input.value = '';
      clearBtn.classList.add('hidden');
      renderCards();
      input.focus();
    });

    container.querySelectorAll('[data-hot]').forEach((btn) => {
      btn.addEventListener('click', () => {
        filterState.query = btn.dataset.hot;
        input.value = filterState.query;
        clearBtn.classList.remove('hidden');
        renderCards();
      });
    });

    container.querySelector('#heroWizardBtn')?.addEventListener('click', () => onOpenWizard());

    container.querySelectorAll('[data-media]').forEach((btn) => {
      btn.addEventListener('click', () => {
        filterState.mediaType = btn.dataset.media;
        container.querySelectorAll('[data-media]').forEach((b) => b.classList.toggle('active', b === btn));
        renderCards();
      });
    });

    container.querySelectorAll('[data-cat]').forEach((btn) => {
      btn.addEventListener('click', () => {
        filterState.category = btn.dataset.cat;
        container.querySelectorAll('[data-cat]').forEach((b) => b.classList.toggle('active', b === btn));
        renderCards();
      });
    });

    container.querySelectorAll('[data-light]').forEach((btn) => {
      btn.addEventListener('click', () => {
        filterState.lighting = btn.dataset.light;
        container.querySelectorAll('[data-light]').forEach((b) => b.classList.toggle('active', b === btn));
        renderCards();
      });
    });

    renderCards();
  }

  return { render, refreshCards: renderCards };
}

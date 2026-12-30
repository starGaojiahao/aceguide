/**
 * 3 步小白“拍照问诊”向导（M3 核心模块）
 * 拍什么形式 → 现场光线如何 → 主角是什么 + 痛点附加微调 → 智能推荐 Top 3 Ace Pro 方案
 */

const STEP1_MEDIA = [
  { id: 'video', icon: '🎬', title: '动态视频 / Vlog', desc: '边走边拍、风景运镜、吃喝玩乐' },
  { id: 'photo', icon: '📸', title: '静态照片打卡', desc: '壁纸风光、建筑人像、美食特写' },
  { id: 'creative', icon: '⚡', title: '延时 / 慢动作', desc: '云海日落延时、瀑布慢放、星空' },
  { id: 'any', icon: '🤔', title: '都行，帮我推荐', desc: '根据现场光线和主体直接给最佳方案' },
];

const STEP2_LIGHT = [
  { id: '晴天强光', icon: '☀️', title: '晴天大太阳', desc: '户外阳光充足，容易天空过曝' },
  { id: '日出日落', icon: '🌅', title: '日出日落/黄昏', desc: '黄金暖光、橘子海、蓝调时刻' },
  { id: '柔和阴天', icon: '☁️', title: '阴天/多云/雨天', desc: '天空灰白、林荫或雨天倒影' },
  { id: '室内暗光', icon: '🏛️', title: '室内/餐厅/场馆', desc: '咖啡馆、火锅店、博物馆、水族馆' },
  { id: '夜晚灯光', icon: '🌃', title: '夜晚城市灯光', desc: '霓虹街景、夜市、演唱会、烟花' },
  { id: '漆黑星空', icon: '🌌', title: '漆黑无光星空', desc: '高原/草原/海岛拍银河与星轨' },
];

const STEP3_SUBJECT = [
  { id: 'nature', icon: '🏔️', title: '山川海岛与四季风光', cats: ['自然山海', '季节天气'] },
  { id: 'city', icon: '🏯', title: '城市建筑、古镇与展馆', cats: ['城市人文'] },
  { id: 'people', icon: '🤳', title: '拍人像、自拍与 Vlog', cats: ['人像Vlog'] },
  { id: 'water_snow', icon: '🌊', title: '海边玩水、潜水与滑雪', cats: ['玩水冰雪'] },
  { id: 'outdoor', icon: '🚴', title: '骑行、徒步、跑步露营', cats: ['户外运动'] },
  { id: 'food_pet', icon: '🍲', title: '餐厅美食、水族馆与萌宠', cats: ['美食萌宠'] },
  { id: 'travel_show', icon: '🚄', title: '高铁自驾、演出烟花延时', cats: ['交通旅途', '演出延时'] },
];

const EXTRA_FLAGS = [
  { id: 'vertical', label: '📱 要发抖音/小红书竖屏' },
  { id: 'backlight', label: '☀️ 背对太阳怕把脸拍黑' },
  { id: 'windy', label: '💨 现场风大或剧烈颠簸' },
];

export function createWizardController({ container, getScenes, onOpenScene }) {
  const wiz = {
    step: 1, // 1, 2, 3, 4 (result)
    media: null,
    lighting: null,
    subject: null,
    flags: new Set(),
  };

  function computeRecommendations() {
    const scenes = getScenes();
    const subjObj = STEP3_SUBJECT.find((s) => s.id === wiz.subject);
    const targetCats = subjObj ? subjObj.cats : [];

    const scored = scenes.map((sc) => {
      let score = 0;

      // 媒介匹配
      if (wiz.media === 'creative') {
        if (sc.mediaType === 'timelapse' || sc.mediaType === 'slowmo') score += 45;
      } else if (wiz.media && wiz.media !== 'any') {
        if (sc.mediaType === wiz.media) score += 35;
      }

      // 光线匹配
      if (wiz.lighting) {
        if (sc.lighting === wiz.lighting) score += 45;
        else if (
          (wiz.lighting === '夜晚灯光' && sc.lighting === '室内暗光') ||
          (wiz.lighting === '日出日落' && sc.lighting === '晴天强光')
        ) {
          score += 15;
        }
      }

      // 主体分类匹配
      if (targetCats.includes(sc.category)) score += 50;

      // 附加痛点加权
      if (wiz.flags.has('vertical') && sc.id === 'vertical-social-reels') score += 40;
      if (wiz.flags.has('backlight') && (sc.id === 'backlight-portrait-fix' || sc.advancedParams?.facePriority)) score += 25;
      if (wiz.flags.has('windy') && (sc.quickParams.stabilization === '高' || sc.advancedParams?.audio === '降风噪')) score += 12;

      return { scene: sc, score };
    });

    scored.sort((a, b) => b.score - a.score);
    return scored.slice(0, 3).map((x) => x.scene);
  }

  function buildDynamicTips() {
    const tips = [];
    if (wiz.flags.has('vertical')) {
      tips.push('📱 发抖音/小红书竖屏加急提醒：如果准备横着拿相机拍，可直接切到【自由比例录像 (FreeFrame) 4K 4:3】，回家在影石 App 一键无损导 9:16 竖屏！');
    }
    if (wiz.flags.has('backlight')) {
      tips.push('☀️ 防黑脸救命提醒：一代 Ace Pro 务必锁定【4K 30fps】（切勿 60fps）让 Active HDR 自动生效，再向右滑打开【人脸优先测光】+ EV +0.3！');
    }
    if (wiz.flags.has('windy')) {
      tips.push('💨 防抖防风提醒：顶部下滑把音频切【降风噪】，底部上滑把防抖调到【高】；白天骑行/奔跑可加开【抖动模糊改善】。');
    }
    if (wiz.lighting === '夜晚灯光' && wiz.media !== 'photo') {
      tips.push('🌙 夜拍铁律：直接切【纯净夜景 (PureVideo) 4K 30fps】，千万别用普通录像 4K 60fps，且走路要慢不要急甩镜头！');
    }
    return tips;
  }

  function render() {
    const progressHtml = `
      <div class="wizard-progress">
        <div class="wizard-bar ${wiz.step >= 1 ? 'active' : ''}"></div>
        <div class="wizard-bar ${wiz.step >= 2 ? 'active' : ''}"></div>
        <div class="wizard-bar ${wiz.step >= 3 ? 'active' : ''}"></div>
      </div>
    `;

    if (wiz.step === 1) {
      container.innerHTML = `
        <div class="panel">
          ${progressHtml}
          <div style="font-size:12px;color:var(--accent);font-weight:700;">第 1 步 / 共 3 步</div>
          <h2 style="margin:4px 0 4px;font-size:18px;">现在想拍视频还是照片？</h2>
          <p style="margin:0;font-size:12.5px;color:var(--text-secondary);">不确定就选最后一项，我直接帮你挑最出片的</p>
          <div class="wizard-options">
            ${STEP1_MEDIA.map(
              (o) => `
                <button class="wizard-opt ${wiz.media === o.id ? 'selected' : ''}" data-s1="${o.id}">
                  <span class="wizard-opt-icon">${o.icon}</span>
                  <span class="wizard-opt-title">${o.title}</span>
                  <span class="wizard-opt-desc">${o.desc}</span>
                </button>`
            ).join('')}
          </div>
        </div>
      `;
      container.querySelectorAll('[data-s1]').forEach((btn) => {
        btn.addEventListener('click', () => {
          wiz.media = btn.dataset.s1;
          wiz.step = 2;
          render();
        });
      });
      return;
    }

    if (wiz.step === 2) {
      container.innerHTML = `
        <div class="panel">
          ${progressHtml}
          <div style="display:flex;justify-content:space-between;align-items:center;">
            <span style="font-size:12px;color:var(--accent);font-weight:700;">第 2 步 / 共 3 步</span>
            <button class="btn btn-secondary btn-sm" id="wizBack1">← 上一步</button>
          </div>
          <h2 style="margin:6px 0 4px;font-size:18px;">你现在现场光线怎么样？</h2>
          <p style="margin:0;font-size:12.5px;color:var(--text-secondary);">光线直接决定一代 Ace Pro 用 Active HDR 还是纯净夜景</p>
          <div class="wizard-options">
            ${STEP2_LIGHT.map(
              (o) => `
                <button class="wizard-opt ${wiz.lighting === o.id ? 'selected' : ''}" data-s2="${o.id}">
                  <span class="wizard-opt-icon">${o.icon}</span>
                  <span class="wizard-opt-title">${o.title}</span>
                  <span class="wizard-opt-desc">${o.desc}</span>
                </button>`
            ).join('')}
          </div>
        </div>
      `;
      container.querySelector('#wizBack1').addEventListener('click', () => {
        wiz.step = 1;
        render();
      });
      container.querySelectorAll('[data-s2]').forEach((btn) => {
        btn.addEventListener('click', () => {
          wiz.lighting = btn.dataset.s2;
          wiz.step = 3;
          render();
        });
      });
      return;
    }

    if (wiz.step === 3) {
      container.innerHTML = `
        <div class="panel">
          ${progressHtml}
          <div style="display:flex;justify-content:space-between;align-items:center;">
            <span style="font-size:12px;color:var(--accent);font-weight:700;">第 3 步 / 共 3 步</span>
            <button class="btn btn-secondary btn-sm" id="wizBack2">← 上一步</button>
          </div>
          <h2 style="margin:6px 0 4px;font-size:18px;">主要想拍什么内容？</h2>
          <p style="margin:0;font-size:12.5px;color:var(--text-secondary);">下方还可以多选你担心的痛点</p>

          <div style="margin-top:12px;display:flex;flex-wrap:wrap;gap:6px;">
            ${EXTRA_FLAGS.map(
              (f) => `<button class="chip soft ${wiz.flags.has(f.id) ? 'active' : ''}" data-flag="${f.id}">${f.label}</button>`
            ).join('')}
          </div>

          <div class="wizard-options">
            ${STEP3_SUBJECT.map(
              (o) => `
                <button class="wizard-opt ${wiz.subject === o.id ? 'selected' : ''}" data-s3="${o.id}">
                  <span class="wizard-opt-icon">${o.icon}</span>
                  <span class="wizard-opt-title">${o.title}</span>
                </button>`
            ).join('')}
          </div>
        </div>
      `;
      container.querySelector('#wizBack2').addEventListener('click', () => {
        wiz.step = 2;
        render();
      });
      container.querySelectorAll('[data-flag]').forEach((btn) => {
        btn.addEventListener('click', () => {
          const fid = btn.dataset.flag;
          if (wiz.flags.has(fid)) wiz.flags.delete(fid);
          else wiz.flags.add(fid);
          btn.classList.toggle('active', wiz.flags.has(fid));
        });
      });
      container.querySelectorAll('[data-s3]').forEach((btn) => {
        btn.addEventListener('click', () => {
          wiz.subject = btn.dataset.s3;
          wiz.step = 4;
          render();
        });
      });
      return;
    }

    // Step 4: 推荐结果
    const recs = computeRecommendations();
    const dynTips = buildDynamicTips();

    container.innerHTML = `
      <div class="panel">
        <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px;">
          <span style="font-size:12.5px;color:var(--accent);font-weight:800;">✨ 问诊结果 · 为你精选最稳 3 套方案</span>
          <button class="btn btn-secondary btn-sm" id="wizRestart">重新问诊</button>
        </div>
        <div style="font-size:12px;color:var(--text-secondary);">
          当前条件：${wiz.lighting || '不限光线'} · ${(STEP3_SUBJECT.find((s) => s.id === wiz.subject)?.title) || ''}
        </div>
        ${
          dynTips.length
            ? `<ul class="reason-list" style="margin-top:10px;">${dynTips.map((t) => `<li>${t}</li>`).join('')}</ul>`
            : ''
        }
      </div>

      <div class="scene-list">
        ${recs
          .map((sc, idx) => {
            const qp = sc.quickParams;
            const spec = qp.fps ? `${qp.resolution} ${qp.fps}fps` : `${qp.resolution}`;
            return `
              <article class="scene-card" data-open-id="${sc.id}" role="button">
                <div class="scene-cover-wrap">
                  <img class="scene-cover" src="${sc.image.runtimeSrc || './' + sc.image.localPath}" alt="${sc.image.alt}" />
                  <div class="scene-cover-gradient"></div>
                  <div class="scene-badges-top">
                    <span class="pill-tag pill-video">${idx === 0 ? '🏆 最推荐首选' : `备选方案 #${idx + 1}`}</span>
                    <span class="pill-tag pill-dark">${sc.lighting}</span>
                  </div>
                  <div class="scene-cover-bottom">
                    <h3 class="scene-card-title">${sc.title}</h3>
                    <p class="scene-card-sub">${sc.subtitle}</p>
                  </div>
                </div>
                <div class="scene-card-body">
                  <div class="quick-spec-strip">
                    <span class="spec-chip highlight">${qp.mode}</span>
                    <span class="spec-chip highlight">${spec}</span>
                    <span class="spec-chip">${qp.fov.split(' ')[0]}</span>
                    <span class="spec-chip">防抖:${qp.stabilization.split(' ')[0]}</span>
                  </div>
                  <div style="font-size:12px;color:var(--accent);font-weight:700;">点击查看完整四向手势调参清单与构图示范 →</div>
                </div>
              </article>
            `;
          })
          .join('')}
      </div>
    `;

    container.querySelector('#wizRestart').addEventListener('click', () => {
      wiz.step = 1;
      wiz.media = null;
      wiz.lighting = null;
      wiz.subject = null;
      wiz.flags.clear();
      render();
    });

    container.querySelectorAll('[data-open-id]').forEach((card) => {
      card.addEventListener('click', () => onOpenScene(card.dataset.openId));
    });
  }

  return { render };
}

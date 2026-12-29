/**
 * 交互式构图辅助线 SVG 叠加层 + 8 种机位/手持姿势定制 SVG 矢量图解 + 手势标签映射
 */

export const OVERLAY_OPTIONS = [
  { id: 'none', label: '原图' },
  { id: 'thirds', label: '三分线' },
  { id: 'center', label: '中心对称' },
  { id: 'leading', label: '引导线' },
  { id: 'diagonal', label: '对角线' },
  { id: 'frame', label: '前景框' },
  { id: 'vertical_safe', label: '9:16竖屏框' },
];

export const GESTURE_META = {
  mode: { icon: '↔', short: '切模式' },
  swipe_up: { icon: '↑', short: '底部上滑' },
  swipe_left: { icon: '←', short: '右侧左滑' },
  swipe_down: { icon: '↓', short: '顶部下滑' },
  corner_fov: { icon: '⤢', short: '右下视角' },
  double_tap: { icon: '◎', short: '双击屏幕' },
  hardware: { icon: '⚙', short: '机身准备' },
};

/**
 * 渲染叠加在 16:9 参考样片上的 SVG 构图辅助线
 */
export function renderOverlaySVG(type) {
  if (!type || type === 'none') return '';

  const yellow = '#FFD000';
  const white = 'rgba(255,255,255,0.82)';

  switch (type) {
    case 'thirds':
      return `
        <svg class="viewfinder-svg" viewBox="0 0 800 450" preserveAspectRatio="none">
          <g stroke="${white}" stroke-width="1.5" stroke-dasharray="8 6" opacity="0.82">
            <line x1="266.7" y1="0" x2="266.7" y2="450" />
            <line x1="533.3" y1="0" x2="533.3" y2="450" />
            <line x1="0" y1="150" x2="800" y2="150" />
            <line x1="0" y1="300" x2="800" y2="300" />
          </g>
          <g fill="${yellow}" stroke="#0B0D10" stroke-width="2">
            <circle cx="266.7" cy="150" r="7" />
            <circle cx="533.3" cy="150" r="7" />
            <circle cx="266.7" cy="300" r="7" />
            <circle cx="533.3" cy="300" r="7" />
          </g>
          <rect x="14" y="14" width="166" height="28" rx="14" fill="rgba(11,13,16,0.75)" />
          <text x="97" y="33" text-anchor="middle" fill="${yellow}" font-size="13" font-weight="700">主体放黄点 · 地平线贴横线</text>
        </svg>`;

    case 'center':
      return `
        <svg class="viewfinder-svg" viewBox="0 0 800 450" preserveAspectRatio="none">
          <g stroke="${white}" stroke-width="1.5" stroke-dasharray="7 6" opacity="0.8">
            <line x1="400" y1="0" x2="400" y2="450" />
            <line x1="0" y1="225" x2="800" y2="225" />
          </g>
          <circle cx="400" cy="225" r="56" fill="none" stroke="${yellow}" stroke-width="2.5" stroke-dasharray="10 6" />
          <circle cx="400" cy="225" r="6" fill="${yellow}" />
          <rect x="14" y="14" width="152" height="28" rx="14" fill="rgba(11,13,16,0.75)" />
          <text x="90" y="33" text-anchor="middle" fill="${yellow}" font-size="13" font-weight="700">主角居中 · 左右严格对称</text>
        </svg>`;

    case 'leading':
      return `
        <svg class="viewfinder-svg" viewBox="0 0 800 450" preserveAspectRatio="none">
          <g stroke="${yellow}" stroke-width="2.2" stroke-dasharray="10 6" opacity="0.9">
            <line x1="0" y1="450" x2="400" y2="185" />
            <line x1="800" y1="450" x2="400" y2="185" />
            <line x1="160" y1="450" x2="400" y2="185" opacity="0.55" />
            <line x1="640" y1="450" x2="400" y2="185" opacity="0.55" />
          </g>
          <circle cx="400" cy="185" r="10" fill="none" stroke="${yellow}" stroke-width="2.5" />
          <circle cx="400" cy="185" r="4" fill="${yellow}" />
          <rect x="14" y="14" width="174" height="28" rx="14" fill="rgba(11,13,16,0.75)" />
          <text x="101" y="33" text-anchor="middle" fill="${yellow}" font-size="13" font-weight="700">道路/线条向视觉中心汇聚</text>
        </svg>`;

    case 'diagonal':
      return `
        <svg class="viewfinder-svg" viewBox="0 0 800 450" preserveAspectRatio="none">
          <line x1="0" y1="450" x2="800" y2="0" stroke="${yellow}" stroke-width="2.4" stroke-dasharray="10 6" />
          <line x1="0" y1="0" x2="800" y2="450" stroke="${white}" stroke-width="1.4" stroke-dasharray="6 8" opacity="0.55" />
          <circle cx="533" cy="150" r="8" fill="${yellow}" stroke="#0B0D10" stroke-width="2" />
          <rect x="14" y="14" width="170" height="28" rx="14" fill="rgba(11,13,16,0.75)" />
          <text x="99" y="33" text-anchor="middle" fill="${yellow}" font-size="13" font-weight="700">斜线切割画面 · 动感纵深</text>
        </svg>`;

    case 'frame':
      return `
        <svg class="viewfinder-svg" viewBox="0 0 800 450" preserveAspectRatio="none">
          <path d="M0 0 H800 V450 H0 Z M130 68 V382 H670 V68 Z" fill="rgba(0,0,0,0.42)" fill-rule="evenodd" />
          <rect x="130" y="68" width="540" height="314" rx="12" fill="none" stroke="${yellow}" stroke-width="2.6" stroke-dasharray="10 6" />
          <rect x="14" y="14" width="194" height="28" rx="14" fill="rgba(11,13,16,0.8)" />
          <text x="111" y="33" text-anchor="middle" fill="${yellow}" font-size="13" font-weight="700">外围借门框/花枝 · 内框放主角</text>
        </svg>`;

    case 'vertical_safe':
      return `
        <svg class="viewfinder-svg" viewBox="0 0 800 450" preserveAspectRatio="none">
          <rect x="0" y="0" width="273" height="450" fill="rgba(0,0,0,0.48)" />
          <rect x="527" y="0" width="273" height="450" fill="rgba(0,0,0,0.48)" />
          <rect x="273" y="4" width="254" height="442" fill="none" stroke="${yellow}" stroke-width="2.6" stroke-dasharray="8 5" />
          <rect x="292" y="14" width="216" height="28" rx="14" fill="rgba(11,13,16,0.82)" />
          <text x="400" y="33" text-anchor="middle" fill="${yellow}" font-size="12.5" font-weight="700">9:16 抖音/小红书裁切安全区</text>
        </svg>`;

    default:
      return '';
  }
}

/**
 * 8 种机位与手持姿势定制 SVG 矢量示意图
 */
export function renderPositionSVG(positionType) {
  const c = '#FFD000';
  const s = '#9AA7BC';
  switch (positionType) {
    case 'low_angle':
      return `<svg viewBox="0 0 96 76" width="80" height="64">
        <line x1="8" y1="64" x2="88" y2="64" stroke="${s}" stroke-width="2"/>
        <rect x="16" y="46" width="22" height="15" rx="3" fill="#252D3A" stroke="${c}" stroke-width="2"/>
        <circle cx="32" cy="53" r="3" fill="${c}"/>
        <path d="M42 52 L78 24 M42 56 L82 48" stroke="${c}" stroke-width="1.8" stroke-dasharray="4 3"/>
        <polygon points="78,24 68,26 74,33" fill="${c}"/>
        <text x="48" y="14" text-anchor="middle" fill="${s}" font-size="9" font-weight="700">贴地低机位仰拍</text>
      </svg>`;

    case 'high_angle':
      return `<svg viewBox="0 0 96 76" width="80" height="64">
        <line x1="8" y1="64" x2="88" y2="64" stroke="${s}" stroke-width="2"/>
        <rect x="16" y="18" width="22" height="15" rx="3" fill="#252D3A" stroke="${c}" stroke-width="2"/>
        <circle cx="32" cy="25" r="3" fill="${c}"/>
        <path d="M42 28 L80 56 M42 24 L84 36" stroke="${c}" stroke-width="1.8" stroke-dasharray="4 3"/>
        <polygon points="80,56 76,47 70,54" fill="${c}"/>
        <text x="58" y="14" text-anchor="middle" fill="${s}" font-size="9" font-weight="700">高举微俯拍</text>
      </svg>`;

    case 'selfie_arm':
      return `<svg viewBox="0 0 96 76" width="80" height="64">
        <circle cx="24" cy="30" r="8" fill="none" stroke="${s}" stroke-width="2"/>
        <path d="M14 58 C14 44 34 44 34 58" fill="none" stroke="${s}" stroke-width="2"/>
        <line x1="30" y1="46" x2="66" y2="28" stroke="${s}" stroke-width="2.5" stroke-linecap="round"/>
        <rect x="64" y="16" width="18" height="14" rx="3" fill="#252D3A" stroke="${c}" stroke-width="2"/>
        <path d="M62 24 L38 29" stroke="${c}" stroke-width="1.6" stroke-dasharray="3 3"/>
        <text x="48" y="70" text-anchor="middle" fill="${s}" font-size="9" font-weight="700">翻转屏自拍 60cm</text>
      </svg>`;

    case 'chest_pov':
      return `<svg viewBox="0 0 96 76" width="80" height="64">
        <circle cx="28" cy="20" r="7" fill="none" stroke="${s}" stroke-width="2"/>
        <path d="M17 62 V38 C17 31 39 31 39 38 V62" fill="none" stroke="${s}" stroke-width="2"/>
        <rect x="36" y="36" width="16" height="12" rx="3" fill="#252D3A" stroke="${c}" stroke-width="2"/>
        <path d="M55 39 L84 28 M55 45 L84 54" stroke="${c}" stroke-width="1.8" stroke-dasharray="4 3"/>
        <text x="58" y="16" text-anchor="middle" fill="${s}" font-size="9" font-weight="700">胸前/挂脖 POV</text>
      </svg>`;

    case 'tripod_fixed':
      return `<svg viewBox="0 0 96 76" width="80" height="64">
        <rect x="36" y="18" width="24" height="16" rx="3" fill="#252D3A" stroke="${c}" stroke-width="2"/>
        <circle cx="52" cy="26" r="3.5" fill="${c}"/>
        <line x1="48" y1="34" x2="48" y2="44" stroke="${s}" stroke-width="2.5"/>
        <line x1="48" y1="42" x2="28" y2="64" stroke="${s}" stroke-width="2.2"/>
        <line x1="48" y1="42" x2="48" y2="66" stroke="${s}" stroke-width="2.2"/>
        <line x1="48" y1="42" x2="68" y2="64" stroke="${s}" stroke-width="2.2"/>
        <text x="48" y="12" text-anchor="middle" fill="${s}" font-size="9" font-weight="700">三脚架稳固机位</text>
      </svg>`;

    case 'glass_press':
      return `<svg viewBox="0 0 96 76" width="80" height="64">
        <line x1="56" y1="12" x2="56" y2="66" stroke="#4DABFF" stroke-width="3" opacity="0.85"/>
        <rect x="30" y="30" width="22" height="16" rx="3" fill="#252D3A" stroke="${c}" stroke-width="2"/>
        <path d="M58 34 L84 22 M58 42 L84 54" stroke="${c}" stroke-width="1.6" stroke-dasharray="3 3"/>
        <text x="48" y="72" text-anchor="middle" fill="${s}" font-size="9" font-weight="700">紧贴玻璃防反光</text>
      </svg>`;

    case 'top_down':
      return `<svg viewBox="0 0 96 76" width="80" height="64">
        <rect x="37" y="12" width="22" height="14" rx="3" fill="#252D3A" stroke="${c}" stroke-width="2"/>
        <path d="M44 28 L30 56 M52 28 L66 56" stroke="${c}" stroke-width="1.6" stroke-dasharray="3 3"/>
        <ellipse cx="48" cy="58" rx="22" ry="7" fill="none" stroke="${s}" stroke-width="2"/>
        <text x="48" y="73" text-anchor="middle" fill="${s}" font-size="9" font-weight="700">45°/90° 俯拍 2x</text>
      </svg>`;

    default: // eye_level
      return `<svg viewBox="0 0 96 76" width="80" height="64">
        <rect x="16" y="30" width="24" height="16" rx="3" fill="#252D3A" stroke="${c}" stroke-width="2"/>
        <circle cx="33" cy="38" r="3.5" fill="${c}"/>
        <path d="M44 34 L84 24 M44 42 L84 52" stroke="${c}" stroke-width="1.8" stroke-dasharray="4 3"/>
        <line x1="44" y1="38" x2="82" y2="38" stroke="${s}" stroke-width="1.2" stroke-dasharray="2 3"/>
        <text x="48" y="15" text-anchor="middle" fill="${s}" font-size="9" font-weight="700">胸肩平视稳移</text>
      </svg>`;
  }
}

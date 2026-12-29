#!/usr/bin/env python3
"""
生成 AceGuide 移动端 App 图标（SVG + 192px/512px PNG，满足 Android PWA 安装规范）。
设计灵感：影石 Ace Pro 暗黑工业机身 + 徕卡镜头光圈 + 亮黄取景框标识。
"""

import os
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ICON_DIR = os.path.join(ROOT, "assets", "icons")
os.makedirs(ICON_DIR, exist_ok=True)


def draw_icon(size, maskable=False):
    # 使用 4x 超采样抗锯齿绘制
    scale = 4
    S = size * scale
    img = Image.new("RGBA", (S, S), (11, 13, 16, 255))
    draw = ImageDraw.Draw(img)

    # 背景暗黑圆角底板（maskable 时铺满）
    bg_color = (15, 18, 24, 255)
    if maskable:
        draw.rectangle([0, 0, S, S], fill=bg_color)
        pad = int(S * 0.16)
    else:
        r = int(S * 0.22)
        draw.rounded_rectangle([0, 0, S, S], radius=r, fill=bg_color)
        pad = int(S * 0.10)

    # 影石风格暗金属机身卡片
    body_rect = [pad, pad + int(S * 0.06), S - pad, S - pad - int(S * 0.06)]
    draw.rounded_rectangle(body_rect, radius=int(S * 0.11), fill=(26, 31, 40, 255), outline=(58, 66, 82, 255), width=max(2, S // 128))

    # 顶部快门小凸起（亮黄点缀）
    shutter_w = int((body_rect[2] - body_rect[0]) * 0.22)
    shutter_h = int(S * 0.045)
    shutter_x0 = body_rect[0] + int((body_rect[2] - body_rect[0]) * 0.14)
    shutter_y0 = body_rect[1] - shutter_h + int(S * 0.01)
    draw.rounded_rectangle(
        [shutter_x0, shutter_y0, shutter_x0 + shutter_w, body_rect[1] + int(S * 0.01)],
        radius=int(S * 0.018),
        fill=(255, 208, 0, 255),
    )

    # 左侧状态小红点（徕卡/录像指示灯）
    dot_r = int(S * 0.032)
    dot_cx = body_rect[0] + int((body_rect[2] - body_rect[0]) * 0.22)
    dot_cy = body_rect[1] + int((body_rect[3] - body_rect[1]) * 0.28)
    draw.ellipse([dot_cx - dot_r, dot_cy - dot_r, dot_cx + dot_r, dot_cy + dot_r], fill=(229, 57, 53, 255))

    # 左侧前置单色小屏装饰线
    scr_x0 = body_rect[0] + int((body_rect[2] - body_rect[0]) * 0.12)
    scr_x1 = body_rect[0] + int((body_rect[2] - body_rect[0]) * 0.34)
    scr_y0 = body_rect[1] + int((body_rect[3] - body_rect[1]) * 0.44)
    scr_y1 = body_rect[1] + int((body_rect[3] - body_rect[1]) * 0.78)
    draw.rounded_rectangle([scr_x0, scr_y0, scr_x1, scr_y1], radius=int(S * 0.025), fill=(11, 14, 19, 255), outline=(72, 82, 100, 255), width=max(1, S // 180))
    # 屏幕内亮黄“4K”抽象线条
    bar_y = (scr_y0 + scr_y1) // 2
    draw.rounded_rectangle([scr_x0 + int(S * 0.03), bar_y - int(S * 0.018), scr_x1 - int(S * 0.03), bar_y + int(S * 0.018)], radius=int(S * 0.01), fill=(255, 208, 0, 255))

    # 右侧大镜头（徕卡标志性同心圆）
    lens_cx = body_rect[0] + int((body_rect[2] - body_rect[0]) * 0.65)
    lens_cy = (body_rect[1] + body_rect[3]) // 2
    lens_r = int((body_rect[3] - body_rect[1]) * 0.37)

    # 镜头外环
    draw.ellipse([lens_cx - lens_r, lens_cy - lens_r, lens_cx + lens_r, lens_cy + lens_r], fill=(16, 19, 25, 255), outline=(92, 102, 120, 255), width=max(2, S // 96))
    # 亮黄精雕光圈环
    r2 = int(lens_r * 0.78)
    draw.ellipse([lens_cx - r2, lens_cy - r2, lens_cx + r2, lens_cy + r2], fill=(12, 16, 24, 255), outline=(255, 208, 0, 255), width=max(2, S // 96))
    # 玻璃蓝紫镀膜内镜片
    r3 = int(lens_r * 0.54)
    draw.ellipse([lens_cx - r3, lens_cy - r3, lens_cx + r3, lens_cy + r3], fill=(22, 46, 84, 255))
    r4 = int(lens_r * 0.30)
    draw.ellipse([lens_cx - r4, lens_cy - r4, lens_cx + r4, lens_cy + r4], fill=(9, 13, 22, 255))
    # 镜头高光反光点
    hl_r = int(lens_r * 0.14)
    hl_x = lens_cx - int(lens_r * 0.24)
    hl_y = lens_cy - int(lens_r * 0.24)
    draw.ellipse([hl_x - hl_r, hl_y - hl_r, hl_x + hl_r, hl_y + hl_r], fill=(160, 220, 255, 220))

    # 四个取景器角标（亮黄色）
    corner_len = int(S * 0.06)
    corner_w = max(2, S // 100)
    c_pad = int(S * 0.06) if not maskable else int(S * 0.12)
    yellow = (255, 208, 0, 210)
    # 左上
    draw.line([(c_pad, c_pad + corner_len), (c_pad, c_pad), (c_pad + corner_len, c_pad)], fill=yellow, width=corner_w)
    # 右上
    draw.line([(S - c_pad - corner_len, c_pad), (S - c_pad, c_pad), (S - c_pad, c_pad + corner_len)], fill=yellow, width=corner_w)
    # 左下
    draw.line([(c_pad, S - c_pad - corner_len), (c_pad, S - c_pad), (c_pad + corner_len, S - c_pad)], fill=yellow, width=corner_w)
    # 右下
    draw.line([(S - c_pad - corner_len, S - c_pad), (S - c_pad, S - c_pad), (S - c_pad, S - c_pad - corner_len)], fill=yellow, width=corner_w)

    return img.resize((size, size), Image.LANCZOS)


SVG_CONTENT = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512">
  <rect width="512" height="512" rx="112" fill="#0F1218"/>
  <path d="M36 68V36h32M444 36h32v32M36 444v32h32M444 476h32v-32" fill="none" stroke="#FFD000" stroke-width="10" stroke-linecap="round" opacity="0.85"/>
  <rect x="116" y="74" width="84" height="28" rx="10" fill="#FFD000"/>
  <rect x="52" y="96" width="408" height="320" rx="54" fill="#1A1F28" stroke="#3A4252" stroke-width="8"/>
  <circle cx="142" cy="182" r="16" fill="#E53935"/>
  <rect x="102" y="232" width="88" height="114" rx="14" fill="#0B0E13" stroke="#485264" stroke-width="5"/>
  <rect x="118" y="278" width="56" height="20" rx="8" fill="#FFD000"/>
  <circle cx="318" cy="256" r="118" fill="#101319" stroke="#5C6678" stroke-width="10"/>
  <circle cx="318" cy="256" r="92" fill="#0C1018" stroke="#FFD000" stroke-width="10"/>
  <circle cx="318" cy="256" r="64" fill="#162E54"/>
  <circle cx="318" cy="256" r="34" fill="#090D16"/>
  <circle cx="290" cy="228" r="16" fill="#A0DCFF" opacity="0.88"/>
</svg>
"""


def main():
    draw_icon(192, maskable=False).save(os.path.join(ICON_DIR, "icon-192.png"))
    draw_icon(512, maskable=False).save(os.path.join(ICON_DIR, "icon-512.png"))
    draw_icon(512, maskable=True).save(os.path.join(ICON_DIR, "icon-maskable-512.png"))
    with open(os.path.join(ICON_DIR, "icon.svg"), "w", encoding="utf-8") as f:
        f.write(SVG_CONTENT.strip() + "\n")
    print("[OK] 已生成全套 PWA 图标至 assets/icons/")


if __name__ == "__main__":
    main()

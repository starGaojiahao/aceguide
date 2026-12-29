#!/usr/bin/env python3
"""
将 assets/images/scenes/ 下的 50 张场景实拍图统一优化处理：
- 修正 EXIF 旋转
- 居中裁剪为标准 16:9（800 x 450）
- 轻度色彩与锐度保真压缩为渐进式 JPEG（单图约 45~85KB，离线 PWA 加载极快）
"""

import os
from PIL import Image, ImageOps

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG_DIR = os.path.join(ROOT, "assets", "images", "scenes")
TARGET_W = 800
TARGET_H = 450
TARGET_RATIO = TARGET_W / TARGET_H


def center_crop_16_9(img):
    w, h = img.size
    ratio = w / h
    if ratio > TARGET_RATIO:
        new_w = int(h * TARGET_RATIO)
        left = (w - new_w) // 2
        img = img.crop((left, 0, left + new_w, h))
    else:
        new_h = int(w / TARGET_RATIO)
        top = (h - new_h) // 2
        img = img.crop((0, top, w, top + new_h))
    return img.resize((TARGET_W, TARGET_H), Image.LANCZOS)


def main():
    if not os.path.isdir(IMG_DIR):
        print("[WARN] 目录不存在:", IMG_DIR)
        return

    files = sorted(f for f in os.listdir(IMG_DIR) if f.lower().endswith((".jpg", ".jpeg", ".png", ".webp")))
    total_kb = 0.0
    processed = 0
    bad = []

    for fname in files:
        fpath = os.path.join(IMG_DIR, fname)
        try:
            with Image.open(fpath) as im:
                im = ImageOps.exif_transpose(im)
                if im.mode != "RGB":
                    im = im.convert("RGB")
                out = center_crop_16_9(im)
                out.save(fpath, format="JPEG", quality=82, optimize=True, progressive=True)
            kb = os.path.getsize(fpath) / 1024.0
            total_kb += kb
            processed += 1
        except Exception as e:
            bad.append((fname, str(e)))

    print(f"[OK] 已优化处理 {processed} 张图片为 800x450 16:9 JPEG，总大小 {total_kb / 1024.0:.2f} MB (均图 {total_kb / max(1, processed):.1f} KB)")
    if bad:
        print("[FAIL] 异常图片:", bad)


if __name__ == "__main__":
    main()

#!/usr/bin/env python3
"""
将 AceGuide 纯静态前端与离线资源同步到 www/ 目录，
并生成可直接拖拽上传至 Netlify Drop / Cloudflare Pages 的 dist/AceGuide-PWA.zip。
"""

import os
import shutil
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WWW = os.path.join(ROOT, "www")
DIST = os.path.join(ROOT, "dist")
ZIP_PATH = os.path.join(DIST, "AceGuide-PWA.zip")

COPY_FILES = ["index.html", "manifest.json", "sw.js"]
COPY_DIRS = ["assets", "data", "src"]


def main():
    if os.path.isdir(WWW):
        shutil.rmtree(WWW)
    os.makedirs(WWW, exist_ok=True)
    os.makedirs(DIST, exist_ok=True)

    for fname in COPY_FILES:
        src = os.path.join(ROOT, fname)
        if os.path.isfile(src):
            shutil.copy2(src, os.path.join(WWW, fname))

    for dname in COPY_DIRS:
        src = os.path.join(ROOT, dname)
        if os.path.isdir(src):
            shutil.copytree(src, os.path.join(WWW, dname))

    # 防止 GitHub Pages 的 Jekyll 误处理静态目录
    with open(os.path.join(WWW, ".nojekyll"), "w", encoding="utf-8") as f:
        f.write("")

    with zipfile.ZipFile(ZIP_PATH, "w", compression=zipfile.ZIP_DEFLATED) as zf:
        for dirpath, _, filenames in os.walk(WWW):
            for fn in filenames:
                abs_p = os.path.join(dirpath, fn)
                rel_p = os.path.relpath(abs_p, WWW)
                zf.write(abs_p, rel_p)

    zip_mb = os.path.getsize(ZIP_PATH) / (1024 * 1024)
    print(f"[OK] 已打包静态目录至 {WWW}")
    print(f"[OK] 已生成一键部署压缩包 {ZIP_PATH} ({zip_mb:.2f} MB)")


if __name__ == "__main__":
    main()

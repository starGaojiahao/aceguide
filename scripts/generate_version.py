#!/usr/bin/env python3
"""
自动生成 data/version.json，供原生 Android APK 与 PWA 进行在线版本检测与增量热更新。
"""

import datetime
import hashlib
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCENES_PATH = os.path.join(ROOT, "data", "scenes.json")
GLOSSARY_PATH = os.path.join(ROOT, "data", "glossary.json")
CREDITS_PATH = os.path.join(ROOT, "assets", "images", "credits.json")
OUT_PATH = os.path.join(ROOT, "data", "version.json")

APP_VERSION = "1.2.0"
RELEASE_NOTES = [
    "新增应用内实时检查更新与场景库免重装热更新（支持国内直连镜像自动切换）",
    "内置 50 个一代 Insta360 Ace Pro 全覆盖旅游场景与离线高清实拍图",
    "新增 GitHub Releases 直链新版 APK 一键检测与下载入口",
]


def sha256_short(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()[:12]


def main():
    with open(SCENES_PATH, "r", encoding="utf-8") as f:
        scenes = json.load(f)

    scenes_hash = sha256_short(SCENES_PATH)
    glossary_hash = sha256_short(GLOSSARY_PATH)
    credits_hash = sha256_short(CREDITS_PATH)

    # 基于核心数据内容计算确定性数据版本号，数据一变自动触发 App 热更新
    combo = hashlib.sha256(f"{scenes_hash}:{glossary_hash}:{credits_hash}".encode()).hexdigest()[:8]
    data_version = f"v{len(scenes)}-{combo}"

    manifest = {
        "appVersion": APP_VERSION,
        "dataVersion": data_version,
        "sceneCount": len(scenes),
        "updatedAt": datetime.datetime.utcnow().strftime("%Y-%m-%dT%H:%M:%SZ"),
        "releaseNotes": RELEASE_NOTES,
        "hashes": {
            "scenes": scenes_hash,
            "glossary": glossary_hash,
            "credits": credits_hash,
        },
        "apkDownloadUrl": "https://github.com/starGaojiahao/aceguide/releases/latest/download/AceGuide-latest.apk",
        "releasePageUrl": "https://github.com/starGaojiahao/aceguide/releases/latest",
        "mirrors": [
            "https://cdn.jsdelivr.net/gh/starGaojiahao/aceguide@main/",
            "https://stargaojiahao.github.io/aceguide/",
            "https://raw.githubusercontent.com/starGaojiahao/aceguide/main/",
        ],
    }

    with open(OUT_PATH, "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)

    print(f"[OK] 已生成 data/version.json (appVersion={APP_VERSION}, dataVersion={data_version}, scenes={len(scenes)})")


if __name__ == "__main__":
    main()

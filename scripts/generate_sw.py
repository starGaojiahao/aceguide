#!/usr/bin/env python3
"""
根据当前项目资产与 data/scenes.json 中的 50 张本地场景图，自动生成完整离线预缓存版 sw.js。
确保安卓手机添加到桌面后，在山区/海岛/飞行模式彻底断网时也能 100% 显示所有场景与高清参考图。
"""

import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCENES_PATH = os.path.join(ROOT, "data", "scenes.json")
SW_PATH = os.path.join(ROOT, "sw.js")

CORE_ASSETS = [
    "./",
    "./index.html",
    "./manifest.json",
    "./assets/icons/icon.svg",
    "./assets/icons/icon-192.png",
    "./assets/icons/icon-512.png",
    "./assets/icons/icon-maskable-512.png",
    "./src/css/tokens.css",
    "./src/css/base.css",
    "./src/css/components.css",
    "./src/js/app.js",
    "./src/js/storage.js",
    "./src/js/cameraBridge.js",
    "./src/js/updater.js",
    "./src/js/search.js",
    "./src/js/wizard.js",
    "./src/js/sceneDetail.js",
    "./src/js/framingOverlay.js",
    "./src/js/presets.js",
    "./src/js/glossary.js",
    "./data/camera_constraints.json",
    "./data/version.json",
    "./data/scenes.json",
    "./data/glossary.json",
    "./assets/images/credits.json",
]


def main():
    with open(SCENES_PATH, "r", encoding="utf-8") as f:
        scenes = json.load(f)

    scene_imgs = []
    for sc in scenes:
        lp = sc["image"]["localPath"]
        scene_imgs.append("./" + lp.lstrip("./"))

    all_assets = CORE_ASSETS + scene_imgs
    assets_json = json.dumps(all_assets, ensure_ascii=False, indent=2)

    sw_code = f"""/**
 * AceGuide Service Worker — 全量离线缓存（含核心代码 + 50 场景数据 + 50 张本地高清参考图）
 * 由 scripts/generate_sw.py 自动生成。
 */

const CACHE_NAME = 'aceguide-v1.3-offline-ota';
const PRECACHE_ASSETS = {assets_json};

self.addEventListener('install', (event) => {{
  event.waitUntil(
    caches.open(CACHE_NAME).then(async (cache) => {{
      const chunkSize = 12;
      for (let i = 0; i < PRECACHE_ASSETS.length; i += chunkSize) {{
        const slice = PRECACHE_ASSETS.slice(i, i + chunkSize);
        await Promise.allSettled(
          slice.map(async (url) => {{
            const resp = await fetch(new Request(url, {{ cache: 'reload' }}));
            if (resp && resp.ok) await cache.put(url, resp);
          }})
        );
      }}
    }})
  );
  self.skipWaiting();
}});

self.addEventListener('activate', (event) => {{
  event.waitUntil(
    caches.keys().then((keys) =>
      Promise.all(keys.filter((k) => k !== CACHE_NAME).map((k) => caches.delete(k)))
    )
  );
  self.clients.claim();
}});

self.addEventListener('fetch', (event) => {{
  if (event.request.method !== 'GET') return;
  const reqUrl = new URL(event.request.url);
  if (reqUrl.origin !== self.location.origin) return;

  // 图片与图标资源体积大且极少变化：Cache-First 离线秒开
  const isMedia = /\.(jpg|jpeg|png|webp|svg|ico)$/i.test(reqUrl.pathname);
  if (isMedia) {{
    event.respondWith(
      caches.match(event.request).then((cached) => {{
        if (cached) return cached;
        return fetch(event.request).then((resp) => {{
          if (resp && resp.status === 200) {{
            const copy = resp.clone();
            caches.open(CACHE_NAME).then((c) => c.put(event.request, copy));
          }}
          return resp;
        }});
      }})
    );
    return;
  }}

  // HTML / CSS / JS / JSON：Network-First（联网拿最新并更新缓存，断网无缝走离线缓存）
  event.respondWith(
    fetch(event.request)
      .then((resp) => {{
        if (resp && resp.status === 200) {{
          const copy = resp.clone();
          caches.open(CACHE_NAME).then((c) => c.put(event.request, copy));
        }}
        return resp;
      }})
      .catch(() =>
        caches.match(event.request).then((cached) => cached || caches.match('./index.html'))
      )
  );
}});
"""
    with open(SW_PATH, "w", encoding="utf-8") as f:
        f.write(sw_code)

    print(f"[OK] 已生成完整离线版 sw.js，预缓存资产总数: {len(all_assets)} 项（含 {len(scene_imgs)} 张场景图）")


if __name__ == "__main__":
    main()

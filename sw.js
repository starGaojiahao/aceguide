/**
 * AceGuide Service Worker — 全量离线缓存（含核心代码 + 50 场景数据 + 50 张本地高清参考图）
 * 由 scripts/generate_sw.py 自动生成。
 */

const CACHE_NAME = 'aceguide-v1.3-offline-ota';
const PRECACHE_ASSETS = [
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
  "./assets/images/scenes/sunny-mountain-lake-video.jpg",
  "./assets/images/scenes/sunny-landscape-photo.jpg",
  "./assets/images/scenes/sunrise-sunset-video.jpg",
  "./assets/images/scenes/blue-hour-silhouette-photo.jpg",
  "./assets/images/scenes/forest-stream-video.jpg",
  "./assets/images/scenes/snow-mountain-day.jpg",
  "./assets/images/scenes/grassland-highway-video.jpg",
  "./assets/images/scenes/desert-dunes-sunset.jpg",
  "./assets/images/scenes/waterfall-slowmo-video.jpg",
  "./assets/images/scenes/cherry-blossom-flowers-photo.jpg",
  "./assets/images/scenes/autumn-foliage-video.jpg",
  "./assets/images/scenes/foggy-sea-of-clouds.jpg",
  "./assets/images/scenes/rainy-street-reflection.jpg",
  "./assets/images/scenes/overcast-cloudy-day.jpg",
  "./assets/images/scenes/city-landmark-architecture-photo.jpg",
  "./assets/images/scenes/city-walk-street-video.jpg",
  "./assets/images/scenes/ancient-town-alley-photo.jpg",
  "./assets/images/scenes/temple-palace-cultural.jpg",
  "./assets/images/scenes/museum-gallery-indoor.jpg",
  "./assets/images/scenes/neon-city-night-video.jpg",
  "./assets/images/scenes/city-night-landmark-photo.jpg",
  "./assets/images/scenes/solo-walking-vlog.jpg",
  "./assets/images/scenes/group-selfie-photo.jpg",
  "./assets/images/scenes/backlight-portrait-fix.jpg",
  "./assets/images/scenes/night-market-vlog.jpg",
  "./assets/images/scenes/beach-portrait-photo.jpg",
  "./assets/images/scenes/cafe-window-portrait.jpg",
  "./assets/images/scenes/travel-back-view-walk.jpg",
  "./assets/images/scenes/vertical-social-reels.jpg",
  "./assets/images/scenes/beach-waves-play-video.jpg",
  "./assets/images/scenes/snorkeling-underwater-video.jpg",
  "./assets/images/scenes/deep-diving-case-video.jpg",
  "./assets/images/scenes/surfing-paddleboard-video.jpg",
  "./assets/images/scenes/skiing-snowboard-pov.jpg",
  "./assets/images/scenes/cycling-motorcycle-pov.jpg",
  "./assets/images/scenes/hiking-mountain-trail.jpg",
  "./assets/images/scenes/running-marathon-pov.jpg",
  "./assets/images/scenes/camping-bonfire-night.jpg",
  "./assets/images/scenes/amusement-park-rollercoaster.jpg",
  "./assets/images/scenes/restaurant-food-closeup.jpg",
  "./assets/images/scenes/cooking-sizzle-food-video.jpg",
  "./assets/images/scenes/zoo-aquarium-animals.jpg",
  "./assets/images/scenes/street-cat-pet-lowangle.jpg",
  "./assets/images/scenes/train-plane-window-view.jpg",
  "./assets/images/scenes/roadtrip-car-interior.jpg",
  "./assets/images/scenes/ferry-cruise-sea-deck.jpg",
  "./assets/images/scenes/concert-stage-show.jpg",
  "./assets/images/scenes/fireworks-night-sky.jpg",
  "./assets/images/scenes/sunset-cloud-timelapse.jpg",
  "./assets/images/scenes/starry-sky-starlapse.jpg"
];

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME).then(async (cache) => {
      const chunkSize = 12;
      for (let i = 0; i < PRECACHE_ASSETS.length; i += chunkSize) {
        const slice = PRECACHE_ASSETS.slice(i, i + chunkSize);
        await Promise.allSettled(
          slice.map(async (url) => {
            const resp = await fetch(new Request(url, { cache: 'reload' }));
            if (resp && resp.ok) await cache.put(url, resp);
          })
        );
      }
    })
  );
  self.skipWaiting();
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys().then((keys) =>
      Promise.all(keys.filter((k) => k !== CACHE_NAME).map((k) => caches.delete(k)))
    )
  );
  self.clients.claim();
});

self.addEventListener('fetch', (event) => {
  if (event.request.method !== 'GET') return;
  const reqUrl = new URL(event.request.url);
  if (reqUrl.origin !== self.location.origin) return;

  // 图片与图标资源体积大且极少变化：Cache-First 离线秒开
  const isMedia = /\.(jpg|jpeg|png|webp|svg|ico)$/i.test(reqUrl.pathname);
  if (isMedia) {
    event.respondWith(
      caches.match(event.request).then((cached) => {
        if (cached) return cached;
        return fetch(event.request).then((resp) => {
          if (resp && resp.status === 200) {
            const copy = resp.clone();
            caches.open(CACHE_NAME).then((c) => c.put(event.request, copy));
          }
          return resp;
        });
      })
    );
    return;
  }

  // HTML / CSS / JS / JSON：Network-First（联网拿最新并更新缓存，断网无缝走离线缓存）
  event.respondWith(
    fetch(event.request)
      .then((resp) => {
        if (resp && resp.status === 200) {
          const copy = resp.clone();
          caches.open(CACHE_NAME).then((c) => c.put(event.request, copy));
        }
        return resp;
      })
      .catch(() =>
        caches.match(event.request).then((cached) => cached || caches.match('./index.html'))
      )
  );
});

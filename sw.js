// service worker — galaxy-runner-3d
// إصلاح 2026-12-06 (SIM-FIX-3): خريطة الاستيراد اتنقلت للـ<head> قبل modulepreload
// (كانت في الجسم بعد روابط التحميل المسبق، فعلى إعادة التحميل/الأوفلاين كانت الوحدات
// بتتحل قبل ما الخريطة تتقرأ وبيطلع Failed to resolve module specifier "three").
// هنا: الشل + سلسلة Three.js الكاملة (13 ملفاً شاملة BufferGeometryUtils اللي
// GLTFLoader بيستوردها) بتتخزن precache عند التثبيت، فالأوفلاين يشتغل من أول زيارة.
// مطابقة الكاش بتتجاهل query (?v=3 على models.js)، ورجوع index.html للتنقل فقط.
const CACHE = 'galaxy-runner-3d-v8';
const PREFIX = 'galaxy-runner-3d-';
function isOwnCache(k) { return k.startsWith(PREFIX) && k !== CACHE && k !== CDN_CACHE && KEEP.indexOf(k) === -1; }
const CDN_CACHE = 'galaxy-runner-3d-cdn-v2';
const KEEP = [CACHE, CDN_CACHE];
const CORE = ['./', './index.html', './models.js', './manifest.json', './icon.svg', './icon-192.png', './icon-512.png', './icon-maskable-512.png', './install.js'];
const CDN_BASE = 'https://cdn.jsdelivr.net/npm/three@0.160.0/';
const CDN_FILES = [
  'build/three.module.js',
  'examples/jsm/loaders/GLTFLoader.js',
  'examples/jsm/utils/BufferGeometryUtils.js',
  'examples/jsm/postprocessing/EffectComposer.js',
  'examples/jsm/postprocessing/RenderPass.js',
  'examples/jsm/postprocessing/UnrealBloomPass.js',
  'examples/jsm/postprocessing/OutputPass.js',
  'examples/jsm/postprocessing/Pass.js',
  'examples/jsm/postprocessing/ShaderPass.js',
  'examples/jsm/postprocessing/MaskPass.js',
  'examples/jsm/shaders/CopyShader.js',
  'examples/jsm/shaders/LuminosityHighPassShader.js',
  'examples/jsm/shaders/OutputShader.js'
];
function isCDN(url) {
  return url.indexOf(CDN_BASE) === 0;
}
function precacheOne(cache, url) {
  return fetch(url).then(function (res) {
    if (res && (res.ok || res.type === 'opaque')) return cache.put(url, res);
  }).catch(function () {});
}
self.addEventListener('install', (e) => {
  e.waitUntil(Promise.all([
    caches.open(CACHE).then((c) => Promise.all(CORE.map((u) => precacheOne(c, u)))),
    caches.open(CDN_CACHE).then((c) => Promise.all(CDN_FILES.map((f) => precacheOne(c, CDN_BASE + f))))
  ]).then(() => self.skipWaiting()));
});
self.addEventListener('activate', (e) => { e.waitUntil(caches.keys().then((keys) => Promise.all(keys.filter(isOwnCache).map((k) => caches.delete(k)))).then(() => self.clients.claim())); });
self.addEventListener('fetch', (e) => {
  if (e.request.method !== 'GET') return;
  if (isCDN(e.request.url)) {
    // cache-first للـCDN المعروف: precache عند التثبيت + runtime كاحتياطي
    e.respondWith(caches.open(CDN_CACHE).then((cache) => cache.match(e.request).then((hit) => {
      if (hit) return hit;
      return fetch(e.request).then((res) => {
        if (res && (res.ok || res.type === 'opaque')) cache.put(e.request, res.clone());
        return res;
      }).catch(() => new Response('', { status: 504, statusText: 'offline' }));
    })));
    return;
  }
  e.respondWith(caches.match(e.request, { ignoreSearch: true }).then((r) => {
    if (r) return r;
    return fetch(e.request).then((res) => {
      if (res && res.ok && new URL(e.request.url).origin === self.location.origin) {
        const copy = res.clone();
        caches.open(CACHE).then((c) => c.put(e.request, copy));
      }
      return res;
    }).catch(() => {
      if (e.request.mode === 'navigate') return caches.match('./index.html');
      return new Response('', { status: 504, statusText: 'offline' });
    });
  }));
});

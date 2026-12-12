// Service worker قديم كان بيخزن نسخة اللعبة القديمة. ده بيشيل نفسه ويمسح الكاش.
self.addEventListener('install', () => self.skipWaiting());
self.addEventListener('activate', (e) => {
  e.waitUntil((async () => {
    try {
      const keys = await caches.keys();
      await Promise.all(keys.filter(k => k.indexOf('galaxy-runner') === 0).map(k => caches.delete(k)));
      await self.registration.unregister();
    } catch (err) {}
  })());
});

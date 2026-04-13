const CACHE_NAME = 'magnetic-v1';
const ASSETS = [
  '/',
  '/index.html',
  '/manifest.json',
  'https://fonts.googleapis.com/css2?family=Cormorant+Garamond:wght@400;500;600;700&family=Inter:wght@400;500;600&display=swap',
  'https://fonts.gstatic.com/s/cormorantgaramond/v20/pmcnZqzRfxT0q3_4iVxOPCh2rBQCbEpVBUlZhOLJvAf8jO5OBzJfJ2JcDNEfp59R2TmSBF2g.0.woff2',
  'https://fonts.gstatic.com/s/inter/v13/UcCO3FwrK3iLTeHAPMtMertP.woff2'
];

self.addEventListener('install', event => {
  event.waitUntil(
    caches.open(CACHE_NAME).then(cache => {
      return cache.addAll(ASSETS).catch(err => {
        console.warn('Some assets failed to cache:', err);
        return cache.addAll(ASSETS.slice(0, 3)); // Cache only essential files
      });
    })
  );
  self.skipWaiting();
});

self.addEventListener('activate', event => {
  event.waitUntil(
    caches.keys().then(names => {
      return Promise.all(names.map(name => {
        if (name !== CACHE_NAME) {
          return caches.delete(name);
        }
      }));
    })
  );
  self.clients.claim();
});

self.addEventListener('fetch', event => {
  // Skip non-GET requests
  if (event.request.method !== 'GET') {
    return;
  }

  event.respondWith(
    caches.match(event.request).then(response => {
      if (response) {
        return response;
      }

      return fetch(event.request).then(response => {
        // Don't cache non-successful responses
        if (!response || response.status !== 200 || response.type === 'error') {
          return response;
        }

        // Clone and cache successful responses
        const responseToCache = response.clone();
        caches.open(CACHE_NAME).then(cache => {
          cache.put(event.request, responseToCache);
        });

        return response;
      }).catch(() => {
        // Return cached response if network fails
        return caches.match(event.request);
      });
    })
  );
});

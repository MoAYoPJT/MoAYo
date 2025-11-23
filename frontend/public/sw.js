/**
 * public/sw.js
 * Service Worker for caching strategies
 */

import { precacheAndRoute, cleanupOutdatedCaches } from 'workbox-precaching';
import { registerRoute } from 'workbox-routing';
import { StaleWhileRevalidate, CacheFirst, NetworkFirst } from 'workbox-strategies';
import { ExpirationPlugin } from 'workbox-expiration';

// Vite가 생성한 __WB_MANIFEST를 처리
precacheAndRoute(self.__WB_MANIFEST || []);
cleanupOutdatedCaches();

// API 캐싱 전략 - Stale While Revalidate
registerRoute(
  ({ url }) => url.pathname.startsWith('/api/'),
  new StaleWhileRevalidate({
    cacheName: 'api-cache',
    plugins: [
      new ExpirationPlugin({
        maxAgeSeconds: 60 * 60, // 1시간
        maxEntries: 100
      })
    ]
  })
);

// 정적 이미지 캐싱 전략 - Cache First
registerRoute(
  ({ url }) => url.pathname.match(/\.(png|jpg|jpeg|svg|webp|gif|ico)$/),
  new CacheFirst({
    cacheName: 'images-cache',
    plugins: [
      new ExpirationPlugin({
        maxAgeSeconds: 30 * 24 * 60 * 60, // 30일
        maxEntries: 200
      })
    ]
  })
);

// CSS 및 JS 파일 캐싱 전략
registerRoute(
  ({ url }) => url.pathname.match(/\.(css|js)$/),
  new CacheFirst({
    cacheName: 'assets-cache',
    plugins: [
      new ExpirationPlugin({
        maxAgeSeconds: 7 * 24 * 60 * 60, // 7일
        maxEntries: 50
      })
    ]
  })
);

// 폰트 파일 캐싱 전략
registerRoute(
  ({ url }) => url.pathname.match(/\.(woff|woff2|ttf|eot)$/),
  new CacheFirst({
    cacheName: 'fonts-cache',
    plugins: [
      new ExpirationPlugin({
        maxAgeSeconds: 365 * 24 * 60 * 60, // 1년
        maxEntries: 20
      })
    ]
  })
);

// 동적 컨텐츠 (알림, 사용자 데이터) - Network First
registerRoute(
  ({ url }) => url.pathname.includes('/notifications') || url.pathname.includes('/users/profile'),
  new NetworkFirst({
    cacheName: 'dynamic-cache',
    networkTimeoutSeconds: 3,
    plugins: [
      new ExpirationPlugin({
        maxAgeSeconds: 10 * 60, // 10분
        maxEntries: 50
      })
    ]
  })
);

// 오프라인 폴백
self.addEventListener('fetch', (event) => {
  if (event.request.destination === 'document') {
    event.respondWith(
      fetch(event.request).catch(() => {
        return caches.match('/index.html');
      })
    );
  }
});

// Service Worker 업데이트 알림
self.addEventListener('message', (event) => {
  if (event.data && event.data.type === 'SKIP_WAITING') {
    self.skipWaiting();
  }
});

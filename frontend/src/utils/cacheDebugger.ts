/**
 * src/utils/cacheDebugger.ts
 * 캐싱 디버깅 및 모니터링 유틸리티
 */

export class CacheDebugger {
  static logCacheInfo(message: string, data?: unknown) {
    if (import.meta.env.DEV) {
      console.log(`[Cache] ${message}`, data);
    }
  }

  static async checkCacheStatus() {
    if ('caches' in window) {
      const cacheNames = await caches.keys();
      console.log('[Cache] 활성 캐시:', cacheNames);
      
      for (const cacheName of cacheNames) {
        const cache = await caches.open(cacheName);
        const keys = await cache.keys();
        console.log(`[Cache] ${cacheName}: ${keys.length}개 항목`);
      }
    }
  }

  static async getCacheSize() {
    if ('caches' in window) {
      const cacheNames = await caches.keys();
      let totalSize = 0;
      
      for (const cacheName of cacheNames) {
        const cache = await caches.open(cacheName);
        const keys = await cache.keys();
        
        for (const request of keys) {
          const response = await cache.match(request);
          if (response) {
            const blob = await response.blob();
            totalSize += blob.size;
          }
        }
      }
      
      console.log(`[Cache] 총 캐시 크기: ${(totalSize / 1024 / 1024).toFixed(2)} MB`);
      return totalSize;
    }
    return 0;
  }

  static async clearAllCaches() {
    if ('caches' in window) {
      const cacheNames = await caches.keys();
      await Promise.all(cacheNames.map(name => caches.delete(name)));
      console.log('[Cache] 모든 캐시 삭제됨');
    }
  }

  static async clearSpecificCache(cacheName: string) {
    if ('caches' in window) {
      await caches.delete(cacheName);
      console.log(`[Cache] ${cacheName} 캐시 삭제됨`);
    }
  }
}

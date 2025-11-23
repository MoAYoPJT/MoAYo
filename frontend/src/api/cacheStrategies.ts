/**
 * src/api/cacheStrategies.ts
 * API 엔드포인트별 캐싱 전략 및 설정
 */

import { CacheDebugger } from '@/utils/cacheDebugger';

// 캐싱 전략 타입
export type CacheStrategy = 'long' | 'medium' | 'short' | 'none';

// API 엔드포인트별 캐싱 설정
export const CACHE_CONFIG = {
  // 장기간 캐싱 - 자주 변경되지 않는 데이터
  LONG_TERM: {
    maxAgeSeconds: 6 * 60 * 60, // 6시간
    maxEntries: 100,
    strategy: 'long' as CacheStrategy
  },
  
  // 중간 기간 캐싱 - 정기적으로 변경되는 데이터
  MEDIUM_TERM: {
    maxAgeSeconds: 60 * 60, // 1시간
    maxEntries: 100,
    strategy: 'medium' as CacheStrategy
  },
  
  // 단기간 캐싱 - 자주 변경되는 데이터
  SHORT_TERM: {
    maxAgeSeconds: 10 * 60, // 10분
    maxEntries: 50,
    strategy: 'short' as CacheStrategy
  }
} as const;

// 엔드포인트별 캐싱 전략 매핑
export const ENDPOINT_CACHE_STRATEGIES = {
  // 메인 데이터 - 중간 기간
  '/api/main': CACHE_CONFIG.MEDIUM_TERM,
  
  // 공지사항 목록 - 중간 기간
  '/api/notices': CACHE_CONFIG.MEDIUM_TERM,
  '/api/notifications': CACHE_CONFIG.SHORT_TERM,
  
  // 축제 데이터 - 중간 기간
  '/api/festivals': CACHE_CONFIG.MEDIUM_TERM,
  
  // 커뮤니티 데이터 - 중간 기간
  '/api/community/topics': CACHE_CONFIG.MEDIUM_TERM,
  '/api/community/posts': CACHE_CONFIG.MEDIUM_TERM,
  
  // 사용자 데이터 - 단기간
  '/api/users/profile': CACHE_CONFIG.SHORT_TERM,
  '/api/bookmark': CACHE_CONFIG.SHORT_TERM,
  
  // 정적 데이터 - 장기간
  '/api/announcements': CACHE_CONFIG.LONG_TERM,
  '/api/keywords': CACHE_CONFIG.LONG_TERM,
  '/api/regions': CACHE_CONFIG.LONG_TERM,
} as const;

// 특정 URL에 대한 캐싱 설정 조회
export const getCacheConfigForUrl = (url: string) => {
  for (const [pattern, config] of Object.entries(ENDPOINT_CACHE_STRATEGIES)) {
    if (url.includes(pattern)) {
      return config;
    }
  }
  return CACHE_CONFIG.MEDIUM_TERM; // 기본값
};

// 캐싱이 필요한지 판단
export const shouldUseCache = (url: string, method?: string): boolean => {
  // POST, PUT, DELETE, PATCH 요청은 캐싱하지 않음
  if (method && !['GET', 'HEAD'].includes(method.toUpperCase())) {
    return false;
  }
  
  // API 엔드포인트가 아니면 캐싱하지 않음
  if (!url.includes('/api/')) {
    return false;
  }
  
  // 테스트/mock API는 별도 처리
  if (url.includes('mock') || url.includes('localhost:3000')) {
    return false;
  }
  
  return true;
};

// API 응답 캐싱 전용 클래스
export class ApiCacheManager {
  private static instance: ApiCacheManager;
  private cacheName = 'api-cache';
  
  static getInstance(): ApiCacheManager {
    if (!ApiCacheManager.instance) {
      ApiCacheManager.instance = new ApiCacheManager();
    }
    return ApiCacheManager.instance;
  }
  
  // 캐시에서 데이터 조회
  async get<T>(key: string): Promise<T | null> {
    try {
      const cache = await caches.open(this.cacheName);
      const response = await cache.match(key);
      
      if (response) {
        CacheDebugger.logCacheInfo(`Cache hit for: ${key}`);
        return await response.json();
      }
      
      return null;
    } catch (error) {
      CacheDebugger.logCacheInfo(`Cache get error for ${key}:`, error);
      return null;
    }
  }
  
  // 캐시에 데이터 저장
  async set<T>(key: string, data: T, maxAgeSeconds: number): Promise<void> {
    try {
      const cache = await caches.open(this.cacheName);
      
      // 만료 시간 설정
      const headers = new Headers({
        'Content-Type': 'application/json',
        'Cache-Control': `max-age=${maxAgeSeconds}`,
        'sw-timestamp': Date.now().toString(),
      });
      
      const response = new Response(JSON.stringify(data), {
        status: 200,
        statusText: 'OK',
        headers,
      });
      
      await cache.put(key, response);
      CacheDebugger.logCacheInfo(`Cached data for: ${key}`);
    } catch (error) {
      CacheDebugger.logCacheInfo(`Cache set error for ${key}:`, error);
    }
  }
  
  // 캐시 무효화
  async invalidate(pattern?: string): Promise<void> {
    try {
      const cache = await caches.open(this.cacheName);
      
      if (pattern) {
        const keys = await cache.keys();
        for (const key of keys) {
          if (key.url.includes(pattern)) {
            await cache.delete(key);
            CacheDebugger.logCacheInfo(`Invalidated cache for: ${key.url}`);
          }
        }
      } else {
        await caches.delete(this.cacheName);
        CacheDebugger.logCacheInfo('All API cache invalidated');
      }
    } catch (error) {
      CacheDebugger.logCacheInfo('Cache invalidation error:', error);
    }
  }
  
  // 캐시 통계 정보
  async getCacheStats() {
    const cache = await caches.open(this.cacheName);
    const keys = await cache.keys();
    
    let totalSize = 0;
    const entries: Array<{ url: string; timestamp: number; size: number }> = [];
    
    for (const key of keys) {
      const response = await cache.match(key);
      if (response) {
        const blob = await response.blob();
        const timestamp = parseInt(response.headers.get('sw-timestamp') || '0');
        
        entries.push({
          url: key.url,
          timestamp,
          size: blob.size,
        });
        
        totalSize += blob.size;
      }
    }
    
    return {
      totalEntries: keys.length,
      totalSize,
      totalSizeMB: (totalSize / 1024 / 1024).toFixed(2),
      entries,
    };
  }
}

// API 캐싱 데코레이터
export const withCache = <T extends (...args: any[]) => Promise<any>>(
  fn: T,
  cacheKey?: string,
  cacheStrategy?: CacheStrategy
): T => {
  return ((...args: any[]) => {
    const cacheManager = ApiCacheManager.getInstance();
    const method = args[1]?.method || args[2]?.method || 'GET';
    const url = args[0] || args[1]?.url || args[2]?.url;
    
    // 캐싱 조건 확인
    if (!shouldUseCache(url, method)) {
      return fn(...args);
    }
    
    const key = cacheKey || `${url}-${JSON.stringify(args.slice(1))}`;
    const config = cacheStrategy ? CACHE_CONFIG[cacheStrategy.toUpperCase() as keyof typeof CACHE_CONFIG] : getCacheConfigForUrl(url);
    
    return (async () => {
      try {
        // 캐시에서 먼저 조회
        const cachedData = await cacheManager.get(key);
        if (cachedData) {
          return cachedData;
        }
        
        // 원본 함수 호출
        const result = await fn(...args);
        
        // 결과 캐싱
        await cacheManager.set(key, result, config.maxAgeSeconds);
        
        return result;
      } catch (error) {
        CacheDebugger.logCacheInfo(`API call failed: ${url}`, error);
        throw error;
      }
    }) as any;
  }) as T;
};

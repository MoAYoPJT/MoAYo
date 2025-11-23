/**
 * src/hooks/useCachedApi.ts
 * API 캐싱을 위한 커스텀 훅
 */

import { useState, useEffect, useCallback } from 'react';
import { ApiCacheManager, getCacheConfigForUrl, shouldUseCache } from '@/api/cacheStrategies';
import { CacheDebugger } from '@/utils/cacheDebugger';

interface UseCachedApiOptions<T> {
  url: string;
  method?: string;
  data?: T;
  cacheStrategy?: 'long' | 'medium' | 'short';
  refetchInterval?: number;
  enabled?: boolean;
  onSuccess?: (data: T) => void;
  onError?: (error: Error) => void;
}

interface UseCachedApiResult<T> {
  data: T | null;
  loading: boolean;
  error: Error | null;
  refetch: () => Promise<void>;
  clearCache: () => Promise<void>;
  cacheHit: boolean;
  cacheStats?: {
    size: number;
    entries: number;
  };
}

export const useCachedApi = <T = unknown>(options: UseCachedApiOptions<T>): UseCachedApiResult<T> => {
  const {
    url,
    method = 'GET',
    data,
    cacheStrategy,
    refetchInterval,
    enabled = true,
    onSuccess,
    onError
  } = options;

  const [apiData, setApiData] = useState<T | null>(null);
  const [loading, setLoading] = useState<boolean>(true);
  const [error, setError] = useState<Error | null>(null);
  const [cacheHit, setCacheHit] = useState<boolean>(false);
  const [cacheStats, setCacheStats] = useState<{ size: number; entries: number } | undefined>();

  const fetchData = useCallback(async (forceRefresh = false) => {
    if (!enabled || !url) return;

    setLoading(true);
    setError(null);

    try {
      const cacheManager = ApiCacheManager.getInstance();
      const shouldCache = shouldUseCache(url, method) && !forceRefresh;
      const cacheConfig = cacheStrategy ? undefined : getCacheConfigForUrl(url);
      
      let result: T | null = null;

      if (shouldCache) {
        // 캐시에서 먼저 조회
        const cacheKey = `${url}-${JSON.stringify(data || {})}`;
        result = await cacheManager.get<T>(cacheKey);
        
        if (result) {
          setCacheHit(true);
          CacheDebugger.logCacheInfo(`Cache hit for ${url}`);
          setApiData(result);
          
          // 캐시 통계 업데이트
          const stats = await cacheManager.getCacheStats();
          setCacheStats({
            size: parseFloat(stats.totalSizeMB),
            entries: stats.totalEntries
          });
          
          setLoading(false);
          
          if (onSuccess) {
            onSuccess(result);
          }
          
          return;
        }
      }

      setCacheHit(false);

      // 원본 API 호출
      if (import.meta.env.VITE_USE_MOCK_API === "true") {
        // Mock API 사용 시 기존 로직 유지
        result = await fetchMockApi(url) as T;
      } else {
        // 실제 API 호출
        const config: RequestInit = {
          method: method.toUpperCase(),
          headers: {
            'Content-Type': 'application/json',
          },
        };

        if (data && ['POST', 'PUT', 'PATCH'].includes(method.toUpperCase())) {
          config.body = JSON.stringify(data);
        }

        const response = await fetch(url, config);
        if (!response.ok) {
          throw new Error(`API 요청 실패: ${response.status} ${response.statusText}`);
        }
        
        result = await response.json();
      }

      setApiData(result);

      // 결과 캐싱
      if (shouldCache && result) {
        const cacheKey = `${url}-${JSON.stringify(data || {})}`;
        const maxAgeSeconds = cacheStrategy 
          ? (cacheStrategy === 'long' ? 6 * 60 * 60 : cacheStrategy === 'short' ? 10 * 60 : 60 * 60)
          : cacheConfig?.maxAgeSeconds || 60 * 60;
          
        await cacheManager.set(cacheKey, result, maxAgeSeconds);
        CacheDebugger.logCacheInfo(`Cached data for ${url}`);
      }

      if (onSuccess && result) {
        onSuccess(result);
      }

    } catch (err) {
      const error = err instanceof Error ? err : new Error('알 수 없는 오류가 발생했습니다');
      setError(error);
      CacheDebugger.logCacheInfo(`API call failed for ${url}:`, err);
      
      if (onError) {
        onError(error);
      }
    } finally {
      setLoading(false);
    }
  }, [url, method, data, cacheStrategy, enabled, onSuccess, onError]);

  // 초기 데이터 로드
  useEffect(() => {
    fetchData();
  }, [fetchData]);

  // 주기적 갱신
  useEffect(() => {
    if (!refetchInterval || !enabled) return;

    const interval = setInterval(() => {
      fetchData(true); // 강제 새로고침
    }, refetchInterval);

    return () => clearInterval(interval);
  }, [fetchData, refetchInterval, enabled]);

  // 캐시 초기화
  const clearCache = useCallback(async () => {
    const cacheManager = ApiCacheManager.getInstance();
    await cacheManager.invalidate(url);
    setApiData(null);
    setCacheHit(false);
    setCacheStats(undefined);
    CacheDebugger.logCacheInfo(`Cache cleared for ${url}`);
  }, [url]);

  return {
    data: apiData,
    loading,
    error,
    refetch: () => fetchData(true),
    clearCache,
    cacheHit,
    cacheStats
  };
};

// Mock API 함수 (기존 로직 유지)
async function fetchMockApi(url: string): Promise<unknown> {
  // 기존 Mock API 로직을 여기서 처리
  
  if (url.includes('/api/main')) {
    const { getMainData } = await import('@/mocks/api');
    return getMainData();
  }
  
  if (url.includes('/api/notices')) {
    const { getAllNotices } = await import('@/mocks/api');
    return getAllNotices();
  }
  
  if (url.includes('/api/festivals')) {
    const { getAllFestivals } = await import('@/mocks/api');
    return getAllFestivals();
  }
  
  throw new Error(`Mock API not implemented for ${url}`);
}

// 특정 데이터를 위한 특수화된 훅들
export const useMainData = () => {
  return useCachedApi({
    url: '/api/main',
    cacheStrategy: 'medium',
    refetchInterval: 5 * 60 * 1000, // 5분마다 갱신
  });
};

export const useNotices = () => {
  return useCachedApi({
    url: '/api/notices',
    cacheStrategy: 'medium',
    refetchInterval: 10 * 60 * 1000, // 10분마다 갱신
  });
};

export const useFestivals = () => {
  return useCachedApi({
    url: '/api/festivals',
    cacheStrategy: 'medium',
    refetchInterval: 30 * 60 * 1000, // 30분마다 갱신
  });
};

export const useNotifications = () => {
  return useCachedApi({
    url: '/api/notifications',
    cacheStrategy: 'short',
    refetchInterval: 2 * 60 * 1000, // 2분마다 갱신
  });
};

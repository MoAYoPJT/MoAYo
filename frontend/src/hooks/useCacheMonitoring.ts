/**
 * src/hooks/useCacheMonitoring.ts
 * 캐싱 상태 모니터링 및 관리용 커스텀 훅
 */

import { useState, useEffect, useCallback } from 'react';
import { CacheDebugger } from '@/utils/cacheDebugger';
import { ApiCacheManager } from '@/api/cacheStrategies';

interface CacheStats {
  totalEntries: number;
  totalSize: number;
  totalSizeMB: string;
  entries: Array<{
    url: string;
    timestamp: number;
    size: number;
  }>;
}

interface UseCacheMonitoringResult {
  cacheStats: CacheStats | null;
  loading: boolean;
  error: string | null;
  refreshStats: () => Promise<void>;
  clearAllCache: () => Promise<void>;
  clearCacheByPattern: (pattern: string) => Promise<void>;
  cacheInfo: Array<{
    name: string;
    entryCount: number;
    sizeInMB: number;
  }>;
}

export const useCacheMonitoring = (): UseCacheMonitoringResult => {
  const [cacheStats, setCacheStats] = useState<CacheStats | null>(null);
  const [loading, setLoading] = useState<boolean>(true);
  const [error, setError] = useState<string | null>(null);
  const [cacheInfo, setCacheInfo] = useState<Array<{
    name: string;
    entryCount: number;
    sizeInMB: number;
  }>>([]);

  const refreshStats = useCallback(async () => {
    setLoading(true);
    setError(null);

    try {
      const cacheManager = ApiCacheManager.getInstance();
      
      // API 캐시 통계
      const apiStats = await cacheManager.getCacheStats();
      setCacheStats(apiStats);
      
      // 전체 브라우저 캐시 정보
      const allCacheInfo: Array<{
        name: string;
        entryCount: number;
        sizeInMB: number;
      }> = [];
      
      if ('caches' in window) {
        const cacheNames = await caches.keys();
        
        for (const cacheName of cacheNames) {
          try {
            const cache = await caches.open(cacheName);
            const keys = await cache.keys();
            
            let sizeInBytes = 0;
            for (const key of keys) {
              const response = await cache.match(key);
              if (response) {
                const blob = await response.blob();
                sizeInBytes += blob.size;
              }
            }
            
            allCacheInfo.push({
              name: cacheName,
              entryCount: keys.length,
              sizeInMB: sizeInBytes / 1024 / 1024
            });
          } catch (err) {
            console.warn(`Failed to get info for cache ${cacheName}:`, err);
          }
        }
      }
      
      setCacheInfo(allCacheInfo);
      
    } catch (err) {
      const errorMessage = err instanceof Error ? err.message : '캐시 통계 조회 실패';
      setError(errorMessage);
      console.error('Cache monitoring error:', err);
    } finally {
      setLoading(false);
    }
  }, []);

  const clearAllCache = useCallback(async () => {
    try {
      setLoading(true);
      setError(null);
      
      // 모든 캐시 삭제
      await CacheDebugger.clearAllCaches();
      
      // 상태 초기화
      setCacheStats(null);
      setCacheInfo([]);
      
      console.log('[Cache Monitor] 모든 캐시가 삭제되었습니다');
      
    } catch (err) {
      const errorMessage = err instanceof Error ? err.message : '캐시 삭제 실패';
      setError(errorMessage);
      console.error('Cache clear error:', err);
    } finally {
      setLoading(false);
    }
  }, []);

  const clearCacheByPattern = useCallback(async (pattern: string) => {
    try {
      setLoading(true);
      setError(null);
      
      const cacheManager = ApiCacheManager.getInstance();
      await cacheManager.invalidate(pattern);
      
      // 통계 갱신
      await refreshStats();
      
      console.log(`[Cache Monitor] 패턴 "${pattern}"과 일치하는 캐시가 삭제되었습니다`);
      
    } catch (err) {
      const errorMessage = err instanceof Error ? err.message : '패턴 기반 캐시 삭제 실패';
      setError(errorMessage);
      console.error('Pattern cache clear error:', err);
    } finally {
      setLoading(false);
    }
  }, [refreshStats]);

  // 컴포넌트 마운트 시 통계 로드
  useEffect(() => {
    refreshStats();
  }, [refreshStats]);

  return {
    cacheStats,
    loading,
    error,
    refreshStats,
    clearAllCache,
    clearCacheByPattern,
    cacheInfo
  };
};

// Service Worker 상태 모니터링 훅
export const useServiceWorkerMonitoring = () => {
  const [swStatus, setSwStatus] = useState<{
    supported: boolean;
    registered: boolean;
    active: boolean;
    updating: boolean;
    error: string | null;
  }>({
    supported: false,
    registered: false,
    active: false,
    updating: false,
    error: null
  });

  useEffect(() => {
    if (!('serviceWorker' in navigator)) {
      setSwStatus(prev => ({
        ...prev,
        supported: false,
        error: 'Service Worker가 지원되지 않습니다'
      }));
      return;
    }

    setSwStatus(prev => ({ ...prev, supported: true }));

    // Service Worker 상태 모니터링
    const updateStatus = async () => {
      const controller = navigator.serviceWorker.controller;
      const registration = await navigator.serviceWorker.getRegistration();
      
      setSwStatus(prev => ({
        ...prev,
        registered: !!registration,
        active: !!controller,
        updating: !!registration?.installing
      }));
    };

    navigator.serviceWorker.addEventListener('controllerchange', updateStatus);
    navigator.serviceWorker.ready.then(updateStatus);

    // 주기적 상태 체크
    const interval = setInterval(updateStatus, 5000);

    return () => {
      navigator.serviceWorker.removeEventListener('controllerchange', updateStatus);
      clearInterval(interval);
    };
  }, []);

  const updateServiceWorker = useCallback(async () => {
    try {
      setSwStatus(prev => ({ ...prev, updating: true, error: null }));
      
      const registration = await navigator.serviceWorker.getRegistration();
      if (registration?.waiting) {
        registration.waiting.postMessage({ type: 'SKIP_WAITING' });
      }
      
      // 업데이트 후 페이지 새로고침
      setTimeout(() => {
        window.location.reload();
      }, 1000);
      
    } catch (err) {
      const errorMessage = err instanceof Error ? err.message : 'Service Worker 업데이트 실패';
      setSwStatus(prev => ({ ...prev, error: errorMessage, updating: false }));
    }
  }, []);

  return {
    ...swStatus,
    updateServiceWorker
  };
};

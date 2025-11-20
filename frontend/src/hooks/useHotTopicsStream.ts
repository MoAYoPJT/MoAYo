import { useEffect, useMemo, useRef, useState } from 'react';

type HotTopicStreamTopic = {
  topic_id: number;
  topic_name: string;
  post_count: number;
  rank: number;
};

type HotTopicStreamPayload = {
  topics: HotTopicStreamTopic[];
  updated_at?: string;
};

export interface UseHotTopicsStreamOptions {
  updateInterval?: number;
  autoReconnect?: boolean;
  reconnectDelayMs?: number;
}

const DEFAULT_UPDATE_INTERVAL = 3600;
const DEFAULT_RECONNECT_DELAY = 5000;

const BASE_URL = import.meta.env.VITE_BASE_URL || 'http://localhost:8000';
const STREAM_URL = `${BASE_URL}/api/community/hot-topics/stream`;

/** 커뮤니티 핫토픽 SSE 스트림을 구독하는 훅 */
export const useHotTopicsStream = (
  options?: UseHotTopicsStreamOptions
): {
  topics: HotTopicStreamTopic[];
  isConnected: boolean;
  error: string | null;
  lastUpdatedAt: string | null;
} => {
  // 옵션 기본값 설정
  const {
    updateInterval = DEFAULT_UPDATE_INTERVAL,
    autoReconnect = true,
    reconnectDelayMs = DEFAULT_RECONNECT_DELAY,
  } = options ?? {};

  // 스트림에서 내려온 토픽 리스트
  const [topics, setTopics] = useState<HotTopicStreamTopic[]>([]);
  // SSE 연결 여부
  const [isConnected, setIsConnected] = useState(false);
  // SSE 오류 메시지
  const [error, setError] = useState<string | null>(null);
  // 마지막 업데이트 기준 시각
  const [lastUpdatedAt, setLastUpdatedAt] = useState<string | null>(null);

  // 현재 EventSource 인스턴스 보관
  const eventSourceRef = useRef<EventSource | null>(null);
  // 재연결 타이머 핸들
  const reconnectTimeoutRef = useRef<ReturnType<typeof setTimeout> | null>(
    null
  );

  useEffect(() => {
    const connect = () => {
      try {
        const streamUrl = new URL(STREAM_URL);
        streamUrl.searchParams.set('update_interval', String(updateInterval));

        // SSE 연결 시작
        const eventSource = new EventSource(streamUrl.toString());
        eventSourceRef.current = eventSource;

        // 연결 성공
        eventSource.onopen = () => {
          setIsConnected(true);
          setError(null);
        };

        // 메시지 수신
        eventSource.onmessage = (event) => {
          try {
            const payload = JSON.parse(event.data) as HotTopicStreamPayload;
            if (Array.isArray(payload.topics)) {
              setTopics(payload.topics);
            }
            setLastUpdatedAt(payload.updated_at ?? new Date().toISOString());
          } catch (parseError) {
            console.error('핫토픽 SSE 데이터 파싱 실패:', parseError);
          }
        };

        // 오류 발생 시 연결 종료 및 재시도
        eventSource.onerror = (event) => {
          console.error('핫토픽 SSE 오류:', event);
          setIsConnected(false);
          setError('핫토픽 정보를 불러오는 중 문제가 발생했습니다.');
          eventSource.close();

          if (autoReconnect) {
            reconnectTimeoutRef.current = setTimeout(() => {
              connect();
            }, reconnectDelayMs);
          }
        };
      } catch (connectionError) {
        console.error('핫토픽 SSE 연결 실패:', connectionError);
        setError('핫토픽 정보를 불러오는 데 실패했습니다.');
      }
    };

    connect();

    return () => {
      if (eventSourceRef.current) {
        eventSourceRef.current.close();
      }
      if (reconnectTimeoutRef.current) {
        clearTimeout(reconnectTimeoutRef.current);
      }
    };
  }, [updateInterval, autoReconnect, reconnectDelayMs]);

  return useMemo(
    () => ({
      topics,
      isConnected,
      error,
      lastUpdatedAt,
    }),
    [topics, isConnected, error, lastUpdatedAt]
  );
};

export type HotTopicsStreamData = HotTopicStreamTopic;

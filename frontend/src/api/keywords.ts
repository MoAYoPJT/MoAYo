// Keyword API
import { getRequest, patchRequest } from './requests';

// 키워드 항목 타입
export type KeywordItem = {
  id: number;
  keyword: string;
  is_active: boolean;
};

// 키워드 목록 응답 타입
export type KeywordListResponse = {
  keywords: KeywordItem[];
};

// 키워드 구독 상태 동기화 요청 타입
export type KeywordSubscriptionSyncRequest = {
  keyword_ids: number[];
};

// 키워드 구독 상태 동기화 응답 타입
export type KeywordSubscriptionSyncResponse = {
  message: string;
  updated_at: string;
};

/**
 * 사용자 구독 키워드 목록 조회
 * @returns Promise<KeywordListResponse>
 */
export const getKeywordSubscriptions = async (): Promise<KeywordListResponse> => {
  return getRequest<KeywordListResponse>('/notifications/keywords/subscriptions');
};

/**
 * 사용자 키워드 구독 상태 동기화
 * @param keywordIds - 활성화 상태로 유지할 키워드 ID 목록
 * @returns Promise<KeywordSubscriptionSyncResponse>
 */
export const updateKeywordSubscriptions = async (
  keywordIds: number[]
): Promise<KeywordSubscriptionSyncResponse> => {
  return patchRequest<KeywordSubscriptionSyncResponse, KeywordSubscriptionSyncRequest>(
    '/notifications/keywords/subscriptions',
    { keyword_ids: keywordIds }
  );
};


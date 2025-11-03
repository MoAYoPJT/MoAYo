// Crawling Site API
import { getRequest, postRequest, putRequest, deleteRequest } from './requests';

/**
 * 크롤링 대상 사이트 응답 타입
 * 백엔드 필드명: crawlsite_name, crawlsite_url
 */
export interface CrawlingSiteResponse {
  id: number;
  crawlsite_name: string;
  crawlsite_url: string;
  is_active: boolean;
  created_at: string;
  updated_at: string;
}

/**
 * 크롤링 사이트 생성 요청용 크롤링 대상 아이템
 */
export interface CrawlingSiteCreateItem {
  crawlsite_name: string;
  crawlsite_url: string;
  is_active?: boolean;
}

/**
 * 크롤링 사이트 수정 요청용 크롤링 대상 아이템 (ID 포함)
 */
export interface CrawlingSiteUpsertItem {
  id?: number;
  crawlsite_name: string;
  crawlsite_url: string;
  is_active?: boolean;
}

/**
 * 크롤링 사이트 생성 요청 데이터 타입
 * 백엔드 API: POST /admin/site
 */
export interface SiteCreateRequest {
  name: string;
  base_url: string;
  region_code?: string | null;
  crawl_rule_json?: Record<string, any> | null;
  crawling_sites?: CrawlingSiteCreateItem[] | null;
}

/**
 * 크롤링 사이트 수정 요청 데이터 타입
 * 백엔드 API: PUT /admin/site/{site_id}
 */
export interface SiteUpdateRequest {
  name?: string | null;
  base_url?: string | null;
  region_code?: string | null;
  crawl_rule_json?: Record<string, any> | null;
  crawling_sites?: CrawlingSiteUpsertItem[] | null;
}

/**
 * 크롤링 사이트 응답 데이터 타입
 */
export interface SiteResponse {
  id: number;
  name: string;
  base_url: string;
  region_code: string | null;
  crawl_rule_json: Record<string, any> | null;
  created_at: string;
  updated_at: string;
  crawling_sites: CrawlingSiteResponse[] | null;
}

/**
 * 크롤링 사이트 목록 응답 데이터 타입
 * 백엔드 API: GET /admin/site
 */
export interface SiteListResponse {
  sites: SiteResponse[];
  total: number;
  page: number;
  size: number;
}

/**
 * 크롤링 사이트 목록 조회
 * 페이지네이션 및 필터링을 지원합니다.
 *
 * @param skip - 건너뛸 개수 (기본값: 0)
 * @param limit - 조회할 개수 (기본값: 10)
 * @param isActive - 활성화 필터 (true: 활성만, false: 비활성만, undefined: 전체)
 * @returns Promise<SiteListResponse> - 사이트 목록과 페이지네이션 정보
 */
export const getSites = async (
  skip: number = 0,
  limit: number = 10,
  isActive?: boolean | null
): Promise<SiteListResponse> => {
  const params = new URLSearchParams({
    skip: skip.toString(),
    limit: limit.toString(),
  });

  if (isActive !== undefined && isActive !== null) {
    params.append('is_active', isActive.toString());
  }

  return getRequest<SiteListResponse>(`/admin/site?${params.toString()}`);
};

/**
 * 크롤링 사이트 상세 조회
 *
 * @param siteId - 조회할 사이트 ID
 * @returns Promise<SiteResponse> - 사이트 상세 정보
 */
export const getSite = async (siteId: number): Promise<SiteResponse> => {
  return getRequest<SiteResponse>(`/admin/site/${siteId}`);
};

/**
 * 크롤링 사이트 생성
 *
 * @param data - 사이트 생성 요청 데이터
 * @returns Promise<SiteResponse> - 생성된 사이트 정보
 */
export const createSite = async (
  data: SiteCreateRequest
): Promise<SiteResponse> => {
  return postRequest<SiteResponse, SiteCreateRequest>('/admin/site', data);
};

/**
 * 크롤링 사이트 수정
 *
 * @param siteId - 수정할 사이트 ID
 * @param data - 사이트 수정 요청 데이터
 * @returns Promise<SiteResponse> - 수정된 사이트 정보
 */
export const updateSite = async (
  siteId: number,
  data: SiteUpdateRequest
): Promise<SiteResponse> => {
  return putRequest<SiteResponse, SiteUpdateRequest>(
    `/admin/site/${siteId}`,
    data
  );
};

/**
 * 크롤링 사이트 삭제
 *
 * @param siteId - 삭제할 사이트 ID
 * @returns Promise<{message: string, id: number}> - 삭제 성공 메시지
 */
export const deleteSite = async (
  siteId: number
): Promise<{ message: string; id: number }> => {
  return deleteRequest<{ message: string; id: number }>(
    `/admin/site/${siteId}`
  );
};

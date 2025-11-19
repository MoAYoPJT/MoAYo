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
  crawl_rule_json?: Record<string, any> | null;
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
  crawl_rule_json?: Record<string, any> | null;
}

/**
 * 크롤링 사이트 수정 요청용 크롤링 대상 아이템 (ID 포함)
 */
export interface CrawlingSiteUpsertItem {
  id?: number;
  crawlsite_name: string;
  crawlsite_url: string;
  is_active?: boolean;
  crawl_rule_json?: Record<string, any> | null;
}

/**
 * 크롤링 사이트 생성 요청 데이터 타입
 * 백엔드 API: POST /admin/site
 */
export interface SiteCreateRequest {
  name: string;
  base_url: string;
  region_name?: string | null;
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
  region_name?: string | null;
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
 * @param page - 페이지 번호 (1부터 시작, 기본값: 1)
 * @param pageSize - 페이지당 항목 수 (기본값: 10)
 * @param isActive - 활성화 필터 (true: 활성만, false: 비활성만, undefined: 전체)
 * @param find - 검색어 (사이트명, URL에서 검색)
 * @returns Promise<SiteListResponse> - 사이트 목록과 페이지네이션 정보
 */
export const getSites = async (
  page: number = 1,
  pageSize: number = 10,
  isActive?: boolean | null,
  find?: string | null
): Promise<SiteListResponse> => {
  const params = new URLSearchParams({
    page: page.toString(),
    page_size: pageSize.toString(),
  });

  if (isActive !== undefined && isActive !== null) {
    params.append('is_active', isActive.toString());
  }

  if (find !== undefined && find !== null && find.trim() !== '') {
    params.append('find', find.trim());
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

// ===== 크롤링 로그 API =====

/**
 * 크롤링 로그 검색 필드 타입
 */
export type CrawlLogSearchField = 'ALL' | 'MESSAGE' | 'SITE_NAME';

/**
 * 크롤링 로그 조회 파라미터
 */
export interface CrawlLogQueryParams {
  page?: number;
  page_size?: number;
  level?: string | null;
  crawl_job_id?: number | null;
  find?: string | null;
  start_at?: string | null;
  end_at?: string | null;
  search_field?: CrawlLogSearchField;
}

/**
 * 크롤링 로그 항목 타입
 */
export interface CrawlLogItem {
  id: number;
  crawl_job_id: number | null;
  level: string | null;
  message: string;
  created_at: string;
  crawl_job_status: string | null;
  crawling_site_id: number | null;
  crawling_site_name: string | null;
}

/**
 * 크롤링 로그 목록 응답 타입
 */
export interface CrawlLogListResponse {
  items: CrawlLogItem[];
  total: number;
  page: number;
  size: number;
}

/**
 * 크롤링 로그 목록 조회
 *
 * @param params - 조회 파라미터
 * @returns Promise<CrawlLogListResponse> - 크롤링 로그 목록과 페이지네이션 정보
 */
export const getCrawlLogs = async (
  params: CrawlLogQueryParams = {}
): Promise<CrawlLogListResponse> => {
  const queryParams = new URLSearchParams();

  if (params.page !== undefined) {
    queryParams.append('page', params.page.toString());
  }
  if (params.page_size !== undefined) {
    queryParams.append('page_size', params.page_size.toString());
  }
  if (params.level !== undefined && params.level !== null) {
    queryParams.append('level', params.level);
  }
  if (params.crawl_job_id !== undefined && params.crawl_job_id !== null) {
    queryParams.append('crawl_job_id', params.crawl_job_id.toString());
  }
  if (params.find !== undefined && params.find !== null) {
    queryParams.append('find', params.find);
  }
  if (params.start_at !== undefined && params.start_at !== null) {
    queryParams.append('start_at', params.start_at);
  }
  if (params.end_at !== undefined && params.end_at !== null) {
    queryParams.append('end_at', params.end_at);
  }
  if (params.search_field !== undefined) {
    queryParams.append('search_field', params.search_field);
  }

  const queryString = queryParams.toString();
  const url = queryString
    ? `/admin/crawl-logs?${queryString}`
    : '/admin/crawl-logs';

  return getRequest<CrawlLogListResponse>(url);
};

// ===== 크롤링 스케줄 API =====

/**
 * 크롤링 스케줄 항목 타입
 */
export interface CrawlingScheduleItem {
  region_pattern: string;
  hour: number;
  minute: number;
  enabled: boolean;
}

/**
 * 크롤링 스케줄 목록 응답 타입
 */
export interface CrawlingScheduleListResponse {
  schedules: CrawlingScheduleItem[];
}

/**
 * 크롤링 스케줄 업데이트 요청 타입
 */
export interface CrawlingScheduleUpdateRequest {
  schedules: CrawlingScheduleItem[];
}

/**
 * 크롤링 스케줄 목록 조회
 *
 * @returns Promise<CrawlingScheduleListResponse> - 크롤링 스케줄 목록
 */
export const getCrawlingSchedules =
  async (): Promise<CrawlingScheduleListResponse> => {
    return getRequest<CrawlingScheduleListResponse>(
      '/admin/crawling/schedules'
    );
  };

/**
 * 크롤링 스케줄 업데이트
 *
 * @param data - 스케줄 업데이트 요청 데이터
 * @returns Promise<CrawlingScheduleListResponse> - 업데이트된 스케줄 목록
 */
export const updateCrawlingSchedules = async (
  data: CrawlingScheduleUpdateRequest
): Promise<CrawlingScheduleListResponse> => {
  return putRequest<
    CrawlingScheduleListResponse,
    CrawlingScheduleUpdateRequest
  >('/admin/crawling/schedules', data);
};

// ===== 관리자 대시보드 통계 API =====

/**
 * 대시보드 통계 응답 타입
 */
export interface DashboardStatsResponse {
  total_sites: number;
  next_schedule: {
    region_pattern: string;
    hour: number;
    minute: number;
  } | null;
  latest_crawl_log: {
    created_at: string;
    crawling_site_name: string | null;
    status: string | null;
    level: string | null;
  } | null;
}

/**
 * 관리자 대시보드 통계 조회
 *
 * @returns Promise<DashboardStatsResponse> - 대시보드 통계 정보
 */
export const getDashboardStats = async (): Promise<DashboardStatsResponse> => {
  return getRequest<DashboardStatsResponse>('/admin/dashboard');
};

// ===== 수동 크롤링 API =====

/**
 * 수동 크롤링 결과 타입
 */
export interface ManualCrawlingResponse {
  success: boolean;
  message: string;
  list_items?: number;
  detail_items?: number;
  sites?: string[];
  error?: string;
}

/**
 * 특정 사이트의 수동 크롤링 실행
 *
 * @param siteId - 크롤링할 사이트 ID
 * @returns Promise<ManualCrawlingResponse> - 크롤링 결과
 */
export const triggerManualCrawling = async (
  siteId: number
): Promise<ManualCrawlingResponse> => {
  return postRequest<ManualCrawlingResponse, {}>(`/admin/site/${siteId}/crawl`, {});
};

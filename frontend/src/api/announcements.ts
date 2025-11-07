// Announcements API
import { getRequest } from './requests';

// 첨부파일 타입 정의
export type Attachment = {
  file_name: string;
  file_url: string;
};

// 메인 페이지 데이터 타입 정의
export type AnnouncementItem = {
  id: number;
  title: string;
  summary: string;
  location: string;
  posted_at: string;
  announcement_type: string;
  thumbnail_url: string | null;
};

export type MainAnnouncementsResponse = {
  notices: AnnouncementItem[];
  festivals: AnnouncementItem[];
};

// 목록 조회용 타입 (백엔드 API 응답 구조와 동일)
export type NoticeSearchItem = {
  id: number | null;
  title: string | null;
  summary: string | null;
  location: string | null;
  posted_at: string | null;
  announcement_type: string;
  thumbnail_url: string | null;
  view_count: number | null;
};

export type PaginationMeta = {
  page: number;
  page_size: number;
  total: number;
};

export type NoticeSearchResponse = {
  items: NoticeSearchItem[];
  meta: PaginationMeta;
};

// 상세 조회용 타입
export type AnnouncementDetailResponse = {
  title: string | null;
  content_text: string | null;
  location: string | null;
  origin_url: string;
  posted_at: string | null;
  announcement_type: string;
  view_count: number | null;
  start_at: string | null;
  end_at: string | null;
  thumbnail_url?: string | null;
  images?: string[];
  attachments?: Attachment[];
  is_bookmarked?: boolean;
};

/**
 * 메인 페이지용 공지사항 조회
 * 최신 공지(NOTICE) 3건과 행사(FESTIVAL) 3건을 조회합니다.
 *
 * @param region 지역 필터 (예: "서울특별시 성동구", 선택적)
 * @returns Promise<MainAnnouncementsResponse> - 공지와 축제 데이터
 */
export const getMainAnnouncements = async (
  region?: string | null
): Promise<MainAnnouncementsResponse> => {
  const url = region
    ? `/announcements/main?region=${encodeURIComponent(region)}`
    : '/announcements/main';
  return getRequest<MainAnnouncementsResponse>(url);
};

/**
 * 공지사항 목록 조회
 * 페이지네이션으로 공지사항(NOTICE) 목록을 조회합니다.
 *
 * @param page - 조회할 페이지 (기본값: 1)
 * @param pageSize - 페이지 크기 (기본값: 50)
 * @param region - 지역 필터 (예: "서울특별시 성동구", 선택적)
 * @returns Promise<NoticeSearchResponse> - 공지사항 목록과 페이지네이션 메타데이터
 */
export const getAllNoticesAPI = async (
  page: number = 1,
  pageSize: number = 50,
  region?: string | null
): Promise<NoticeSearchResponse> => {
  const params = new URLSearchParams({
    page: page.toString(),
    page_size: pageSize.toString(),
  });
  
  if (region) {
    params.append('region', region);
  }
  
  return getRequest<NoticeSearchResponse>(
    `/announcements/search/notice?${params.toString()}`
  );
};

/**
 * 축제 목록 조회
 * 페이지네이션으로 축제(FESTIVAL) 목록을 조회합니다.
 *
 * @param page - 조회할 페이지 (기본값: 1)
 * @param pageSize - 페이지 크기 (기본값: 100)
 * @param region - 지역 필터 (예: "서울특별시 성동구", 선택적)
 * @returns Promise<NoticeSearchResponse> - 축제 목록과 페이지네이션 메타데이터
 */
export const getAllFestivalsAPI = async (
  page: number = 1,
  pageSize: number = 100,
  region?: string | null
): Promise<NoticeSearchResponse> => {
  const params = new URLSearchParams({
    page: page.toString(),
    page_size: pageSize.toString(),
  });
  
  if (region) {
    params.append('region', region);
  }
  
  return getRequest<NoticeSearchResponse>(
    `/announcements/search/festival?${params.toString()}`
  );
};

/**
 * 공지사항/축제 상세 조회
 *
 * @param id - 조회할 공지사항/축제 ID
 * @returns Promise<AnnouncementDetailResponse> - 공지사항/축제 상세 정보
 */
export const getAnnouncementDetail = async (
  id: number
): Promise<AnnouncementDetailResponse> => {
  return getRequest<AnnouncementDetailResponse>(`/announcements/${id}`);
};

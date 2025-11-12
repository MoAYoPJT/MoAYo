// Bookmark API
import {
  postRequest,
  deleteRequest,
  getRequest,
  patchRequest,
} from './requests';

// 북마크 생성 요청 타입
export type CreateBookmarkRequest = {
  announcement_id: number;
};

// 북마크 생성 응답 타입
export type CreateBookmarkResponse = {
  user_id: number;
  announcement_id: number;
  created_at: string;
  message: string;
};

// 북마크 삭제 응답 타입
export type DeleteBookmarkResponse = {
  message: string;
};

export type BulkDeleteBookmarkRequest = {
  announcement_ids: number[];
};

export type BulkDeleteBookmarkResponse = {
  deleted_count: number;
  failed_announcement_ids: number[];
  message: string;
};

// 북마크 목록 항목 타입
export type BookmarkItem = {
  user_id: number;
  announcement_id: number;
  created_at: string;
  title: string | null;
  summary?: string | null;
  thumbnail_url: string | null;
  origin_url: string | null;
  posted_at: string | null;
  announcement_type: string | null;
};

export type BookmarkPaginationMeta = {
  page: number;
  page_size: number;
  total: number;
};

// 북마크 목록 응답 타입
export type BookmarkListResponse = {
  bookmarks: BookmarkItem[];
  meta?: BookmarkPaginationMeta;
  total?: number;
  page?: number;
  size?: number;
};

/**
 * 북마크 생성
 * @param announcementId - 북마크할 공지사항 ID
 * @returns Promise<CreateBookmarkResponse>
 */
export const createBookmark = async (
  announcementId: number
): Promise<CreateBookmarkResponse> => {
  return postRequest<CreateBookmarkResponse, CreateBookmarkRequest>(
    '/bookmark/bookmark',
    { announcement_id: announcementId }
  );
};

/**
 * 북마크 삭제
 * @param announcementId - 북마크 해제할 공지사항 ID
 * @returns Promise<DeleteBookmarkResponse>
 */
export const deleteBookmark = async (
  announcementId: number
): Promise<DeleteBookmarkResponse> => {
  return deleteRequest<DeleteBookmarkResponse>(
    `/bookmark/bookmark/${announcementId}`
  );
};

/**
 * 북마크 다중 삭제
 * @param announcementIds - 삭제할 공지사항 ID 배열
 * @returns Promise<BulkDeleteBookmarkResponse>
 */
export const bulkDeleteBookmarks = async (
  announcementIds: number[]
): Promise<BulkDeleteBookmarkResponse> => {
  return patchRequest<BulkDeleteBookmarkResponse, BulkDeleteBookmarkRequest>(
    '/bookmark/bookmark/delete',
    { announcement_ids: announcementIds }
  );
};

/**
 * 북마크 목록 조회
 * @param page - 조회할 페이지 번호 (1부터)
 * @param pageSize - 페이지 크기 (기본값: 10)
 * @returns Promise<BookmarkListResponse>
 */
export const getBookmarks = async (
  page: number = 1,
  pageSize: number = 10
): Promise<BookmarkListResponse> => {
  return getRequest<BookmarkListResponse>(
    `/bookmark/bookmark?page=${page}&page_size=${pageSize}`
  );
};

/**
 * 특정 공지사항의 북마크 상태 확인
 * @param announcementId - 확인할 공지사항 ID
 * @returns Promise<boolean> - 북마크 여부
 */
export const checkBookmarkStatus = async (
  announcementId: number
): Promise<boolean> => {
  try {
    const response = await getBookmarks(1, 10);
    return response.bookmarks.some(
      (bookmark) => bookmark.announcement_id === announcementId
    );
  } catch (error: unknown) {
    // 네트워크 에러, CORS 에러, 인증 에러는 조용히 false 반환
    // (로그인 안된 상태에서 호출될 수 있는 정상적인 에러)
    const err = error as {
      code?: string;
      response?: { status?: number };
    };
    if (
      err?.code === 'ERR_NETWORK' ||
      err?.code === 'ERR_CORS' ||
      err?.response?.status === 401 ||
      err?.response?.status === 403 ||
      err?.response?.status === 500
    ) {
      return false;
    }
    // 예상치 못한 에러만 콘솔에 출력
    console.error('북마크 상태 확인 실패:', error);
    return false;
  }
};

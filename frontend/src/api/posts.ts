// 게시글 관련 API 서비스
import { getRequest } from "./requests";
import type { AnnouncementsResponse, FestivalsResponse } from "../mocks/api";

// API 설정
const API_CONFIG = {
  // Mock API 사용 여부 (개발 중에는 true, 배포 시에는 false)
  USE_MOCK_API: true,

  // 실제 API 엔드포인트
  ENDPOINTS: {
    ANNOUNCEMENTS: "/api/search/notice",
    FESTIVALS: "/api/search/festival",
  },

  // API 기본 설정
  DEFAULT_TIMEOUT: 10000,
  RETRY_ATTEMPTS: 3,
} as const;

// 공지사항 조회 API
export const getAnnouncements = async (
  regions?: string[]
): Promise<AnnouncementsResponse> => {
  if (API_CONFIG.USE_MOCK_API) {
    // Mock API 사용 - mocks/api.ts의 함수 사용
    const { getAnnouncements: getMockAnnouncements } = await import(
      "../mocks/api"
    );
    return getMockAnnouncements(regions);
  }

  // 실제 API 호출 - 쿼리 파라미터로 전달
  const queryParams = regions ? `?regions=${regions.join(",")}` : "";
  return await getRequest<AnnouncementsResponse>(
    `${API_CONFIG.ENDPOINTS.ANNOUNCEMENTS}${queryParams}`
  );
};

// 축제 정보 조회 API
export const getFestivals = async (
  regions?: string[]
): Promise<FestivalsResponse> => {
  if (API_CONFIG.USE_MOCK_API) {
    // Mock API 사용 - mocks/api.ts의 함수 사용
    const { getFestivals: getMockFestivals } = await import("../mocks/api");
    return getMockFestivals(regions);
  }

  // 실제 API 호출 - 쿼리 파라미터로 전달
  const queryParams = regions ? `?regions=${regions.join(",")}` : "";
  return await getRequest<FestivalsResponse>(
    `${API_CONFIG.ENDPOINTS.FESTIVALS}${queryParams}`
  );
};

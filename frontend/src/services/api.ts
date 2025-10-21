// API 서비스 레이어 - Mock과 실제 API 간 전환을 위한 중간 계층
import {
  getAnnouncements as getMockAnnouncements,
  getFestivals as getMockFestivals,
} from "../mocks/api";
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
    return getMockAnnouncements(regions);
  }

  // 실제 API 호출 (나중에 구현)
  // const response = await fetch('/api/search/notice', {
  //   method: 'GET',
  //   headers: {
  //     'Authorization': `Bearer ${token}`,
  //     'Content-Type': 'application/json',
  //   },
  //   body: JSON.stringify({ regions }),
  // });
  // return response.json();

  throw new Error("실제 API가 아직 구현되지 않았습니다.");
};

// 축제 정보 조회 API
export const getFestivals = async (
  regions?: string[]
): Promise<FestivalsResponse> => {
  if (API_CONFIG.USE_MOCK_API) {
    return getMockFestivals(regions);
  }

  // 실제 API 호출 (나중에 구현)
  // const response = await fetch('/api/search/festival', {
  //   method: 'GET',
  //   headers: {
  //     'Authorization': `Bearer ${token}`,
  //     'Content-Type': 'application/json',
  //   },
  //   body: JSON.stringify({ regions }),
  // });
  // return response.json();

  throw new Error("실제 API가 아직 구현되지 않았습니다.");
};

// 메인 페이지 API 서비스
import { getRequest } from "./requests";
import type { MainResponse } from "../mocks/api";

// API 설정
const API_CONFIG = {
  // Mock API 사용 여부 (개발 중에는 true, 배포 시에는 false)
  USE_MOCK_API: import.meta.env.VITE_USE_MOCK_API === "true",

  // 실제 API 엔드포인트
  ENDPOINTS: {
    MAIN: "/main",
  },

  // API 기본 설정
  DEFAULT_TIMEOUT: 10000,
  RETRY_ATTEMPTS: 3,
} as const;

// 메인 페이지 데이터 조회 API
export const getMainData = async (): Promise<MainResponse> => {
  if (API_CONFIG.USE_MOCK_API) {
    // Mock API 사용 - mocks/api.ts의 함수 사용
    const { getMainData: getMockMainData } = await import("../mocks/api");
    return getMockMainData();
  }

  // 실제 API 호출
  return await getRequest<MainResponse>(API_CONFIG.ENDPOINTS.MAIN);
};

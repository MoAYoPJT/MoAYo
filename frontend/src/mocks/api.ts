// Mock API 함수들
import mainData from "./main.json";

// 메인 페이지 데이터 타입 정의
export type MainItem = {
  id: number;
  title: string;
  content_text: string;
  location: string;
  origin_url: string;
  posted_at: string;
  announcement_type: "NOTICE" | "FESTIVAL";
  view_count: number;
  start_at: string | null;
  end_at: string | null;
  thumbnail_url: string;
  images?: string[]; // 축제용 이미지 배열 (선택적)
};

export type MainResponse = {
  notices: MainItem[];
  festivals: MainItem[];
};

// 메인 페이지 데이터 조회 API Mock 함수
export const getMainData = async (): Promise<MainResponse> => {
  // 실제 API 호출을 시뮬레이션하기 위한 지연
  await new Promise((resolve) => setTimeout(resolve, 500));

  return {
    notices: mainData.notices,
    festivals: mainData.festivals,
  };
};

// 전체 공지사항 조회 API Mock 함수
export const getAllNotices = async (): Promise<MainItem[]> => {
  // 실제 API 호출을 시뮬레이션하기 위한 지연
  await new Promise((resolve) => setTimeout(resolve, 300));

  return mainData.notices;
};

// 전체 축제 조회 API Mock 함수
export const getAllFestivals = async (): Promise<MainItem[]> => {
  await new Promise((resolve) => setTimeout(resolve, 300));
  return mainData.festivals;
};
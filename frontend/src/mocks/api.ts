// Mock API 함수들
import announcementsData from "./announcements.json";
import festivalsData from "./festivals.json";

// 공지사항 조회 API Mock 함수
export const getAnnouncements = async (
  regions?: string[]
): Promise<{
  notice: Array<{
    noticeId: number;
    title: string;
    region: string;
    date: string;
  }>;
}> => {
  // 실제 API 호출을 시뮬레이션하기 위한 지연
  await new Promise((resolve) => setTimeout(resolve, 500));

  let filteredNotices = announcementsData.notice;

  // regions 파라미터가 있으면 해당 지역의 공지사항만 필터링
  if (regions && regions.length > 0) {
    filteredNotices = announcementsData.notice.filter((notice) =>
      regions.some((region) => notice.region.includes(region))
    );
  }

  return {
    notice: filteredNotices,
  };
};

// 축제 정보 조회 API Mock 함수
export const getFestivals = async (
  regions?: string[]
): Promise<{
  festival: Array<{
    title: string;
    region: string;
    startDate: string;
    endDate: string;
  }>;
}> => {
  // 실제 API 호출을 시뮬레이션하기 위한 지연
  await new Promise((resolve) => setTimeout(resolve, 500));

  let filteredFestivals = festivalsData.festival;

  // regions 파라미터가 있으면 해당 지역의 축제만 필터링
  if (regions && regions.length > 0) {
    filteredFestivals = festivalsData.festival.filter((festival) =>
      regions.some((region) => festival.region.includes(region))
    );
  }

  return {
    festival: filteredFestivals,
  };
};

// 타입 정의
export type Announcement = {
  noticeId: number;
  title: string;
  region: string;
  date: string;
};

export type Festival = {
  title: string;
  region: string;
  startDate: string;
  endDate: string;
};

export type AnnouncementsResponse = {
  notice: Announcement[];
};

export type FestivalsResponse = {
  festival: Festival[];
};

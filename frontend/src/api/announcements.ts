// Announcements API
import { getRequest } from "./requests";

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

/**
 * 메인 페이지용 공지사항 조회
 * 최신 공지(NOTICE) 3건과 행사(FESTIVAL) 3건을 조회합니다.
 *
 * @returns Promise<MainAnnouncementsResponse> - 공지와 축제 데이터
 */
export const getMainAnnouncements =
  async (): Promise<MainAnnouncementsResponse> => {
    return getRequest<MainAnnouncementsResponse>("/api/announcements/main");
  };

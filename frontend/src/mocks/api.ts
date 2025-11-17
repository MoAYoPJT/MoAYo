// Mock API 함수들
import mainData from './main.json';

// 첨부파일 타입 정의
export type Attachment = {
  file_name: string;
  file_url: string;
};

// 메인 페이지 데이터 타입 정의
export type MainItem = {
  id: number;
  title: string;
  content_text: string;
  location: string;
  origin_url: string;
  posted_at: string;
  announcement_type: 'NOTICE' | 'FESTIVAL';
  view_count: number;
  start_at: string | null;
  end_at: string | null;
  thumbnail_url: string;
  images?: string[]; // 축제용 이미지 배열 (선택적)
  attachments?: Attachment[]; // 첨부파일 배열 (선택적)
  is_bookmarked?: boolean; // 북마크 상태 (상세조회 API에서 받아온 값)
};

export type MainResponse = {
  notices: MainItem[];
  festivals: MainItem[];
};

// 목록 조회용 타입 (백엔드 API 응답 구조와 동일)
export type NoticeListItem = {
  id: number;
  title: string;
  summary: string;
  location: string;
  posted_at: string;
  announcement_type: string;
  thumbnail_url: string | null;
  view_count: number | null;
  start_at?: string | null;
  end_at?: string | null;
};

// content_text의 앞부분을 summary로 변환하는 유틸리티 함수
const extractSummary = (
  contentText: string,
  maxLength: number = 150
): string => {
  if (!contentText) return '';
  // 한글, 영문, 숫자, 공백만 유지하고 줄바꿈 제거
  const cleaned = contentText.replace(/\n/g, ' ').trim();
  // 최대 길이까지 자르기
  if (cleaned.length <= maxLength) return cleaned;
  // 마지막 공백 전까지만 자르기
  const truncated = cleaned.substring(0, maxLength);
  const lastSpace = truncated.lastIndexOf(' ');
  return lastSpace > 0
    ? truncated.substring(0, lastSpace) + '...'
    : truncated + '...';
};

// MainItem을 NoticeListItem으로 변환
const convertToListItem = (item: MainItem): NoticeListItem => {
  return {
    id: item.id,
    title: item.title,
    summary: extractSummary(item.content_text),
    location: item.location,
    posted_at: item.posted_at,
    announcement_type: item.announcement_type,
    thumbnail_url: item.thumbnail_url || null,
    view_count: item.view_count || null,
  };
};

// 메인 페이지 데이터 조회 API Mock 함수
export const getMainData = async (): Promise<MainResponse> => {
  // 실제 API 호출을 시뮬레이션하기 위한 지연
  await new Promise((resolve) => setTimeout(resolve, 500));

  return {
    notices: mainData.notices as MainItem[],
    festivals: mainData.festivals as MainItem[],
  };
};

// 전체 공지사항 조회 API Mock 함수 (백엔드 API 구조에 맞춤)
export const getAllNotices = async (): Promise<NoticeListItem[]> => {
  // 실제 API 호출을 시뮬레이션하기 위한 지연
  await new Promise((resolve) => setTimeout(resolve, 300));

  return (mainData.notices as MainItem[]).map(convertToListItem);
};

// 전체 축제 조회 API Mock 함수 (백엔드 API 구조에 맞춤)
export const getAllFestivals = async (): Promise<NoticeListItem[]> => {
  await new Promise((resolve) => setTimeout(resolve, 300));
  return (mainData.festivals as MainItem[]).map(convertToListItem);
};

// 공지사항/축제 상세 조회 API Mock 함수
export const getAnnouncementDetailMock = async (
  id: number
): Promise<MainItem | null> => {
  // 실제 API 호출을 시뮬레이션하기 위한 지연
  await new Promise((resolve) => setTimeout(resolve, 300));

  // notices와 festivals 모두에서 검색
  const allItems = [
    ...(mainData.notices as MainItem[]),
    ...(mainData.festivals as MainItem[]),
  ];
  const item = allItems.find((item) => item.id === id);

  return item || null;
};

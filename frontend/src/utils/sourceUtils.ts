/**
 * URL 도메인에 따라 출처명을 자동으로 설정하는 함수
 * @param originUrl 원문 URL
 * @returns 출처명
 */
export const getSourceNameFromUrl = (originUrl: string): string => {
  try {
    const url = new URL(originUrl);
    const hostname = url.hostname.toLowerCase();

    // 도메인별 출처명 매핑
    if (hostname.includes("korean.visitkorea.or.kr")) {
      return "한국관광공사";
    } else if (hostname.includes("seoul.go.kr")) {
      return "서울특별시";
    } else if (hostname.includes("gangnam.go.kr")) {
      return "강남구청";
    } else if (hostname.includes("sd.go.kr")) {
      return "성동구청";
    }

    // 기본값: 도메인명에서 추출
    return hostname.replace("www.", "").split(".")[0] || "기타";
  } catch (error) {
    // URL 파싱 실패시 기본값
    return "기타";
  }
};

/**
 * 지역 정보에서 시/도를 제거하고 구 정보만 추출
 * @param source 원본 지역 정보 (예: "서울특별시 강남구")
 * @returns 포맷된 지역 정보 (예: "강남구")
 */
export const formatRegionSource = (source: string): string => {
  // "서울특별시 강남구" -> "강남구"
  // "부산광역시 해운대구" -> "해운대구"
  const match = source.match(/[시도]\s*(.+)/);
  return match ? match[1] : source;
};


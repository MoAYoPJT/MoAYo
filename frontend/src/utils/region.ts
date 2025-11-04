/**
 * 지역 정보를 API 형식으로 변환하는 유틸리티 함수
 * @param province 시/도 배열
 * @param district 구/군 배열
 * @param separator 구분자 (기본값: 공백 " ")
 * @returns 변환된 지역 문자열. province나 district가 없으면 빈 문자열 반환
 */
export const formatRegionForAPI = (
  province: string[],
  district: string[],
  separator: string = ' '
): string => {
  if (province.length === 0 || district.length === 0) {
    return '';
  }

  return `${province[0]}${separator}${district[0]}`;
};

/**
 * API에서 받은 지역 문자열을 province와 district로 파싱하는 함수
 * @param region 지역 문자열 (예: "서울특별시 강남구" 또는 "서울특별시-강남구")
 * @param separator 구분자 (기본값: 공백 " ")
 * @returns 파싱된 province와 district 배열
 */
export const parseRegionFromAPI = (
  region: string,
  separator: string = ' '
): { province: string[]; district: string[] } => {
  if (!region) {
    return { province: [], district: [] };
  }

  const parts = region.split(separator);
  if (parts.length !== 2) {
    return { province: [], district: [] };
  }

  return {
    province: [parts[0]],
    district: [parts[1]],
  };
};


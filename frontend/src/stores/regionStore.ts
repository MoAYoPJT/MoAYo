import { create } from 'zustand';

/**
 * 지역 선택 상태 타입
 */
export interface RegionState {
  province: string[];
  district: string[];
  // 지역 정보를 API 형식으로 변환한 문자열 (예: "서울특별시 성동구")
  locationString: string | null;
  
  // 액션
  setRegion: (province: string[], district: string[]) => void;
  clearRegion: () => void;
}

/**
 * 지역 선택 전역 상태 관리
 */
export const useRegionStore = create<RegionState>((set) => ({
  // 초기 상태: 기본값으로 성동구 설정
  province: ['서울특별시'],
  district: ['성동구'],
  locationString: '서울특별시 성동구',

  /**
   * 지역 설정
   */
  setRegion: (province, district) => {
    const locationStr =
      province.length > 0 && district.length > 0
        ? `${province[0]} ${district[0]}`
        : null;
    set({ province, district, locationString: locationStr });
  },

  /**
   * 지역 초기화
   */
  clearRegion: () => {
    set({
      province: ['서울특별시'],
      district: ['성동구'],
      locationString: '서울특별시 성동구',
    });
  },
}));


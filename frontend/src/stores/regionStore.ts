import { create } from 'zustand';
import { persist } from 'zustand/middleware';

/**
 * 지역 상태 타입
 */
export interface RegionState {
  /** 선택된 시/도 */
  province: string[];
  /** 선택된 구/군 */
  district: string[];
  /** API에 전달할 지역 문자열 (예: "서울특별시 성동구") */
  region: string | null;

  // 액션
  setRegion: (province: string[], district: string[]) => void;
  clearRegion: () => void;
  getRegionString: () => string | null;
}

/**
 * 지역 전역 상태 관리 Store
 * localStorage에 persist하여 새로고침 후에도 유지됩니다.
 */
export const useRegionStore = create<RegionState>()(
  persist(
    (set, get) => ({
      // 초기 상태
      province: [],
      district: [],
      region: null,

      /**
       * 지역 설정
       * @param province 시/도 배열
       * @param district 구/군 배열
       */
      setRegion: (province, district) => {
        let regionString: string | null = null;

        // province와 district가 모두 있으면 지역 문자열 생성
        if (province.length > 0 && district.length > 0) {
          regionString = `${province[0]} ${district[0]}`;
        }

        set({
          province,
          district,
          region: regionString,
        });
      },

      /**
       * 지역 초기화
       */
      clearRegion: () => {
        set({
          province: [],
          district: [],
          region: null,
        });
      },

      /**
       * API에 전달할 지역 문자열 반환
       * @returns 지역 문자열 또는 null
       */
      getRegionString: () => {
        return get().region;
      },
    }),
    {
      name: 'region-storage', // localStorage key
    }
  )
);


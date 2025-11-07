import type { DropdownOption } from '@/components/common/dropdown/Dropdown';

// JSON 데이터 import
import regionsData from './regions.mvp.json';

// 시/도 목록 (키 배열을 DropdownOption 형식으로 변환)
export const PROVINCES: DropdownOption[] = Object.keys(regionsData).map(
  (province) => ({
    label: province,
    value: province,
  })
);

// 구/군 목록 (시/도별)
export const DISTRICTS: Record<string, DropdownOption[]> = Object.entries(
  regionsData
).reduce((acc, [province, districts]) => {
  acc[province] = (districts as string[]).map((district) => ({
    label: district,
    value: district,
  }));
  return acc;
}, {} as Record<string, DropdownOption[]>);

// 원본 JSON 데이터도 export (필요시 사용)
export const REGIONS_DATA = regionsData;

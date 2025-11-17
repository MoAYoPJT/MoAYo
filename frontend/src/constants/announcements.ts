import type { DropdownOption } from '@/components/common/dropdown/Dropdown';

/**
 * 카테고리 → 백엔드 keyword_id 매핑
 * 공지사항 및 축제 페이지에서 사용
 */
export const CATEGORY_KEYWORD_MAP: Record<string, number> = {
  전체: 0, // 사용 안 함
  '행사/이벤트': 1,
  '교육/강좌': 2,
  '모집/채용': 3,
  '복지/지원금': 4,
  '안전/재난': 5,
  '행정/제도': 6,
  '교통/도로': 7,
  '건강/보건': 8,
  '환경/청소': 9,
  '주거/부동산': 10,
  '시설/공공서비스': 11,
  '출산/육아': 12,
} as const;

/**
 * 카테고리 드롭다운 옵션
 * 공지사항 및 축제 페이지에서 사용
 */
export const CATEGORY_OPTIONS: DropdownOption[] = [
  { label: '전체', value: '전체' },
  { label: '행사/이벤트', value: '행사/이벤트' },
  { label: '교육/강좌', value: '교육/강좌' },
  { label: '모집/채용', value: '모집/채용' },
  { label: '복지/지원금', value: '복지/지원금' },
  { label: '안전/재난', value: '안전/재난' },
  { label: '행정/제도', value: '행정/제도' },
  { label: '교통/도로', value: '교통/도로' },
  { label: '건강/보건', value: '건강/보건' },
  { label: '환경/청소', value: '환경/청소' },
  { label: '주거/부동산', value: '주거/부동산' },
  { label: '시설/공공서비스', value: '시설/공공서비스' },
  { label: '출산/육아', value: '출산/육아' },
] as const;

/**
 * 정렬 옵션
 * 공지사항 및 축제 페이지에서 사용
 */
export const SORT_OPTIONS: DropdownOption[] = [
  { label: '인기순', value: 'popular' },
  { label: '최신순', value: 'latest' },
] as const;


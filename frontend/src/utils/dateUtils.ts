const units: Array<[Intl.RelativeTimeFormatUnit, number]> = [
  ['year', 60 * 60 * 24 * 365],
  ['month', 60 * 60 * 24 * 30],
  ['week', 60 * 60 * 24 * 7],
  ['day', 60 * 60 * 24],
  ['hour', 60 * 60],
  ['minute', 60],
  ['second', 1],
];

const rtf = new Intl.RelativeTimeFormat('ko', { numeric: 'auto' });

const toDate = (value: Date | number | string): Date => {
  if (value instanceof Date) {
    return value;
  }

  const parsed = new Date(value);

  if (Number.isNaN(parsed.getTime())) {
    throw new Error('Invalid date value provided to formatRelativeTime.');
  }

  return parsed;
};

export const formatRelativeTime = (value: Date | number | string): string => {
  const target = toDate(value);
  const now = new Date();
  const diffInSeconds = Math.round((target.getTime() - now.getTime()) / 1000);

  for (const [unit, unitSeconds] of units) {
    const delta = Math.trunc(diffInSeconds / unitSeconds);
    if (Math.abs(delta) >= (unit === 'second' ? 0 : 1)) {
      return rtf.format(delta, unit);
    }
  }

  return rtf.format(0, 'second');
};

/**
 * 날짜를 YYYY.MM.DD 형식으로 포맷팅
 * @param isoDate - ISO 형식의 날짜 문자열
 * @returns 포맷팅된 날짜 문자열 (예: "2025.01.15")
 */
export const formatDate = (isoDate: string): string => {
  const date = new Date(isoDate);
  const year = date.getFullYear();
  const month = String(date.getMonth() + 1).padStart(2, '0');
  const day = String(date.getDate()).padStart(2, '0');
  return `${year}.${month}.${day}`;
};

/**
 * 날짜가 2000-01-01(취소된 축제 기본값)인지 확인
 * @param date - ISO 형식의 날짜 문자열
 * @returns 2000-01-01이면 true
 */
const isDefaultDate = (date: string | null | undefined): boolean => {
  if (!date) return false;
  try {
    const dateStr = new Date(date).toISOString().split('T')[0];
    return dateStr === '2000-01-01';
  } catch {
    return false;
  }
};

/**
 * 축제가 취소되었는지 확인하는 함수
 * 시작일이 2000년 1월 1일인 경우 취소된 축제로 판단
 * @param startAt 시작일 (ISO 날짜 문자열)
 * @returns 취소된 축제인지 여부
 */
export const isCancelledFestival = (
  startAt: string | null | undefined
): boolean => {
  return isDefaultDate(startAt);
};

/**
 * 두 날짜 사이의 일수 계산
 * @param startDate - 시작일 (Date 객체)
 * @param endDate - 종료일 (Date 객체)
 * @returns 일수 (종료일 포함)
 */
const calculateDays = (startDate: Date, endDate: Date): number => {
  const diffTime = endDate.getTime() - startDate.getTime();
  const diffDays = Math.floor(diffTime / (1000 * 60 * 60 * 24));
  // 종료일 포함이므로 +1
  return diffDays + 1;
};

/**
 * 축제 기간을 시작일 ~ 종료일 형식으로 포맷팅
 * @param startAt - 시작일 (ISO 형식 문자열 또는 null/undefined)
 * @param endAt - 종료일 (ISO 형식 문자열 또는 null/undefined)
 * @param fallbackDate - 기간 정보가 없을 때 사용할 대체 날짜 (ISO 형식 문자열)
 * @returns 포맷팅된 기간 문자열 (예: "2025.01.01 ~ 2025.01.05 (5일)" 또는 "2025.01.01 (1일)") 또는 대체 날짜
 */
export const formatFestivalPeriod = (
  startAt: string | null | undefined,
  endAt: string | null | undefined,
  fallbackDate?: string
): string => {
  // 2000-01-01은 취소된 축제 값이므로 null로 처리
  const normalizedStartAt = isDefaultDate(startAt) ? null : startAt;
  const normalizedEndAt = isDefaultDate(endAt) ? null : endAt;
  const normalizedFallbackDate = isDefaultDate(fallbackDate)
    ? undefined
    : fallbackDate;

  if (normalizedStartAt && normalizedEndAt) {
    const startDate = formatDate(normalizedStartAt);
    const endDate = formatDate(normalizedEndAt);
    const startDateObj = new Date(normalizedStartAt);
    const endDateObj = new Date(normalizedEndAt);
    const days = calculateDays(startDateObj, endDateObj);

    // 시작일과 종료일이 같으면 시작일만 반환
    if (startDate === endDate) {
      return `${startDate} (${days}일)`;
    }
    return `${startDate} ~ ${endDate} (${days}일)`;
  }
  // 기간 정보가 없으면 대체 날짜 사용
  if (normalizedFallbackDate) {
    return formatDate(normalizedFallbackDate);
  }
  return '';
};


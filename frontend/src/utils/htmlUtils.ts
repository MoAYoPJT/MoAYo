/**
 * HTML 문자열 처리 유틸리티
 * JSON 이스케이프 시퀀스를 실제 문자로 변환
 */
export const processHtmlString = (str: string | null | undefined): string => {
  if (!str) return '';

  // JSON 문자열에서 따옴표 제거 (있으면)
  let processed = str.trim();
  if (processed.startsWith('"') && processed.endsWith('"')) {
    processed = processed.slice(1, -1);
  }

  // 이스케이프 시퀀스 처리
  processed = processed.replace(/\\n/g, '\n');
  processed = processed.replace(/\\r\\n/g, '\n');
  processed = processed.replace(/\\r/g, '\n');
  processed = processed.replace(/\\"/g, '"');
  processed = processed.replace(/\\'/g, "'");
  processed = processed.replace(/\\\\/g, '\\');

  return processed;
};

/**
 * 문자열이 HTML 태그를 포함하는지 확인
 */
export const isHtmlContent = (str: string | null | undefined): boolean => {
  if (!str) return false;
  const htmlTagRegex = /<[^>]+>/;
  return htmlTagRegex.test(str);
};



/**
 * 👇 Swiper CSS Declaration File
 * -----------------------------------------------
 * Swiper의 CSS 파일을 TypeScript에서 import할 때 발생하는
 * "Cannot find module 'swiper/css/...'" 오류를 방지하기 위한 타입 선언 파일입니다.
 *
 * 실제 스타일 코드가 포함된 파일이 아니라,
 * TypeScript에게 "이런 CSS 모듈이 존재한다"는 사실만 알려줍니다.
 *
 * 예시:
 *   import "swiper/css";
 *   import "swiper/css/navigation";
 *   import "swiper/css/pagination";
 *
 * 참고:
 * - .d.ts 파일은 타입 선언 전용이며, JS로 컴파일되지 않습니다.
 * - Swiper 버전 업데이트 시 CSS 경로가 변경될 경우, 이 파일의 선언도 수정이 필요할 수 있습니다.
 */

declare module "swiper/css";
declare module "swiper/css/navigation";
declare module "swiper/css/pagination";

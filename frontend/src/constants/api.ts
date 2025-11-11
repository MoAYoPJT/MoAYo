/**
 * API 설정 상수
 */

// 환경 변수에서 API 기본 URL 추출
export const API_BASE_URL = import.meta.env.VITE_BASE_URL || 'http://127.0.0.1:8000';

// 프론트엔드 기본 URL (Vite 개발 서버)
// 프로덕션에서는 현재 페이지의 origin을 사용
export const FRONTEND_URL = import.meta.env.DEV 
  ? 'http://127.0.0.1:5173'
  : window.location.origin;

// API 엔드포인트
export const API_ENDPOINTS = {
  // 인증 관련
  AUTH: {
    REGISTER: '/api/auth/register',
    LOGIN: '/api/auth/login',
    REFRESH: '/api/auth/refresh',
    LOGOUT: '/api/auth/logout',
    EMAIL_SEND_CODE: '/api/auth/email/send-code',
    EMAIL_CONFIRM: '/api/auth/email/confirm',
    EMAIL_STATUS: '/api/auth/email/status',
    EMAIL_VERIFY_SSE: '/api/auth/email/verify-sse',
    USERNAME_CHECK: '/api/auth/username/check',
    EMAIL_CHECK: '/api/auth/email/check',
    PASSWORD_CHANGE: '/api/auth/password',
  },
  // 사용자 관련
  USERS: {
    PROFILE: '/api/users/profile',
    UPDATE_PROFILE: '/api/users/profile',
  },
};

// 페이지 경로
export const PAGE_PATHS = {
  EMAIL_VERIFIED: '/email-verified',
  SIGNUP_SUCCESS: '/register/success',
  REGISTER: '/register',
  LOGIN: '/login',
  HOME: '/',
};

export default {
  API_BASE_URL,
  FRONTEND_URL,
  API_ENDPOINTS,
  PAGE_PATHS,
};

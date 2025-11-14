import { postRequest } from './requests';

/**
 * 로그인 요청 데이터 타입
 * 백엔드 API: POST /users/login
 */
export interface LoginData {
  email: string;
  password: string;
}

/**
 * 로그인 응답 데이터 타입 (백엔드 스펙 기준)
 */
export interface LoginResponse {
  access_token: string; // 액세스 토큰 (snake_case)
  refresh_token?: string; // 선택: 일부 구현에서 제공
  id: number; // 사용자 ID
  username: string; // 닉네임
  region: string; // 지역 코드
  userType?: string; // 선택: 사용자 타입
  user?: unknown; // 선택: 백엔드가 보내는 사용자 객체 (필요 시 파싱)
}

/**
 * 로그인 API 호출
 * @param data 로그인 데이터 (이메일, 비밀번호)
 * @returns 로그인 응답 데이터 (백엔드 응답 그대로)
 */
export const login = async (data: LoginData): Promise<LoginResponse> => {
  return await postRequest<LoginResponse, LoginData>('/users/login', data);
};

/**
 * 리프레시 토큰으로 액세스 토큰 재발급
 * 백엔드 API: POST /users/refresh
 */
export interface RefreshRequestBody {
  refresh_token: string;
}

export interface RefreshResponseBody {
  access_token: string;
  refresh_token: string;
  token_type: string; // "bearer"
}

export const refreshAccessToken = async (
  refreshToken: string
): Promise<RefreshResponseBody> => {
  return await postRequest<RefreshResponseBody, RefreshRequestBody>(
    '/auth/refresh',
    { refresh_token: refreshToken }
  );
};

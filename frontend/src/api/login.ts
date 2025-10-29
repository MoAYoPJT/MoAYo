import { postRequest } from "./requests";

/**
 * 로그인 요청 데이터 타입
 * 백엔드 API: POST /users/login
 */
export interface LoginData {
  email: string;
  password: string;
}

/**
 * 로그인 응답 데이터 타입
 */
export interface LoginResponse {
  accessToken: string;
  refreshToken: string;
  username: string;
  region: string;
}

/**
 * 로그인 API 호출
 * @param data 로그인 데이터 (이메일, 비밀번호)
 * @returns 로그인 응답 데이터 (토큰 + 유저 정보)
 */
export const login = async (data: LoginData): Promise<LoginResponse> => {
  return await postRequest<LoginResponse, LoginData>("/users/login", data);
};

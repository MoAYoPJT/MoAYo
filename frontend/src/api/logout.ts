import { getRequest } from "./requests";

/**
 * 로그아웃 응답 데이터 타입
 */
export interface LogoutResponse {
  message: string;
}

/**
 * 로그아웃 API 호출
 * @returns 로그아웃 응답 데이터 (메시지)
 */
export const logout = async (): Promise<LogoutResponse> => {
  return await getRequest<LogoutResponse>("/api/users/logout");
};

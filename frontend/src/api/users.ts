/**
 * 사용자 프로필 API 서비스
 */
import { getRequest } from './requests';

/**
 * 사용자 프로필 응답 타입 (백엔드 /users/me 스펙 기준)
 */
export interface UserProfileResponse {
  email: string;
  username: string;
  profile_url: string | null;
  bio: string | null;
  email_opt_in: boolean;
  location: string | null;
}

/**
 * 현재 로그인된 사용자의 프로필 정보 조회
 * 백엔드 API: GET /users/me
 * @returns 사용자 프로필 정보
 */
export const getUserProfile = async (): Promise<UserProfileResponse> => {
  return await getRequest<UserProfileResponse>('/users/me');
};


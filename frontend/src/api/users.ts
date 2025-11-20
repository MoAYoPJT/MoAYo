/**
 * 사용자 프로필 API 서비스
 */
import { getRequest, patchRequest } from './requests';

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
  role: string;
  experience_level: number;
  reliability_score: number;
}

/**
 * 현재 로그인된 사용자의 프로필 정보 조회
 * 백엔드 API: GET /users/me
 * @returns 사용자 프로필 정보
 */
export const getUserProfile = async (): Promise<UserProfileResponse> => {
  return await getRequest<UserProfileResponse>('/users/me');
};

export interface UpdateProfilePayload {
  username?: string | null;
  bio?: string | null;
  email_opt_in?: boolean | null;
  location?: string | null;
  delete_profile_image?: boolean;
  image?: File | null;
}

/**
 * 현재 사용자의 프로필 정보 수정
 * 백엔드 API: PATCH /users/me
 * @param data 수정할 프로필 정보
 * @returns 업데이트된 프로필 정보
 */
export const updateUserProfile = async (
  data: UpdateProfilePayload
): Promise<UserProfileResponse> => {
  const formData = new FormData();

  if (data.username !== undefined) {
    formData.append('username', data.username ?? '');
  }
  if (data.bio !== undefined) {
    formData.append('bio', data.bio ?? '');
  }
  if (data.email_opt_in !== undefined) {
    formData.append('email_opt_in', String(!!data.email_opt_in));
  }
  if (data.location !== undefined) {
    formData.append('location', data.location ?? '');
  }
  if (data.delete_profile_image) {
    formData.append('delete_profile_image', 'true');
  }
  if (data.image) {
    formData.append('image', data.image);
  }

  return await patchRequest<UserProfileResponse, FormData>(
    '/users/me',
    formData
  );
};

/**
 * 비밀번호 변경 요청 타입
 */
export interface ChangePasswordPayload {
  old_password: string;
  new_password: string;
  confirm_password: string;
}

/**
 * 비밀번호 변경 응답 타입
 */
export interface ChangePasswordResponse {
  message: string;
}

/**
 * 현재 사용자의 비밀번호 변경
 * 백엔드 API: PATCH /auth/password
 * @param data 비밀번호 변경 정보
 * @returns 응답 메시지
 */
export const changePassword = async (
  data: ChangePasswordPayload
): Promise<ChangePasswordResponse> => {
  return await patchRequest<ChangePasswordResponse, ChangePasswordPayload>(
    '/auth/password',
    data
  );
};

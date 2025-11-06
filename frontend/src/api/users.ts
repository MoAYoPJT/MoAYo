/**
 * 사용자 프로필 API 서비스
 */
import {
  getRequest,
  postRequest,
  patchRequest,
  deleteRequest,
} from './requests';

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

/**
 * 프로필 이미지 업로드
 * 백엔드 API: POST /users/me/profile-image
 * @param file 업로드할 이미지 파일
 * @returns 업로드된 프로필 이미지 URL
 */
export const uploadProfileImage = async (
  file: File
): Promise<{ profile_url: string }> => {
  const formData = new FormData();
  formData.append('file', file);
  return await postRequest<{ profile_url: string }, FormData>(
    '/users/me/profile-image',
    formData,
    {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    }
  );
};

/**
 * 프로필 업데이트 요청 타입
 */
export interface UpdateProfileRequest {
  username?: string;
  bio?: string;
  email_opt_in?: boolean;
  location?: string | null;
}

/**
 * 현재 사용자의 프로필 정보 수정
 * 백엔드 API: PATCH /users/me
 * @param data 수정할 프로필 정보
 * @returns 업데이트된 프로필 정보
 */
export const updateUserProfile = async (
  data: UpdateProfileRequest
): Promise<UserProfileResponse> => {
  return await patchRequest<UserProfileResponse, UpdateProfileRequest>(
    '/users/me',
    data
  );
};

/**
 * 프로필 이미지 삭제
 * 백엔드 API: DELETE /users/me/profile-image
 * @returns 삭제 성공 메시지
 */
export const deleteProfileImage = async (): Promise<{ message: string }> => {
  return await deleteRequest<{ message: string }>('/users/me/profile-image');
};

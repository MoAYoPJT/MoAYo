import { postRequest, getRequest } from "./requests";

/**
 * 회원가입 요청 데이터 타입
 */
export interface RegisterData {
  username: string;
  email: string;
  password: string;
  confirmPassword: string;
  email_opt_in: boolean;
  bio: string;
  region: string;
}

/**
 * 회원가입 응답 데이터 타입
 */
export interface RegisterResponse {
  id: string;
  email: string;
  username: string;
  bio?: string;
  region: string;
  emailAlarm: boolean;
  createdAt: string;
}

/**
 * 닉네임 중복 확인 응답 타입
 */
export interface UsernameCheckResponse {
  available: boolean;
}

/**
 * 회원가입 API 호출
 * @param data 회원가입 데이터
 * @returns 회원가입 응답 데이터
 */
export const registerUser = async (
  data: RegisterData
): Promise<RegisterResponse> => {
  // ✅ JSON 형식으로 직접 전송
  return await postRequest<RegisterResponse, RegisterData>("/auth/register", {
    username: data.username,
    email: data.email,
    password: data.password,
    confirmPassword: data.confirmPassword,
    email_opt_in: data.email_opt_in,
    bio: data.bio,
    region: data.region,
  });
};

/**
 * 닉네임 중복 확인 API 호출
 * @param username 확인할 닉네임
 * @returns 사용 가능 여부 (true = 사용 가능, false = 사용 불가)
 */
export const checkUsername = async (
  username: string
): Promise<UsernameCheckResponse> => {
  return await getRequest<UsernameCheckResponse>(
    `/username/check?username=${encodeURIComponent(username)}`
  );
};

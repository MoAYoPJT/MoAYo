import { postRequest, getRequest } from './requests';

/**
 * 회원가입 요청 데이터 타입 (JSON 형식 - 레거시)
 */
export interface RegisterData {
  username: string;
  email: string;
  password: string;
  confirmPassword: string;
  email_opt_in: boolean;
  bio: string;
  location: string;
}

/**
 * 회원가입 응답 데이터 타입
 */
export interface RegisterResponse {
  id: string;
  email: string;
  username: string;
  bio?: string;
  location: string;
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
 * 이메일 중복 확인 응답 타입
 */
export interface EmailCheckResponse {
  available: boolean;
}

/**
 * 이메일 인증 코드 전송 응답 타입
 */
export interface SendEmailCodeResponse {
  message: string;
}

/**
 * 이메일 인증 코드 전송 요청 타입
 */
export interface SendEmailCodeRequest {
  email: string;
}

/**
 * 회원가입 API 호출
 * @param data 회원가입 데이터 (FormData 또는 RegisterData)
 * @returns 회원가입 응답 데이터
 */
export const registerUser = async (
  data: FormData | RegisterData
): Promise<RegisterResponse> => {
  // FormData인 경우 multipart/form-data로 전송
  // Content-Type은 명시하지 않음 (axios가 자동으로 boundary 포함하여 설정)
  if (data instanceof FormData) {
    return await postRequest<RegisterResponse, FormData>(
      '/auth/register',
      data
    );
  }

  // JSON 형식인 경우 (레거시 지원)
  return await postRequest<RegisterResponse, RegisterData>('/auth/register', {
    username: data.username,
    email: data.email,
    password: data.password,
    confirmPassword: data.confirmPassword,
    email_opt_in: data.email_opt_in,
    bio: data.bio,
    location: data.location,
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
  const response = await getRequest<UsernameCheckResponse>(
    '/auth/username/check',
    {
      params: {
        username,
      },
    }
  );
  return response;
};

/**
 * 이메일 중복 확인 API 호출
 * @param email 확인할 이메일
 * @returns 사용 가능 여부 (true = 사용 가능, false = 사용 불가)
 */
export const checkEmail = async (
  email: string
): Promise<EmailCheckResponse> => {
  const response = await getRequest<EmailCheckResponse>(
    '/auth/email/check',
    {
      params: {
        email,
      },
    }
  );
  return response;
};

/**
 * 이메일 인증 코드 전송 API 호출
 * @param email 인증 링크를 받을 이메일 주소
 * @returns 전송 응답 메시지
 */
export const sendEmailVerificationCode = async (
  email: string
): Promise<SendEmailCodeResponse> => {
  const response = await postRequest<SendEmailCodeResponse, SendEmailCodeRequest>(
    '/auth/email/send-code',
    { email }
  );
  return response;
};

/**
 * 비밀번호 재설정 링크 전송 API 호출
 * @param email 비밀번호 재설정 링크를 받을 이메일 주소
 * @returns 전송 응답 메시지
 */
export const sendPasswordResetEmail = async (
  email: string
): Promise<SendEmailCodeResponse> => {
  const response = await postRequest<SendEmailCodeResponse, SendEmailCodeRequest>(
    '/auth/password/forgot',
    { email }
  );
  return response;
};

/**
 * src/api/requests.ts
 * 독립적인 API 요청 함수들
 * @param url 요청할 API 경로 (예: /todos/1)
 * @param config Axios 설정 객체 (선택)
 * @returns 응답 데이터
 */

import axios, { AxiosHeaders } from 'axios';
import type {
  AxiosError,
  AxiosRequestConfig,
  AxiosRequestHeaders,
} from 'axios';
import { useAuthStore } from '@/stores/authStore';
import { refreshAccessToken } from './login';

// 독립적인 API 클라이언트
const api = axios.create({
  baseURL: (import.meta.env.VITE_BASE_URL || 'http://localhost:8000') + '/api',
  timeout: 10000,
  // withCredentials: true, // CORS 이슈로 임시 비활성화 (인증 필요 시 백엔드 CORS 설정 수정 필요)
});

// 요청 인터셉터: 모든 요청에 액세스 토큰 자동 추가 및 개발 모드 로깅
api.interceptors.request.use(
  (config) => {
    // 스토어에서 먼저 확인하고, 없으면 localStorage에서 직접 읽기
    let accessToken = useAuthStore.getState().accessToken;
    if (!accessToken) {
      accessToken = localStorage.getItem('accessToken');
      // localStorage에 있으면 스토어도 동기화
      if (accessToken) {
        const refreshToken = localStorage.getItem('refreshToken');
        const userStr = localStorage.getItem('user');
        if (refreshToken && userStr) {
          try {
            const user = JSON.parse(userStr);
            useAuthStore.getState().setAuth(accessToken, refreshToken, user);
          } catch (error) {
            console.error('토큰 복원 실패:', error);
          }
        }
      }
    }

    if (accessToken) {
      config.headers.Authorization = `Bearer ${accessToken}`;
    }

    // 개발 모드에서만 요청 body 로깅
    if (import.meta.env.DEV) {
      console.group(
        `🚀 API Request: ${config.method?.toUpperCase()} ${config.url}`
      );
      console.log('URL:', config.url);
      console.log('Method:', config.method?.toUpperCase());
      console.log('Headers:', config.headers);

      // Body 처리
      if (config.data) {
        if (config.data instanceof FormData) {
          // FormData인 경우 객체로 변환하여 출력
          const formDataObj: Record<
            string,
            | string
            | { type: string; name: string; size: string; mimeType: string }
          > = {};
          for (const [key, value] of config.data.entries()) {
            if (value instanceof File) {
              formDataObj[key] = {
                type: 'File',
                name: value.name,
                size: `${(value.size / 1024).toFixed(2)} KB`,
                mimeType: value.type,
              };
            } else {
              formDataObj[key] = value;
            }
          }
          console.log('Body (FormData):', formDataObj);
        } else {
          // 일반 객체인 경우
          console.log('Body:', config.data);
        }
      } else {
        console.log('Body: (없음)');
      }
      console.groupEnd();
    }

    return config;
  },
  (error) => {
    return Promise.reject(error);
  }
);

// 응답 인터셉터: 개발 모드에서 응답 로깅
api.interceptors.response.use(
  (response) => {
    // 개발 모드에서만 응답 로깅
    if (import.meta.env.DEV) {
      console.group(
        `✅ API Response: ${response.config.method?.toUpperCase()} ${
          response.config.url
        }`
      );
      console.log('Status:', response.status, response.statusText);
      console.log('Headers:', response.headers);
      console.log('Data:', response.data);
      console.groupEnd();
    }
    return response;
  },
  async (error: AxiosError) => {
    const originalRequest = error.config;

    // 개발 모드에서만 에러 로깅
    if (import.meta.env.DEV) {
      console.group(
        `❌ API Error: ${originalRequest?.method?.toUpperCase()} ${
          originalRequest?.url
        }`
      );
      if (error.response) {
        console.log(
          'Status:',
          error.response.status,
          error.response.statusText
        );
        console.log('Headers:', error.response.headers);
        console.log('Data:', error.response.data);
      } else if (error.request) {
        console.log('Request:', error.request);
        console.log('No response received');
      } else {
        console.log('Error:', error.message);
      }
      console.groupEnd();
    }

    if (error.response?.status === 401 && originalRequest) {
      const requestUrl = originalRequest.url || '';
      const isRefreshRequest = requestUrl.includes('/auth/refresh');

      if (isRefreshRequest) {
        // 리프레시 요청 자체가 401이면 더 이상 재시도하지 않고 즉시 로그아웃 처리
        useAuthStore.getState().logout();
        return Promise.reject(error);
      }

      type RetryableRequest = AxiosRequestConfig & { _retry?: boolean };
      const retryableRequest = originalRequest as RetryableRequest;

      if (retryableRequest._retry) {
        return Promise.reject(error);
      }

      retryableRequest._retry = true;

      try {
        const authState = useAuthStore.getState();
        const refreshToken =
          authState.refreshToken ?? localStorage.getItem('refreshToken');

        if (!refreshToken) {
          return Promise.reject(error);
        }

        const currentUser =
          authState.user ??
          (() => {
            const storedUser = localStorage.getItem('user');
            if (!storedUser) return null;
            try {
              return JSON.parse(storedUser);
            } catch (parseError) {
              console.error('사용자 정보 파싱 실패:', parseError);
              return null;
            }
          })();

        if (!currentUser) {
          return Promise.reject(error);
        }

        const response = await refreshAccessToken(refreshToken);

        useAuthStore
          .getState()
          .setAuth(
            response.access_token,
            response.refresh_token ?? refreshToken,
            currentUser
          );

        if (retryableRequest.headers instanceof AxiosHeaders) {
          retryableRequest.headers.set(
            'Authorization',
            `Bearer ${response.access_token}`
          );
        } else {
          const headers: Record<string, unknown> =
            retryableRequest.headers &&
            typeof retryableRequest.headers === 'object'
              ? {
                  ...(retryableRequest.headers as Record<string, unknown>),
                }
              : {};

          headers.Authorization = `Bearer ${response.access_token}`;
          retryableRequest.headers = headers as AxiosRequestHeaders;
        }

        return api(retryableRequest);
      } catch (refreshError) {
        useAuthStore.getState().logout();
        return Promise.reject(refreshError);
      }
    }

    return Promise.reject(error);
  }
);

export const getRequest = async <T = unknown>(
  url: string,
  config?: AxiosRequestConfig
): Promise<T> => {
  const response = await api.get<T>(url, config);
  return response.data;
};

export const postRequest = async <T = unknown, D = unknown>(
  url: string,
  data?: D,
  config?: AxiosRequestConfig
): Promise<T> => {
  const response = await api.post<T>(url, data, config);
  return response.data;
};

export const patchRequest = async <T = unknown, D = unknown>(
  url: string,
  data?: D,
  config?: AxiosRequestConfig
): Promise<T> => {
  const response = await api.patch<T>(url, data, config);
  return response.data;
};

export const putRequest = async <T = unknown, D = unknown>(
  url: string,
  data?: D,
  config?: AxiosRequestConfig
): Promise<T> => {
  const response = await api.put<T>(url, data, config);
  return response.data;
};

export const deleteRequest = async <T = unknown>(
  url: string,
  config?: AxiosRequestConfig
): Promise<T> => {
  const response = await api.delete<T>(url, config);
  return response.data;
};

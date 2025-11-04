/**
 * src/api/requests.ts
 * 독립적인 API 요청 함수들
 * @param url 요청할 API 경로 (예: /todos/1)
 * @param config Axios 설정 객체 (선택)
 * @returns 응답 데이터
 */

import axios from 'axios';
import type { AxiosRequestConfig } from 'axios';
import { useAuthStore } from '@/stores/authStore';

// 독립적인 API 클라이언트
const api = axios.create({
  baseURL: (import.meta.env.VITE_BASE_URL || 'http://localhost:8000') + '/api',
  timeout: 10000,
  // withCredentials: true, // CORS 이슈로 임시 비활성화 (인증 필요 시 백엔드 CORS 설정 수정 필요)
});

// 요청 인터셉터: 모든 요청에 액세스 토큰 자동 추가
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
    return config;
  },
  (error) => {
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

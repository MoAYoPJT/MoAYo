import { create } from 'zustand';

/**
 * 사용자 정보 타입 (백엔드 /api/users/me 스펙 기준)
 *
 * - id: 사용자 ID
 * - email: 이메일 주소
 * - username: 사용자 이름
 * - profile_url: 프로필 이미지 URL (없으면 null)
 * - bio: 상태 메시지 (없으면 null)
 * - email_opt_in: 이메일 수신 동의 여부
 * - location: 지역 정보 (없으면 null)
 * - role: 사용자 역할 ('user' | 'admin')
 */
export interface User {
  id: number; // 사용자 ID
  email: string;
  username: string;
  profile_url: string | null;
  bio: string | null;
  email_opt_in: boolean;
  location: string | null;
  role?: string; // 'user' | 'admin'
}

/**
 * 인증 상태 타입
 */
export interface AuthState {
  // 토큰
  accessToken: string | null;
  refreshToken: string | null;

  // 유저 정보
  user: User | null;

  // 액션
  setAuth: (accessToken: string, refreshToken: string, user: User) => void;
  updateUser: (userData: Partial<User>) => void;
  logout: () => void;
  initAuth: () => void;
  isLoggedIn: () => boolean;
  getUser: () => User | null;
  getUserId: () => number | null;
  isAdmin: () => boolean;
}

export const useAuthStore = create<AuthState>((set, get) => ({
  // 초기 상태
  accessToken: null,
  refreshToken: null,
  user: null,

  /**
   * 로그인 - 토큰과 유저 정보 저장
   */
  setAuth: (accessToken, refreshToken, user) => {
    // localStorage에 저장
    localStorage.setItem('accessToken', accessToken);
    localStorage.setItem('refreshToken', refreshToken);
    localStorage.setItem('user', JSON.stringify(user));

    // 스토어 업데이트
    set({
      accessToken,
      refreshToken,
      user,
    });
  },

  /**
   * 유저 정보 부분 업데이트 (예: /api/users/me로 받은 값 병합)
   */
  updateUser: (userData: Partial<User>) => {
    const currentUser = get().user;

    if (!currentUser) {
      console.warn('로그인된 사용자가 없습니다');
      return;
    }

    const updatedUser: User = {
      ...currentUser,
      ...userData,
    } as User;

    localStorage.setItem('user', JSON.stringify(updatedUser));
    set({ user: updatedUser });
  },

  /**
   * 로그아웃
   */
  logout: () => {
    localStorage.removeItem('accessToken');
    localStorage.removeItem('refreshToken');
    localStorage.removeItem('user');

    set({
      accessToken: null,
      refreshToken: null,
      user: null,
    });
  },

  /**
   * 앱 시작 시 localStorage에서 복원
   */
  initAuth: () => {
    const accessToken = localStorage.getItem('accessToken');
    const refreshToken = localStorage.getItem('refreshToken');
    const userStr = localStorage.getItem('user');

    if (accessToken && refreshToken && userStr) {
      try {
        const user: User = JSON.parse(userStr);
        set({ accessToken, refreshToken, user });
      } catch (error) {
        console.error('사용자 정보 복원 실패:', error);
        get().logout();
      }
    }
  },

  /**
   * 로그인 여부 확인
   */
  isLoggedIn: () => {
    return !!localStorage.getItem('accessToken') && !!get().user;
  },

  /**
   * 현재 유저 정보 반환
   */
  getUser: () => {
    return get().user;
  },

  /**
   * 현재 유저 ID 반환
   */
  getUserId: () => {
    const user = get().user;
    return user?.id ?? null;
  },

  /**
   * 관리자 여부 확인
   */
  isAdmin: () => {
    const user = get().user;
    return user?.role === 'admin';
  },
}));

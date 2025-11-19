import { useEffect, useState } from 'react';
import { Navigate, useLocation } from 'react-router-dom';
import { useAuthStore } from '../stores/authStore';

interface ProtectedRouteProps {
  children: React.ReactNode;
}

/**
 * 로그인 전용 라우트 가드
 * - 로그인하지 않은 경우 login 페이지로 리다이렉트
 */
const ProtectedRoute = ({ children }: ProtectedRouteProps) => {
  const location = useLocation();
  const user = useAuthStore((state) => state.user);
  const [isInitialized, setIsInitialized] = useState(false);

  // localStorage에서 직접 체크하여 초기 로딩 상태 확인
  useEffect(() => {
    const accessToken = localStorage.getItem('accessToken');
    const userStr = localStorage.getItem('user');
    
    if (accessToken && userStr) {
      try {
        JSON.parse(userStr);
        // localStorage에는 있는데 스토어에 없으면 잠깐 기다림
        if (!user) {
          // Zustand 스토어가 초기화될 때까지 짧은 딜레이
          setTimeout(() => setIsInitialized(true), 50);
          return;
        }
      } catch (error) {
        console.error('사용자 정보 파싱 실패:', error);
      }
    }
    setIsInitialized(true);
  }, [user]);

  // 초기화 중이면 아무것도 렌더링하지 않음 (깜빡임 방지)
  if (!isInitialized) {
    return null;
  }

  // 로그인하지 않은 경우
  if (!user) {
    return <Navigate to="/login" state={{ from: location }} replace />;
  }

  // 로그인한 경우
  return <>{children}</>;
};

export default ProtectedRoute;


import { useEffect, useState } from 'react';
import { Navigate } from 'react-router-dom';
import { useAuthStore } from '../stores/authStore';

interface ProtectedAdminRouteProps {
  children: React.ReactNode;
}

/**
 * 관리자 전용 라우트 가드
 * - 로그인하지 않은 경우 또는 관리자 권한이 없으면 alert 표시 후 메인으로 리다이렉트
 */
const ProtectedAdminRoute = ({ children }: ProtectedAdminRouteProps) => {
  const user = useAuthStore((state) => state.user);
  const [hasShownAlert, setHasShownAlert] = useState(false);
  const [isInitialized, setIsInitialized] = useState(false);

  // localStorage에서 직접 체크하여 초기 로딩 상태 확인
  useEffect(() => {
    const accessToken = localStorage.getItem('accessToken');
    const userStr = localStorage.getItem('user');
    
    if (accessToken && userStr) {
      try {
        const userData = JSON.parse(userStr);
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

  useEffect(() => {
    if (isInitialized && (!user || user.role !== 'admin') && !hasShownAlert) {
      alert('관리자만 접근가능합니다.');
      setHasShownAlert(true);
    }
  }, [isInitialized, user, hasShownAlert]);

  // 초기화 중이면 아무것도 렌더링하지 않음 (깜빡임 방지)
  if (!isInitialized) {
    return null;
  }

  // 로그인하지 않았거나 관리자가 아닌 경우
  if (!user || user.role !== 'admin') {
    return <Navigate to="/" replace />;
  }

  // 관리자인 경우
  return <>{children}</>;
};

export default ProtectedAdminRoute;

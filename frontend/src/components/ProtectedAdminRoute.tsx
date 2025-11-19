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
  const isLoggedIn = useAuthStore((state) => state.isLoggedIn());
  const isAdmin = useAuthStore((state) => state.isAdmin());
  const [hasShownAlert, setHasShownAlert] = useState(false);

  useEffect(() => {
    if ((!isLoggedIn || !isAdmin) && !hasShownAlert) {
      alert('관리자만 접근가능합니다.');
      setHasShownAlert(true);
    }
  }, [isLoggedIn, isAdmin, hasShownAlert]);

  // 로그인하지 않았거나 관리자가 아닌 경우
  if (!isLoggedIn || !isAdmin) {
    return <Navigate to="/" replace />;
  }

  // 관리자인 경우
  return <>{children}</>;
};

export default ProtectedAdminRoute;

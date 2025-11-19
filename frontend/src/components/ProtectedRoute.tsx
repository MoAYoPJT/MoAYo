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
  const isLoggedIn = useAuthStore((state) => state.isLoggedIn());

  // 로그인하지 않은 경우
  if (!isLoggedIn) {
    return <Navigate to="/login" state={{ from: location }} replace />;
  }

  // 로그인한 경우
  return <>{children}</>;
};

export default ProtectedRoute;


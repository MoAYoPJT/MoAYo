import { Routes, Route } from 'react-router-dom';
import { lazy, Suspense } from 'react';
import { Center, Spinner } from '@chakra-ui/react';

// Lazy load components for code splitting
// Auth Pages
const LoginPage = lazy(() => import('../pages/Auth/Login'));
const RegisterPage = lazy(() => import('../pages/Auth/Register'));
const SignupSuccessPage = lazy(() => import('../pages/Auth/Register/SignupSuccess'));
const ResetPasswordPage = lazy(() => import('../pages/Auth/Login/ResetPasswordPage'));
const ResetPasswordSuccess = lazy(() => import('../pages/Auth/Login/ResetPasswordSuccess'));

// Main Pages
const MainPage = lazy(() => import('../pages/Main'));

// MyPage Pages
const MyPageHome = lazy(() => import('../pages/MyPage'));
const BookmarkPage = lazy(() => import('../pages/MyPage/Bookmark'));
const KeywordPage = lazy(() => import('../pages/MyPage/Keyword'));
const PasswordPage = lazy(() => import('../pages/MyPage/Password'));
const MyPostsPage = lazy(() => import('../pages/MyPage/Posts'));

// Notice Pages
const NoticeListPage = lazy(() => import('../pages/Notice'));
const NoticeDetailPage = lazy(() => import('../pages/Notice/Detail'));
const NotificationsPage = lazy(() => import('../pages/Notifications'));

// Festival Pages
const FestivalListPage = lazy(() => import('../pages/Festival'));
const FestivalDetailPage = lazy(() => import('../pages/Festival/Detail'));

// Community Pages
const CommunityListPage = lazy(() => import('../pages/Community'));
const CommunityPostDetailPage = lazy(() => import('../pages/Community/Posts/Detail'));
const CommunityTopicsPage = lazy(() => import('../pages/Community/Topics'));
const CommunityPostNewPage = lazy(() => import('../pages/Community/Posts/New'));
const CommunityPostEditPage = lazy(() => import('../pages/Community/Posts/Edit'));
const CommunityTopicFeedPage = lazy(() => import('../pages/Community/TopicFeed'));
const TopicPostsList = lazy(() => import('../pages/Community/TopicFeed/TopicPostsList'));
const TopicPostDetailRoute = lazy(() => import('../pages/Community/TopicFeed/TopicPostDetailRoute'));
const TopicPostNewRoute = lazy(() => import('../pages/Community/TopicFeed/TopicPostNewRoute'));

// Admin Pages
const AdminLayout = lazy(() => import('../pages/Admin/AdminLayout'));
const AdminPage = lazy(() => import('../pages/Admin'));
const CrawlingPage = lazy(() => import('../pages/Admin/Crawling'));
const CrawlingSchedulePage = lazy(() => import('../pages/Admin/CrawlingSchedule'));
const CrawlLogsPage = lazy(() => import('../pages/Admin/CrawlLogs'));

// Typography Page (임시)
const TypographyPage = lazy(() => import('../pages/Typography'));

// NotFound Page
const NotFoundPage = lazy(() => import('../pages/NotFound'));

// Protected Routes
import ProtectedRoute from '../components/ProtectedRoute';
import ProtectedAdminRoute from '../components/ProtectedAdminRoute';

// Loading component for suspense fallback
const LoadingSpinner = () => (
  <Center h="200px">
    <Spinner size="xl" color="blue.500" />
  </Center>
);

// Create lazy-loaded components
const LazyLoginPage = () => (
  <Suspense fallback={<LoadingSpinner />}>
    <LoginPage />
  </Suspense>
);

const LazyRegisterPage = () => (
  <Suspense fallback={<LoadingSpinner />}>
    <RegisterPage />
  </Suspense>
);

const LazySignupSuccessPage = () => (
  <Suspense fallback={<LoadingSpinner />}>
    <SignupSuccessPage />
  </Suspense>
);

const LazyResetPasswordPage = () => (
  <Suspense fallback={<LoadingSpinner />}>
    <ResetPasswordPage />
  </Suspense>
);

const LazyResetPasswordSuccess = () => (
  <Suspense fallback={<LoadingSpinner />}>
    <ResetPasswordSuccess />
  </Suspense>
);

const LazyMainPage = () => (
  <Suspense fallback={<LoadingSpinner />}>
    <MainPage />
  </Suspense>
);

const LazyMyPageHome = () => (
  <Suspense fallback={<LoadingSpinner />}>
    <MyPageHome />
  </Suspense>
);

const LazyBookmarkPage = () => (
  <Suspense fallback={<LoadingSpinner />}>
    <BookmarkPage />
  </Suspense>
);

const LazyKeywordPage = () => (
  <Suspense fallback={<LoadingSpinner />}>
    <KeywordPage />
  </Suspense>
);

const LazyPasswordPage = () => (
  <Suspense fallback={<LoadingSpinner />}>
    <PasswordPage />
  </Suspense>
);

const LazyMyPostsPage = () => (
  <Suspense fallback={<LoadingSpinner />}>
    <MyPostsPage />
  </Suspense>
);

const LazyNoticeListPage = () => (
  <Suspense fallback={<LoadingSpinner />}>
    <NoticeListPage />
  </Suspense>
);

const LazyNoticeDetailPage = () => (
  <Suspense fallback={<LoadingSpinner />}>
    <NoticeDetailPage />
  </Suspense>
);

const LazyNotificationsPage = () => (
  <Suspense fallback={<LoadingSpinner />}>
    <NotificationsPage />
  </Suspense>
);

const LazyFestivalListPage = () => (
  <Suspense fallback={<LoadingSpinner />}>
    <FestivalListPage />
  </Suspense>
);

const LazyFestivalDetailPage = () => (
  <Suspense fallback={<LoadingSpinner />}>
    <FestivalDetailPage />
  </Suspense>
);

const LazyCommunityListPage = () => (
  <Suspense fallback={<LoadingSpinner />}>
    <CommunityListPage />
  </Suspense>
);

const LazyCommunityPostDetailPage = () => (
  <Suspense fallback={<LoadingSpinner />}>
    <CommunityPostDetailPage />
  </Suspense>
);

const LazyCommunityTopicsPage = () => (
  <Suspense fallback={<LoadingSpinner />}>
    <CommunityTopicsPage />
  </Suspense>
);

const LazyCommunityPostNewPage = () => (
  <Suspense fallback={<LoadingSpinner />}>
    <CommunityPostNewPage />
  </Suspense>
);

const LazyCommunityPostEditPage = () => (
  <Suspense fallback={<LoadingSpinner />}>
    <CommunityPostEditPage />
  </Suspense>
);

const LazyCommunityTopicFeedPage = () => (
  <Suspense fallback={<LoadingSpinner />}>
    <CommunityTopicFeedPage />
  </Suspense>
);

const LazyTopicPostsList = () => (
  <Suspense fallback={<LoadingSpinner />}>
    <TopicPostsList />
  </Suspense>
);

const LazyTopicPostDetailRoute = () => (
  <Suspense fallback={<LoadingSpinner />}>
    <TopicPostDetailRoute />
  </Suspense>
);

const LazyTopicPostNewRoute = () => (
  <Suspense fallback={<LoadingSpinner />}>
    <TopicPostNewRoute />
  </Suspense>
);

const LazyAdminLayout = () => (
  <Suspense fallback={<LoadingSpinner />}>
    <AdminLayout />
  </Suspense>
);

const LazyAdminPage = () => (
  <Suspense fallback={<LoadingSpinner />}>
    <AdminPage />
  </Suspense>
);

const LazyCrawlingPage = () => (
  <Suspense fallback={<LoadingSpinner />}>
    <CrawlingPage />
  </Suspense>
);

const LazyCrawlingSchedulePage = () => (
  <Suspense fallback={<LoadingSpinner />}>
    <CrawlingSchedulePage />
  </Suspense>
);

const LazyCrawlLogsPage = () => (
  <Suspense fallback={<LoadingSpinner />}>
    <CrawlLogsPage />
  </Suspense>
);

const LazyTypographyPage = () => (
  <Suspense fallback={<LoadingSpinner />}>
    <TypographyPage />
  </Suspense>
);

const LazyNotFoundPage = () => (
  <Suspense fallback={<LoadingSpinner />}>
    <NotFoundPage />
  </Suspense>
);

const AppRouter = () => {
  return (
    <Routes>
      {/* Auth Routes */}
      <Route path="/login" element={<LazyLoginPage />} />
      <Route path="/reset-password" element={<LazyResetPasswordPage />} />
      <Route path="/reset-password/success" element={<LazyResetPasswordSuccess />} />
      <Route path="/register" element={<LazyRegisterPage />} />
      <Route path="/register/success" element={<LazySignupSuccessPage />} />

      {/* Main Route */}
      <Route path="/" element={<LazyMainPage />} />

      {/* MyPage Routes (로그인 필요) */}
      <Route
        path="/mypage"
        element={
          <ProtectedRoute>
            <LazyMyPageHome />
          </ProtectedRoute>
        }
      />
      <Route
        path="/mypage/bookmark"
        element={
          <ProtectedRoute>
            <LazyBookmarkPage />
          </ProtectedRoute>
        }
      />
      <Route
        path="/mypage/keyword"
        element={
          <ProtectedRoute>
            <LazyKeywordPage />
          </ProtectedRoute>
        }
      />
      <Route
        path="/mypage/password"
        element={
          <ProtectedRoute>
            <LazyPasswordPage />
          </ProtectedRoute>
        }
      />
      <Route
        path="/mypage/posts"
        element={
          <ProtectedRoute>
            <LazyMyPostsPage />
          </ProtectedRoute>
        }
      />

      {/* Notice Routes */}
      <Route path="/notice" element={<LazyNoticeListPage />} />
      <Route path="/notice/:id" element={<LazyNoticeDetailPage />} />

      {/* Notifications (로그인 필요) */}
      <Route
        path="/notifications"
        element={
          <ProtectedRoute>
            <LazyNotificationsPage />
          </ProtectedRoute>
        }
      />

      {/* Festival Routes */}
      <Route path="/festival" element={<LazyFestivalListPage />} />
      <Route path="/festival/:id" element={<LazyFestivalDetailPage />} />

      {/* Community Routes */}
      <Route path="/community" element={<LazyCommunityListPage />} />
      <Route
        path="/community/posts/new"
        element={
          <ProtectedRoute>
            <LazyCommunityPostNewPage />
          </ProtectedRoute>
        }
      />
      <Route
        path="/community/posts/:postId"
        element={<LazyCommunityPostDetailPage />}
      />
      <Route
        path="/community/posts/:postId/edit"
        element={
          <ProtectedRoute>
            <LazyCommunityPostEditPage />
          </ProtectedRoute>
        }
      />
      <Route
        path="/community/topics"
        element={
          <ProtectedRoute>
            <LazyCommunityTopicsPage />
          </ProtectedRoute>
        }
      />
      <Route
        path="/community/topics/:topicId"
        element={<LazyCommunityTopicFeedPage />}
      >
        <Route index element={<LazyTopicPostsList />} />
        <Route path="my-posts" element={<LazyTopicPostsList />} />
        <Route
          path="posts/new"
          element={
            <ProtectedRoute>
              <LazyTopicPostNewRoute />
            </ProtectedRoute>
          }
        />
        <Route path="posts/:postId" element={<LazyTopicPostDetailRoute />} />
      </Route>

      {/* Admin Routes - 중첩 라우팅 (관리자 전용) */}
      <Route
        path="/admin"
        element={
          <ProtectedAdminRoute>
            <LazyAdminLayout />
          </ProtectedAdminRoute>
        }
      >
        <Route index element={<LazyAdminPage />} />
        <Route path="crawling" element={<LazyCrawlingPage />} />
        <Route path="crawling-schedule" element={<LazyCrawlingSchedulePage />} />
        <Route path="crawl-logs" element={<LazyCrawlLogsPage />} />
        {/* 향후 추가될 어드민 페이지들 */}
        {/* <Route path="posts" element={<LazyPostManagementPage />} /> */}
        {/* <Route path="stats" element={<LazyStatisticsPage />} /> */}
      </Route>

      {/* Typography Route (임시) */}
      <Route path="/typography" element={<LazyTypographyPage />} />

      {/* 404 Route */}
      <Route path="*" element={<LazyNotFoundPage />} />
    </Routes>
  );
};

export default AppRouter;

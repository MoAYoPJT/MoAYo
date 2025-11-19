import { Routes, Route } from 'react-router-dom';

// Auth Pages
import LoginPage from '../pages/Auth/Login';
import RegisterPage from '../pages/Auth/Register';
import SignupSuccessPage from '../pages/Auth/Register/SignupSuccess';
import ResetPasswordPage from '../pages/Auth/Login/ResetPasswordPage';
import ResetPasswordSuccess from '../pages/Auth/Login/ResetPasswordSuccess';

// Main Pages
import MainPage from '../pages/Main';

// MyPage Pages
import MyPageHome from '../pages/MyPage';
import BookmarkPage from '../pages/MyPage/Bookmark';
import KeywordPage from '../pages/MyPage/Keyword';
import PasswordPage from '../pages/MyPage/Password';
import MyPostsPage from '../pages/MyPage/Posts';

// Notice Pages
import NoticeListPage from '../pages/Notice';
import NoticeDetailPage from '../pages/Notice/Detail';
import NotificationsPage from '../pages/Notifications';

// Festival Pages
import FestivalListPage from '../pages/Festival';
import FestivalDetailPage from '../pages/Festival/Detail';

// Community Pages
import CommunityListPage from '../pages/Community';
import CommunityPostDetailPage from '../pages/Community/Posts/Detail';
import CommunityTopicsPage from '../pages/Community/Topics';
import CommunityPostNewPage from '../pages/Community/Posts/New';
import CommunityPostEditPage from '../pages/Community/Posts/Edit';
import CommunityTopicFeedPage from '../pages/Community/TopicFeed';
import TopicPostsList from '../pages/Community/TopicFeed/TopicPostsList';
import TopicPostDetailRoute from '../pages/Community/TopicFeed/TopicPostDetailRoute';
import TopicPostNewRoute from '../pages/Community/TopicFeed/TopicPostNewRoute';

// Admin Pages
import AdminLayout from '../pages/Admin/AdminLayout';
import AdminPage from '../pages/Admin';
import CrawlingPage from '../pages/Admin/Crawling';
import CrawlingSchedulePage from '../pages/Admin/CrawlingSchedule';
import CrawlLogsPage from '../pages/Admin/CrawlLogs';

// Protected Routes
import ProtectedRoute from '../components/ProtectedRoute';
import ProtectedAdminRoute from '../components/ProtectedAdminRoute';

// Typography Page (임시)
import TypographyPage from '../pages/Typography';

// NotFound Page
import NotFoundPage from '../pages/NotFound';

const AppRouter = () => {
  return (
    <Routes>
      {/* Auth Routes */}
      <Route path="/login" element={<LoginPage />} />
      <Route path="/reset-password" element={<ResetPasswordPage />} />
      <Route path="/reset-password/success" element={<ResetPasswordSuccess />} />
      <Route path="/register" element={<RegisterPage />} />
      <Route path="/register/success" element={<SignupSuccessPage />} />

      {/* Main Route */}
      <Route path="/" element={<MainPage />} />

      {/* MyPage Routes (로그인 필요) */}
      <Route
        path="/mypage"
        element={
          <ProtectedRoute>
            <MyPageHome />
          </ProtectedRoute>
        }
      />
      <Route
        path="/mypage/bookmark"
        element={
          <ProtectedRoute>
            <BookmarkPage />
          </ProtectedRoute>
        }
      />
      <Route
        path="/mypage/keyword"
        element={
          <ProtectedRoute>
            <KeywordPage />
          </ProtectedRoute>
        }
      />
      <Route
        path="/mypage/password"
        element={
          <ProtectedRoute>
            <PasswordPage />
          </ProtectedRoute>
        }
      />
      <Route
        path="/mypage/posts"
        element={
          <ProtectedRoute>
            <MyPostsPage />
          </ProtectedRoute>
        }
      />

      {/* Notice Routes */}
      <Route path="/notice" element={<NoticeListPage />} />
      <Route path="/notice/:id" element={<NoticeDetailPage />} />

      {/* Notifications (로그인 필요) */}
      <Route
        path="/notifications"
        element={
          <ProtectedRoute>
            <NotificationsPage />
          </ProtectedRoute>
        }
      />

      {/* Festival Routes */}
      <Route path="/festival" element={<FestivalListPage />} />
      <Route path="/festival/:id" element={<FestivalDetailPage />} />

      {/* Community Routes */}
      <Route path="/community" element={<CommunityListPage />} />
      <Route
        path="/community/posts/new"
        element={
          <ProtectedRoute>
            <CommunityPostNewPage />
          </ProtectedRoute>
        }
      />
      <Route
        path="/community/posts/:postId"
        element={<CommunityPostDetailPage />}
      />
      <Route
        path="/community/posts/:postId/edit"
        element={
          <ProtectedRoute>
            <CommunityPostEditPage />
          </ProtectedRoute>
        }
      />
      <Route
        path="/community/topics"
        element={
          <ProtectedRoute>
            <CommunityTopicsPage />
          </ProtectedRoute>
        }
      />
      <Route
        path="/community/topics/:topicId"
        element={<CommunityTopicFeedPage />}
      >
        <Route index element={<TopicPostsList />} />
        <Route path="my-posts" element={<TopicPostsList />} />
        <Route
          path="posts/new"
          element={
            <ProtectedRoute>
              <TopicPostNewRoute />
            </ProtectedRoute>
          }
        />
        <Route path="posts/:postId" element={<TopicPostDetailRoute />} />
      </Route>

      {/* Admin Routes - 중첩 라우팅 (관리자 전용) */}
      <Route
        path="/admin"
        element={
          <ProtectedAdminRoute>
            <AdminLayout />
          </ProtectedAdminRoute>
        }
      >
        <Route index element={<AdminPage />} />
        <Route path="crawling" element={<CrawlingPage />} />
        <Route path="crawling-schedule" element={<CrawlingSchedulePage />} />
        <Route path="crawl-logs" element={<CrawlLogsPage />} />
        {/* 향후 추가될 어드민 페이지들 */}
        {/* <Route path="posts" element={<PostManagementPage />} /> */}
        {/* <Route path="stats" element={<StatisticsPage />} /> */}
      </Route>

      {/* Typography Route (임시) */}
      <Route path="/typography" element={<TypographyPage />} />

      {/* 404 Route */}
      <Route path="*" element={<NotFoundPage />} />
    </Routes>
  );
};

export default AppRouter;

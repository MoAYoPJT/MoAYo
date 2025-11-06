import { useState, useEffect } from 'react';
import { IconButton, Dialog, Portal, Button, Text } from '@chakra-ui/react';
import { FiBookmark } from 'react-icons/fi';
import { createBookmark, deleteBookmark, checkBookmarkStatus } from '@/api/bookmark';
import { useAuthStore } from '@/stores/authStore';
import { useNavigate } from 'react-router-dom';
import { toaster } from '@/components/ui/toaster';

export interface BookmarkButtonProps {
  announcementId: number;
}

const BookmarkButton = ({ announcementId }: BookmarkButtonProps) => {
  const [isBookmarked, setIsBookmarked] = useState(false);
  const [isLoading, setIsLoading] = useState(false);
  const [isCheckingStatus, setIsCheckingStatus] = useState(true);
  const [isLoginModalOpen, setIsLoginModalOpen] = useState(false);
  const navigate = useNavigate();
  const isLoggedIn = useAuthStore((state) => state.isLoggedIn());
  const accessToken = useAuthStore((state) => state.accessToken);

  // 초기 북마크 상태 확인
  useEffect(() => {
    const fetchBookmarkStatus = async () => {
      // 로그인하지 않았거나 announcementId가 없으면 상태 확인하지 않음
      // accessToken도 함께 확인하여 더 확실하게 체크
      if (!announcementId || !isLoggedIn || !accessToken) {
        setIsBookmarked(false);
        setIsCheckingStatus(false);
        return;
      }

      try {
        const status = await checkBookmarkStatus(announcementId);
        setIsBookmarked(status);
      } catch (error: any) {
        // 네트워크 에러나 인증 에러는 조용히 처리 (로그인 안된 상태에서 호출될 수 있음)
        if (
          error?.code === 'ERR_NETWORK' ||
          error?.response?.status === 401 ||
          error?.response?.status === 403 ||
          error?.response?.status === 500
        ) {
          // 조용히 처리 (로그인 안된 상태에서 발생할 수 있는 정상적인 에러)
          setIsBookmarked(false);
        } else {
          // 예상치 못한 에러만 콘솔에 출력
          console.error('북마크 상태 확인 실패:', error);
        }
      } finally {
        setIsCheckingStatus(false);
      }
    };

    fetchBookmarkStatus();
  }, [announcementId, isLoggedIn, accessToken]);

  // 북마크 토글 핸들러
  const handleBookmarkToggle = async () => {
    if (!announcementId) return;

    // 로그인 확인 - 로그인 안되어 있으면 모달만 띄우고 요청 보내지 않음
    if (!isLoggedIn) {
      setIsLoginModalOpen(true);
      return;
    }

    setIsLoading(true);

    try {
      if (isBookmarked) {
        // 북마크 삭제
        await deleteBookmark(announcementId);
        setIsBookmarked(false);
        toaster.create({
          title: '북마크 해제',
          description: '북마크가 해제되었습니다.',
          type: 'success',
          duration: 2000,
        });
      } else {
        // 북마크 생성
        await createBookmark(announcementId);
        setIsBookmarked(true);
        toaster.create({
          title: '북마크 추가',
          description: '북마크에 추가되었습니다.',
          type: 'success',
          duration: 2000,
        });
      }
    } catch (error: any) {
      console.error('북마크 토글 실패:', error);
      const errorMessage =
        error?.response?.data?.detail || '북마크 처리 중 오류가 발생했습니다.';
      toaster.create({
        title: '오류',
        description: errorMessage,
        type: 'error',
        duration: 3000,
      });
    } finally {
      setIsLoading(false);
    }
  };

  // 로그인 모달 확인 버튼 핸들러
  const handleLoginConfirm = () => {
    setIsLoginModalOpen(false);
    navigate('/login');
  };

  return (
    <>
      {/* 로그인 필요 모달 */}
      <Dialog.Root
        open={isLoginModalOpen}
        onOpenChange={(e) => setIsLoginModalOpen(e.open)}
      >
        <Portal>
          <Dialog.Backdrop />
          <Dialog.Positioner>
            <Dialog.Content>
              <Dialog.Header>
                <Dialog.Title>로그인이 필요합니다</Dialog.Title>
              </Dialog.Header>
              <Dialog.Body>
                <Text>북마크 기능을 사용하려면 로그인해주세요.</Text>
              </Dialog.Body>
              <Dialog.Footer>
                <Button
                  variant="outline"
                  onClick={() => setIsLoginModalOpen(false)}
                >
                  취소
                </Button>
                <Button onClick={handleLoginConfirm}>확인</Button>
              </Dialog.Footer>
            </Dialog.Content>
          </Dialog.Positioner>
        </Portal>
      </Dialog.Root>

      {/* 북마크 버튼 */}
      <IconButton
        aria-label={isBookmarked ? '북마크 해제' : '북마크 추가'}
        variant="ghost"
        size="lg"
        color={isBookmarked ? 'brand.500' : 'gray.600'}
        bg="transparent"
        _hover={{
          color: isBookmarked ? 'brand.600' : 'brand.500',
          bg: 'transparent',
        }}
        _active={{ color: 'brand.600' }}
        padding={0}
        onClick={handleBookmarkToggle}
        loading={isLoading || isCheckingStatus}
        disabled={isLoading || isCheckingStatus}
      >
        <FiBookmark
          size={24}
          fill={isBookmarked ? 'currentColor' : 'none'}
        />
      </IconButton>
    </>
  );
};

export default BookmarkButton;


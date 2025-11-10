import { useState, useEffect } from 'react';
import { Box } from '@chakra-ui/react';
import { FiBookmark } from 'react-icons/fi';
import { createBookmark, deleteBookmark } from '@/api/bookmark';
import { useAuthStore } from '@/stores/authStore';
import { toaster } from '@/components/ui/toaster';
import LoginRequiredModal from '@/components/common/modal/LoginRequiredModal';

export interface BookmarkButtonProps {
  announcementId: number;
  initialIsBookmarked?: boolean;
}

const BookmarkButton = ({
  announcementId,
  initialIsBookmarked = false,
}: BookmarkButtonProps) => {
  const [isBookmarked, setIsBookmarked] = useState(initialIsBookmarked);
  const [isLoading, setIsLoading] = useState(false);
  const [isLoginModalOpen, setIsLoginModalOpen] = useState(false);
  const isLoggedIn = useAuthStore((state) => state.isLoggedIn());

  // initialIsBookmarked가 변경되면 상태 업데이트
  useEffect(() => {
    setIsBookmarked(initialIsBookmarked);
  }, [initialIsBookmarked]);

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
    } catch (error: unknown) {
      console.error('북마크 토글 실패:', error);
      const errorMessage =
        (error as { response?: { data?: { detail?: string } } })?.response?.data
          ?.detail || '북마크 처리 중 오류가 발생했습니다.';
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

  return (
    <>
      <LoginRequiredModal
        isOpen={isLoginModalOpen}
        onClose={() => setIsLoginModalOpen(false)}
        message="북마크 기능을 사용하려면 로그인해주세요."
      />

      {/* 북마크 버튼 */}
      <Box
        as="button"
        aria-label={isBookmarked ? '북마크 해제' : '북마크 추가'}
        color={isBookmarked ? 'brand.500' : 'gray.600'}
        bg="transparent"
        border="none"
        outline="none"
        cursor={isLoading ? 'not-allowed' : 'pointer'}
        padding={0}
        paddingRight={2}
        display="flex"
        alignItems="center"
        justifyContent="center"
        opacity={isLoading ? 0.5 : 1}
        _hover={{
          color: isBookmarked ? 'brand.600' : 'brand.500',
          outline: 'none',
        }}
        _active={{ color: 'brand.600' }}
        _focus={{ outline: 'none' }}
        _focusVisible={{ outline: 'none' }}
        onClick={isLoading ? undefined : handleBookmarkToggle}
      >
        <FiBookmark size={24} fill={isBookmarked ? 'currentColor' : 'none'} />
      </Box>
    </>
  );
};

export default BookmarkButton;

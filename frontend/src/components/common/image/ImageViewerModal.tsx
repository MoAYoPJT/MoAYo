import { Dialog, Portal, Box, Image, IconButton, Icon } from '@chakra-ui/react';
import { FiChevronLeft, FiChevronRight, FiX } from 'react-icons/fi';
import { useState, useEffect } from 'react';

export interface ImageViewerModalProps {
  /**
   * 모달 열림/닫힘 상태
   */
  isOpen: boolean;

  /**
   * 모달 닫기 핸들러
   */
  onClose: () => void;

  /**
   * 이미지 URL 목록
   */
  images: string[];

  /**
   * 초기 이미지 인덱스
   */
  initialIndex?: number;
}

const ImageViewerModal = ({
  isOpen,
  onClose,
  images,
  initialIndex = 0,
}: ImageViewerModalProps) => {
  const [currentIndex, setCurrentIndex] = useState(initialIndex);

  useEffect(() => {
    if (isOpen) {
      setCurrentIndex(initialIndex);
    }
  }, [isOpen, initialIndex]);

  useEffect(() => {
    if (!isOpen) return;

    const handleKeyDown = (e: KeyboardEvent) => {
      if (e.key === 'ArrowLeft') {
        setCurrentIndex((prev) => (prev > 0 ? prev - 1 : images.length - 1));
      } else if (e.key === 'ArrowRight') {
        setCurrentIndex((prev) => (prev < images.length - 1 ? prev + 1 : 0));
      } else if (e.key === 'Escape') {
        onClose();
      }
    };

    window.addEventListener('keydown', handleKeyDown);
    return () => window.removeEventListener('keydown', handleKeyDown);
  }, [isOpen, images.length, onClose]);

  // 모달이 열릴 때 body 스크롤 방지
  useEffect(() => {
    if (isOpen) {
      document.body.style.overflow = 'hidden';
    } else {
      document.body.style.overflow = '';
    }
    return () => {
      document.body.style.overflow = '';
    };
  }, [isOpen]);

  const handlePrevious = () => {
    setCurrentIndex((prev) => (prev > 0 ? prev - 1 : images.length - 1));
  };

  const handleNext = () => {
    setCurrentIndex((prev) => (prev < images.length - 1 ? prev + 1 : 0));
  };

  if (!isOpen || images.length === 0) {
    return null;
  }

  const currentImage = images[currentIndex];

  return (
    <Dialog.Root open={isOpen} onOpenChange={(e) => !e.open && onClose()}>
      <Portal>
        <Dialog.Backdrop bg="blackAlpha.900" />
        <Dialog.Content
          position="fixed"
          inset={0}
          w="100vw"
          h="100vh"
          bg="transparent"
          boxShadow="none"
          p={0}
          display="flex"
          alignItems="center"
          justifyContent="center"
          overflow="hidden"
        >
          {/* 닫기 버튼 - 모달 기준 고정 위치 */}
          <IconButton
            position="fixed"
            top={4}
            right={4}
            zIndex={10}
            aria-label="닫기"
            size="lg"
            rounded="full"
            bg="transparent"
            color="white"
            border="1px solid"
            borderColor="white"
            _hover={{ bg: 'whiteAlpha.200' }}
            onClick={onClose}
          >
            <Icon as={FiX} boxSize={5} color="white" />
          </IconButton>

          {/* 이전 버튼 - 모달 기준 고정 위치 */}
          {images.length > 1 && (
            <IconButton
              position="fixed"
              left={4}
              top="50%"
              transform="translateY(-50%)"
              zIndex={10}
              aria-label="이전 이미지"
              size="lg"
              rounded="full"
              bg="transparent"
              color="white"
              border="1px solid"
              borderColor="white"
              _hover={{ bg: 'whiteAlpha.200' }}
              onClick={handlePrevious}
            >
              <Icon as={FiChevronLeft} boxSize={6} color="white" />
            </IconButton>
          )}

          {/* 다음 버튼 - 모달 기준 고정 위치 */}
          {images.length > 1 && (
            <IconButton
              position="fixed"
              right={4}
              top="50%"
              transform="translateY(-50%)"
              zIndex={10}
              aria-label="다음 이미지"
              size="lg"
              rounded="full"
              bg="transparent"
              color="white"
              border="1px solid"
              borderColor="white"
              _hover={{ bg: 'whiteAlpha.200' }}
              onClick={handleNext}
            >
              <Icon as={FiChevronRight} boxSize={6} color="white" />
            </IconButton>
          )}

          {/* 이미지 컨테이너 */}
          <Box
            w="100%"
            h="100%"
            display="flex"
            alignItems="center"
            justifyContent="center"
            px={16}
            pt={16}
            pb={20}
            onClick={(e) => {
              // 이미지 배경 클릭 시 닫기
              if (e.target === e.currentTarget) {
                onClose();
              }
            }}
          >
            <Image
              src={currentImage}
              alt={`이미지 ${currentIndex + 1}`}
              maxW="100%"
              maxH="100%"
              w="auto"
              h="auto"
              objectFit="contain"
              rounded="md"
              userSelect="none"
              pointerEvents="none"
            />
          </Box>

          {/* 이미지 인덱스 표시 - 모달 기준 고정 위치 */}
          {images.length > 1 && (
            <Box
              position="fixed"
              bottom={4}
              left="50%"
              transform="translateX(-50%)"
              zIndex={10}
              bg="blackAlpha.600"
              color="white"
              px={4}
              py={2}
              rounded="full"
              fontSize="sm"
              fontWeight="medium"
            >
              {currentIndex + 1} / {images.length}
            </Box>
          )}
        </Dialog.Content>
      </Portal>
    </Dialog.Root>
  );
};

export default ImageViewerModal;

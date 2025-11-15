import { Box, Image, HStack, IconButton } from '@chakra-ui/react';
import { LuX } from 'react-icons/lu';

export interface ImagePreviewItem {
  id?: string | number;
  url: string;
  alt?: string;
}

export interface ImagePreviewProps {
  /**
   * 이미지 목록
   */
  images: ImagePreviewItem[];

  /**
   * 이미지 삭제 핸들러 (선택적, 게시글 작성 시에만 사용)
   */
  onRemove?: (index: number) => void;

  /**
   * 이미지 클릭 핸들러 (선택적, 이미지 뷰어 모달 열기용)
   */
  onImageClick?: (index: number) => void;

  /**
   * 이미지 크기 (기본값: 120px)
   */
  size?: string;
}

const ImagePreview = ({
  images,
  onRemove,
  onImageClick,
  size = '120px',
}: ImagePreviewProps) => {
  if (!images || images.length === 0) {
    return null;
  }

  return (
    <Box
      overflowX="auto"
      pb={4}
      css={{
        '&::-webkit-scrollbar': {
          height: '8px',
        },
        '&::-webkit-scrollbar-track': {
          background: 'transparent',
          borderRadius: '4px',
        },
        '&::-webkit-scrollbar-thumb': {
          background: 'transparent',
          borderRadius: '4px',
        },
        '&:hover::-webkit-scrollbar-thumb': {
          background: '#cbd5e0',
        },
        '&:hover::-webkit-scrollbar-thumb:hover': {
          background: '#a0aec0',
        },
        '&::-webkit-scrollbar-thumb:hover': {
          background: '#a0aec0',
        },
        // Firefox
        scrollbarWidth: 'thin',
        scrollbarColor: 'transparent transparent',
        '&:hover': {
          scrollbarColor: '#cbd5e0 #f7fafc',
        },
      }}
    >
      <HStack gap={4} align="flex-start" minW="min-content" pb={2}>
        {images.map((image, index) => (
          <Box
            key={image.id || index}
            position="relative"
            flexShrink={0}
            w={size}
            h={size}
          >
            <Image
              src={image.url}
              alt={image.alt || `미리보기 ${index + 1}`}
              w="100%"
              h="100%"
              objectFit="cover"
              rounded="md"
              border="1px solid"
              borderColor="gray.200"
              cursor={onImageClick ? 'pointer' : 'default'}
              onClick={() => onImageClick?.(index)}
              transition="opacity 0.2s"
              _hover={onImageClick ? { opacity: 0.8 } : {}}
              onError={(e) => {
                e.currentTarget.style.display = 'none';
              }}
            />
            {onRemove && (
              <IconButton
                position="absolute"
                top={1}
                right={1}
                aria-label="이미지 삭제"
                size="xs"
                rounded="full"
                bg="blackAlpha.600"
                color="white"
                _hover={{ bg: 'blackAlpha.800' }}
                onClick={() => onRemove(index)}
              >
                <LuX size={12} />
              </IconButton>
            )}
          </Box>
        ))}
      </HStack>
    </Box>
  );
};

export default ImagePreview;


import { useState, useRef, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import {
  Box,
  Text,
  VStack,
  Container,
  HStack,
  Input,
  Textarea,
  Image,
  IconButton,
} from '@chakra-ui/react';
import BaseButton from '@/components/common/basebutton/BaseButton';
import Dropdown from '@/components/common/dropdown/Dropdown';
import ImageFileOnlyModal from '@/components/common/modal/ImageFileOnlyModal';
import { COMMUNITY_TOPICS, TOPIC_ID_MAP } from '@/constants/topics';
import { createPost } from '@/api/community';
import { LuPaperclip, LuImage, LuX } from 'react-icons/lu';

interface ImageFile {
  file: File;
  preview: string;
}

const CommunityPostNewPage = () => {
  const navigate = useNavigate();
  const fileInputRef = useRef<HTMLInputElement>(null);
  const [category, setCategory] = useState<string[]>(['GENERAL_INFO']);
  const [title, setTitle] = useState('');
  const [content, setContent] = useState('');
  const [images, setImages] = useState<ImageFile[]>([]);
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [isImageModalOpen, setIsImageModalOpen] = useState(false);
  const [invalidFiles, setInvalidFiles] = useState<string[]>([]);

  const handleImageClick = () => {
    fileInputRef.current?.click();
  };

  const handleImageChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const files = e.target.files;
    if (!files) return;

    const newImages: ImageFile[] = [];
    const invalidFiles: string[] = [];

    for (let i = 0; i < files.length; i++) {
      const file = files[i];
      // 이미지 파일인지 확인 (MIME 타입과 확장자 모두 체크)
      const isImageFile = file.type.startsWith('image/') || 
        /\.(jpg|jpeg|png|gif|webp|bmp|svg)$/i.test(file.name);
      
      if (isImageFile) {
        const preview = URL.createObjectURL(file);
        newImages.push({ file, preview });
      } else {
        invalidFiles.push(file.name);
      }
    }

    // 이미지가 아닌 파일이 선택된 경우 모달 표시
    if (invalidFiles.length > 0) {
      setInvalidFiles(invalidFiles);
      setIsImageModalOpen(true);
    }

    // 유효한 이미지 파일만 추가
    if (newImages.length > 0) {
      setImages((prev) => [...prev, ...newImages]);
    }

    // input 초기화하여 같은 파일도 다시 선택 가능하도록
    if (fileInputRef.current) {
      fileInputRef.current.value = '';
    }
  };

  const handleRemoveImage = (index: number) => {
    setImages((prev) => {
      const newImages = [...prev];
      // 미리보기 URL 해제
      URL.revokeObjectURL(newImages[index].preview);
      newImages.splice(index, 1);
      return newImages;
    });
  };

  const handleSubmit = async () => {
    const selectedCategory = category[0] || '';
    if (!selectedCategory || !title.trim() || !content.trim()) {
      return;
    }

    // 프론트엔드 토픽 ID를 백엔드 숫자 ID로 변환
    const topicId = TOPIC_ID_MAP[selectedCategory];
    if (!topicId) {
      console.error('유효하지 않은 토픽 ID:', selectedCategory);
      return;
    }

    try {
      setIsSubmitting(true);

      // 이미지 파일들을 File 배열로 변환
      const attachmentFiles = images.map((image) => image.file);

      const postData = {
        topic_id: topicId,
        title: title.trim(),
        content: content.trim(),
        attachments: attachmentFiles.length > 0 ? attachmentFiles : undefined,
        // announcement_id는 추후 구현
      };

      const response = await createPost(postData);
      console.log('게시글 작성 성공:', response);
      
      // 성공 시 게시글 상세 페이지로 이동
      navigate(`/community/posts/${response.id}`);
    } catch (error) {
      console.error('게시글 작성 실패:', error);
      // TODO: 에러 메시지 표시 (토스트 등)
      alert('게시글 작성에 실패했습니다. 다시 시도해주세요.');
    } finally {
      setIsSubmitting(false);
    }
  };

  // 컴포넌트 언마운트 시 미리보기 URL 정리
  useEffect(() => {
    return () => {
      images.forEach((image) => {
        URL.revokeObjectURL(image.preview);
      });
    };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  const categoryOptions = COMMUNITY_TOPICS.map((topic) => ({
    value: topic.id,
    label: topic.name,
  }));

  return (
    <Container maxW="4xl" pt={10} pb={28}>
      <VStack align="stretch" gap={6}>
        {/* 상단: 카테고리와 제목 */}
        <HStack gap={4} align="flex-start">
          <Box flexShrink={0} w="200px">
            <Dropdown
              options={categoryOptions}
              placeholder="TOPIC"
              value={category}
              onValueChange={(details) => setCategory(details.value)}
              fullWidth
            />
          </Box>
          <Box flex={1}>
            <Input
              placeholder="제목을 입력해주세요"
              value={title}
              onChange={(e) => setTitle(e.target.value)}
              w="full"
              h="40px"
              bg="white"
              borderColor="gray.300"
              _focus={{
                borderColor: 'blue.300',
                boxShadow: '0 0 0 1px #A4B8FB',
              }}
            />
          </Box>
        </HStack>

        {/* 내용 입력 영역 */}
        <Box>
          <Textarea
            placeholder="내용을 입력해주세요"
            value={content}
            onChange={(e) => setContent(e.target.value)}
            minH="400px"
            resize="none"
            bg="white"
            borderColor="gray.300"
            _focus={{
              borderColor: 'blue.300',
              boxShadow: '0 0 0 1px #A4B8FB',
            }}
          />
        </Box>

        {/* 이미지 미리보기 */}
        {images.length > 0 && (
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
                  key={index}
                  position="relative"
                  flexShrink={0}
                  w="120px"
                  h="120px"
                >
                  <Image
                    src={image.preview}
                    alt={`미리보기 ${index + 1}`}
                    w="100%"
                    h="100%"
                    objectFit="cover"
                    rounded="md"
                    border="1px solid"
                    borderColor="gray.200"
                  />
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
                    onClick={() => handleRemoveImage(index)}
                  >
                    <LuX size={12} />
                  </IconButton>
                </Box>
              ))}
            </HStack>
          </Box>
        )}

        {/* 하단: 첨부 옵션과 게시 버튼 */}
        <HStack justify="space-between" align="center">
          <HStack gap={4}>
            <HStack
              gap={2}
              cursor="pointer"
              _hover={{ color: 'blue.500' }}
              transition="color 0.2s"
            >
              <LuPaperclip size={20} />
              <Text textStyle="body-md" color="gray.600">
                공지사항 첨부
              </Text>
            </HStack>
            <Box position="relative">
              <input
                ref={fileInputRef}
                type="file"
                accept="image/*"
                multiple
                style={{ display: 'none' }}
                onChange={handleImageChange}
              />
              <HStack
                gap={2}
                cursor="pointer"
                _hover={{ color: 'blue.500' }}
                transition="color 0.2s"
                onClick={handleImageClick}
              >
                <LuImage size={20} />
                <Text textStyle="body-md" color="gray.600">
                  이미지 추가
                </Text>
                {images.length > 0 && (
                  <Text textStyle="body-sm" color="blue.500" fontWeight="600">
                    ({images.length})
                  </Text>
                )}
              </HStack>
            </Box>
          </HStack>

          <BaseButton
            variant="primary"
            colorPalette="gray"
            onClick={handleSubmit}
            w="120px"
            h="40px"
            disabled={
              category.length === 0 ||
              !title.trim() ||
              !content.trim() ||
              isSubmitting
            }
          >
            {isSubmitting ? '게시 중...' : '게시하기'}
          </BaseButton>
        </HStack>
      </VStack>

      {/* 이미지 파일 제한 모달 */}
      <ImageFileOnlyModal
        isOpen={isImageModalOpen}
        onClose={() => setIsImageModalOpen(false)}
        invalidFiles={invalidFiles}
      />
    </Container>
  );
};

export default CommunityPostNewPage;


import { useState, useRef, useEffect } from 'react';
import { useNavigate, useLocation } from 'react-router-dom';
import {
  Box,
  Text,
  VStack,
  Container,
  HStack,
  Input,
  Textarea,
  IconButton,
  type BoxProps,
} from '@chakra-ui/react';
import BaseButton from '@/components/common/basebutton/BaseButton';
import ImageFileOnlyModal from '@/components/common/modal/ImageFileOnlyModal';
import ImagePreview from '@/components/common/image/ImagePreview';
import NoticeSelectModal from '@/components/common/modal/NoticeSelectModal';
import AnnouncementEmbed from '@/components/features/community/AnnouncementEmbed';
import { createPost } from '@/api/community';
import { LuPaperclip, LuImage, LuX } from 'react-icons/lu';

interface ImageFile {
  file: File;
  preview: string;
}

interface CommunityPostNewPageProps {
  topicId?: number | null;
  topicName?: string | null;
  containerProps?: BoxProps;
}

const CommunityPostNewPage = ({
  topicId: propTopicId,
  containerProps,
}: CommunityPostNewPageProps = {}) => {
  const navigate = useNavigate();
  const location = useLocation();
  const locationState = (location.state as {
    categoryId?: string | null;
    topicName?: string | null;
    topicId?: number | null;
  } | null) ?? { categoryId: null, topicName: null, topicId: null };
  const fileInputRef = useRef<HTMLInputElement>(null);
  // props로 받은 topicId가 우선, 없으면 locationState에서 가져옴
  const selectedTopicId = propTopicId ?? locationState.topicId ?? null;
  const [title, setTitle] = useState('');
  const [content, setContent] = useState('');
  const [images, setImages] = useState<ImageFile[]>([]);
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [isImageModalOpen, setIsImageModalOpen] = useState(false);
  const [invalidFiles, setInvalidFiles] = useState<string[]>([]);
  const [isNoticeModalOpen, setIsNoticeModalOpen] = useState(false);
  const [selectedAnnouncement, setSelectedAnnouncement] = useState<{
    id: number;
    title: string;
    summary?: string;
    announcementType: 'NOTICE' | 'FESTIVAL';
  } | null>(null);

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
      const isImageFile =
        file.type.startsWith('image/') ||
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
    if (!selectedTopicId || !title.trim() || !content.trim()) {
      return;
    }

    try {
      setIsSubmitting(true);

      // 이미지 파일들을 File 배열로 변환
      const attachmentFiles = images.map((image) => image.file);

      const postData = {
        topic_id: selectedTopicId,
        title: title.trim(),
        content: content.trim(),
        attachments: attachmentFiles.length > 0 ? attachmentFiles : undefined,
        announcement_id: selectedAnnouncement?.id,
      };

      const response = await createPost(postData);
      console.log('게시글 작성 성공:', response);

      // 성공 시 게시글 상세 페이지로 이동
      if (selectedTopicId) {
        navigate(`/community/topics/${selectedTopicId}/posts/${response.id}`);
      } else {
        navigate(`/community/posts/${response.id}`);
      }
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

  // 토픽이 선택되지 않은 경우 토픽 선택 페이지로 리다이렉트 (props로 받은 경우는 제외)
  useEffect(() => {
    if (!selectedTopicId && !propTopicId) {
      navigate('/community/topics');
    }
  }, [selectedTopicId, propTopicId, navigate]);

  const ContentWrapper = containerProps ? Box : Container;
  const wrapperProps = containerProps
    ? containerProps
    : { maxW: '4xl', pt: 10, pb: 28 };

  return (
    <ContentWrapper {...wrapperProps}>
      <VStack align="stretch" gap={6}>
        {/* 상단: 제목 */}
        <Box>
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

        <Box position="relative">
          <Box position="relative">
            <Textarea
              placeholder="내용을 입력해주세요"
              value={content}
              onChange={(e) => setContent(e.target.value)}
              minH="400px"
              resize="none"
              bg="white"
              borderColor="gray.300"
              pb={selectedAnnouncement ? '120px' : undefined} // 공지사항이 있을 때 하단 여백 추가
              css={{
                '&::-webkit-scrollbar': {
                  width: '8px',
                },
                '&::-webkit-scrollbar-track': {
                  background: 'transparent',
                },
                '&::-webkit-scrollbar-thumb': {
                  background: 'transparent',
                  borderRadius: '4px',
                },
                '&:hover::-webkit-scrollbar-thumb': {
                  background: '#CBD5E0',
                },
                '&::-webkit-scrollbar-thumb:hover': {
                  background: '#A0AEC0',
                },
              }}
            />

            {/* 선택된 공지사항 표시 - textarea 내부 하단 */}
            {selectedAnnouncement && (
              <Box
                position="absolute"
                bottom="24px"
                left="10px"
                right="10px"
                pointerEvents="none" // textarea 입력 방해하지 않도록
              >
                <Box position="relative" pointerEvents="auto">
                  {' '}
                  {/* 삭제 버튼만 클릭 가능하도록 */}
                  <AnnouncementEmbed
                    announcementId={selectedAnnouncement.id}
                    announcementTitle={selectedAnnouncement.title}
                    announcementSummary={selectedAnnouncement.summary}
                    announcementType={selectedAnnouncement.announcementType}
                  />
                  <IconButton
                    aria-label="공지사항 제거"
                    size="sm"
                    variant="ghost"
                    onClick={() => setSelectedAnnouncement(null)}
                    color="gray.500"
                    _hover={{ color: 'red.500' }}
                    position="absolute"
                    top={2}
                    right={2}
                    bg="white"
                    boxShadow="sm"
                  >
                    <LuX size={16} />
                  </IconButton>
                </Box>
              </Box>
            )}
          </Box>
        </Box>

        {/* 이미지 미리보기 */}
        {images.length > 0 && (
          <ImagePreview
            images={images.map((image, index) => ({
              id: index,
              url: image.preview,
              alt: `미리보기 ${index + 1}`,
            }))}
            onRemove={handleRemoveImage}
          />
        )}

        {/* 하단: 첨부 옵션과 게시 버튼 */}
        <HStack justify="space-between" align="center">
          <HStack gap={4}>
            <HStack
              gap={2}
              cursor="pointer"
              _hover={{ color: 'blue.500' }}
              transition="color 0.2s"
              onClick={() => setIsNoticeModalOpen(true)}
            >
              <LuPaperclip size={20} />
              <Text textStyle="body-md" color="gray.600">
                공지사항ㆍ축제 공유
              </Text>
              {selectedAnnouncement && (
                <Text textStyle="body-sm" color="blue.500" fontWeight="600">
                  (선택됨)
                </Text>
              )}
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
              !selectedTopicId ||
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

      {/* 공지사항 선택 모달 */}
      <NoticeSelectModal
        isOpen={isNoticeModalOpen}
        onClose={() => setIsNoticeModalOpen(false)}
        onSelect={(notice) => setSelectedAnnouncement(notice)}
        selectedAnnouncementId={selectedAnnouncement?.id}
      />
    </ContentWrapper>
  );
};

export default CommunityPostNewPage;

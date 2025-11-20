import { useState, useRef, useEffect } from 'react';
import { useNavigate, useParams } from 'react-router-dom';
import {
  Box,
  Text,
  VStack,
  Container,
  HStack,
  Input,
  Textarea,
  IconButton,
} from '@chakra-ui/react';
import BaseButton from '@/components/common/basebutton/BaseButton';
import Dropdown from '@/components/common/dropdown/Dropdown';
import ImageFileOnlyModal from '@/components/common/modal/ImageFileOnlyModal';
import ImagePreview from '@/components/common/image/ImagePreview';
import NoticeSelectModal from '@/components/common/modal/NoticeSelectModal';
import AnnouncementEmbed from '@/components/features/community/AnnouncementEmbed';
import { COMMUNITY_TOPICS, TOPIC_ID_MAP } from '@/constants/topics';
import { getPostDetail } from '@/api/community';
import { updateCommunityPost } from '@/api/communityPosts';
import type { UpdateCommunityPostParams } from '@/api/communityPosts';
import { getAnnouncementDetail } from '@/api/announcements';
import { LuPaperclip, LuImage, LuX } from 'react-icons/lu';

interface ImageFile {
  id: string;
  file: File;
  preview: string;
}

interface ExistingAttachment {
  id: number;
  file_url: string;
  filename: string;
}

const CommunityPostEditPage = () => {
  const navigate = useNavigate();
  const { postId } = useParams<{ postId: string }>();
  const fileInputRef = useRef<HTMLInputElement>(null);

  const [category, setCategory] = useState<string[]>(['GENERAL_INFO']);
  const [title, setTitle] = useState('');
  const [content, setContent] = useState('');
  const [newImages, setNewImages] = useState<ImageFile[]>([]);
  const [existingAttachments, setExistingAttachments] = useState<
    ExistingAttachment[]
  >([]);
  const [deletedAttachmentIds, setDeletedAttachmentIds] = useState<number[]>(
    []
  );
  const [isSubmitting, setIsSubmitting] = useState(false);
  const [isLoading, setIsLoading] = useState(true);
  const [isImageModalOpen, setIsImageModalOpen] = useState(false);
  const [invalidFiles, setInvalidFiles] = useState<string[]>([]);
  const [isNoticeModalOpen, setIsNoticeModalOpen] = useState(false);
  const [selectedAnnouncement, setSelectedAnnouncement] = useState<{
    id: number;
    title: string;
    summary?: string;
    announcementType: 'NOTICE' | 'FESTIVAL';
  } | null>(null);

  // 기존 게시글 데이터 불러오기
  useEffect(() => {
    const fetchPostData = async () => {
      if (!postId) return;

      try {
        setIsLoading(true);
        const postData = await getPostDetail(Number(postId));

        // 카테고리 설정
        const topicKey = Object.keys(TOPIC_ID_MAP).find(
          (key) =>
            TOPIC_ID_MAP[key as keyof typeof TOPIC_ID_MAP] === postData.topic_id
        );
        if (topicKey) {
          setCategory([topicKey]);
        }

        // 제목, 내용 설정
        setTitle(postData.title);
        setContent(postData.content);

        // 기존 공지사항 설정
        if (postData.announcement_id && postData.announcement_title) {
          // announcement_type을 가져오기 위해 공지사항 상세 정보 조회
          try {
            const announcementDetail = await getAnnouncementDetail(
              postData.announcement_id
            );
            setSelectedAnnouncement({
              id: postData.announcement_id,
              title: postData.announcement_title,
              summary: postData.announcement_summary ?? undefined,
              announcementType:
                (announcementDetail.announcement_type as
                  | 'NOTICE'
                  | 'FESTIVAL') || 'NOTICE',
            });
          } catch (error) {
            console.error('공지사항 상세 정보 조회 실패:', error);
            // 실패 시 기본값으로 NOTICE 설정
            setSelectedAnnouncement({
              id: postData.announcement_id,
              title: postData.announcement_title,
              summary: postData.announcement_summary ?? undefined,
              announcementType: 'NOTICE',
            });
          }
        }

        // 기존 첨부파일 설정 (이미지만)
        if (postData.attachments) {
          const imageAttachments = postData.attachments
            .filter((att) => att.file_type === 'image')
            .map((att) => ({
              id: att.id,
              file_url: att.file_url,
              filename: att.filename,
            }));
          setExistingAttachments(imageAttachments);
        }
      } catch (error) {
        console.error('게시글 데이터 로드 실패:', error);
        alert('게시글을 불러올 수 없습니다.');
        navigate(-1);
      } finally {
        setIsLoading(false);
      }
    };

    fetchPostData();
  }, [postId, navigate]);

  const handleImageClick = () => {
    fileInputRef.current?.click();
  };

  const handleImageChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const files = e.target.files;
    if (!files) return;

    const newImagesArray: ImageFile[] = [];
    const invalidFilesArray: string[] = [];

    for (let i = 0; i < files.length; i++) {
      const file = files[i];
      // 이미지 파일인지 확인 (MIME 타입과 확장자 모두 체크)
      const isImageFile =
        file.type.startsWith('image/') ||
        /\.(jpg|jpeg|png|gif|webp|bmp|svg)$/i.test(file.name);

      if (isImageFile) {
        const preview = URL.createObjectURL(file);
        // 고유 ID 생성 (타임스탬프 + 랜덤)
        const uniqueId = `new-${Date.now()}-${Math.random()
          .toString(36)
          .substr(2, 9)}`;
        newImagesArray.push({ id: uniqueId, file, preview });
      } else {
        invalidFilesArray.push(file.name);
      }
    }

    // 이미지가 아닌 파일이 선택된 경우 모달 표시
    if (invalidFilesArray.length > 0) {
      setInvalidFiles(invalidFilesArray);
      setIsImageModalOpen(true);
    }

    // 유효한 이미지 파일만 추가
    if (newImagesArray.length > 0) {
      setNewImages((prev) => [...prev, ...newImagesArray]);
    }

    // input 초기화하여 같은 파일도 다시 선택 가능하도록
    if (fileInputRef.current) {
      fileInputRef.current.value = '';
    }
  };

  const handleRemoveNewImage = (imageId: string) => {
    setNewImages((prev) => {
      const imageToRemove = prev.find((img) => img.id === imageId);
      if (imageToRemove) {
        // 미리보기 URL 해제
        URL.revokeObjectURL(imageToRemove.preview);
      }
      return prev.filter((img) => img.id !== imageId);
    });
  };

  const handleRemoveExistingAttachment = (attachmentId: number) => {
    setDeletedAttachmentIds((prev) => [...prev, attachmentId]);
    setExistingAttachments((prev) =>
      prev.filter((att) => att.id !== attachmentId)
    );
  };

  const handleSubmit = async () => {
    const selectedCategory = category[0] || '';
    if (!selectedCategory || !title.trim() || !content.trim()) {
      return;
    }

    // 프론트엔드 토픽 ID를 백엔드 숫자 ID로 변환
    const selectedTopicId = TOPIC_ID_MAP[selectedCategory];
    if (!selectedTopicId) {
      console.error('유효하지 않은 토픽 ID:', selectedCategory);
      return;
    }

    if (!postId) return;

    try {
      setIsSubmitting(true);

      const updateParams: UpdateCommunityPostParams = {
        topic_id: selectedTopicId,
        title: title.trim(),
        content: content.trim(),
        insert_files: newImages.map((img) => img.file),
        delete_files: deletedAttachmentIds,
      };

      // 공지사항이 선택된 경우에만 필드 추가
      if (selectedAnnouncement?.id) {
        updateParams.announcement_id = selectedAnnouncement.id;
      }

      await updateCommunityPost(Number(postId), updateParams);

      console.log('게시글 수정 성공');

      // 성공 시 게시글 상세 페이지로 이동
      navigate(`/community/posts/${postId}`);
    } catch (error) {
      console.error('게시글 수정 실패:', error);
      alert('게시글 수정에 실패했습니다. 다시 시도해주세요.');
    } finally {
      setIsSubmitting(false);
    }
  };

  // 컴포넌트 언마운트 시 미리보기 URL 정리
  useEffect(() => {
    return () => {
      newImages.forEach((image) => {
        URL.revokeObjectURL(image.preview);
      });
    };
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  const categoryOptions = COMMUNITY_TOPICS.map((topic) => ({
    value: topic.id,
    label: topic.name,
  }));

  if (isLoading) {
    return (
      <Container maxW="4xl" pt={10} pb={28}>
        <Box textAlign="center" py={12}>
          <Text textStyle="body-md" color="gray.500">
            로딩 중...
          </Text>
        </Box>
      </Container>
    );
  }

  // 전체 이미지 목록 (기존 + 새로 추가)
  const allImages = [
    ...existingAttachments.map((att) => ({
      id: att.id,
      url: att.file_url,
      alt: att.filename,
      isExisting: true,
    })),
    ...newImages.map((image) => ({
      id: image.id,
      url: image.preview,
      alt: image.file.name,
      isExisting: false,
    })),
  ];

  const totalImageCount = existingAttachments.length + newImages.length;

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
        <Box position="relative">
          <Textarea
            placeholder="내용을 입력해주세요"
            value={content}
            onChange={(e) => setContent(e.target.value)}
            minH="400px"
            resize="none"
            bg="white"
            borderColor="gray.300"
            pb={selectedAnnouncement ? '120px' : undefined}
            _focus={{
              borderColor: 'blue.300',
              boxShadow: '0 0 0 1px #A4B8FB',
            }}
          />

          {/* 선택된 공지사항 표시 - textarea 내부 하단 */}
          {selectedAnnouncement && (
            <Box
              position="absolute"
              bottom="24px"
              left="10px"
              right="10px"
              pointerEvents="none"
            >
              <Box position="relative" pointerEvents="auto">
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
        {/* 이미지 미리보기 */}
        {totalImageCount > 0 && (
          <ImagePreview
            images={allImages}
            onRemove={(index) => {
              // index를 받아서 실제 이미지 찾기
              const image = allImages[index];
              if (!image) return;

              if (image.isExisting) {
                // 기존 이미지 삭제 (id가 number)
                handleRemoveExistingAttachment(image.id as number);
              } else {
                // 새 이미지 삭제 (id가 string)
                handleRemoveNewImage(image.id as string);
              }
            }}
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
                {totalImageCount > 0 && (
                  <Text textStyle="body-sm" color="blue.500" fontWeight="600">
                    ({totalImageCount})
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
            {isSubmitting ? '수정 중...' : '수정하기'}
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
        onSelect={setSelectedAnnouncement}
        selectedAnnouncementId={selectedAnnouncement?.id}
      />
    </Container>
  );
};

export default CommunityPostEditPage;

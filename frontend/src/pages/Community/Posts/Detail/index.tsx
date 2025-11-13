import { useParams, useNavigate } from 'react-router-dom';
import { useState, useEffect } from 'react';
import {
  Box,
  Text,
  VStack,
  Container,
  HStack,
  Avatar,
  Image,
  Input,
  Separator,
  Dialog,
  Portal,
  Button,
} from '@chakra-ui/react';
import { FaHeart, FaCommentDots } from 'react-icons/fa';
import { LuPencil, LuTrash2 } from 'react-icons/lu';
import BaseButton from '@/components/common/basebutton/BaseButton';
import {
  getPostDetail,
  deletePost,
  type PostDetailResponse,
} from '@/api/community';

interface Comment {
  id: number;
  author: string;
  authorImage?: string;
  isAnonymous: boolean;
  content: string;
  likes: number;
  date: string;
}

// TODO: JWT 토큰에서 user_id 추출 유틸리티 구현 필요
// 임시로 수정 버튼이 항상 표시되도록 설정
// 실제 구현 시 /users/me API를 호출하여 user_id를 가져와야 함

const CommunityPostDetailPage = () => {
  const { postId } = useParams<{ postId: string }>();
  const navigate = useNavigate();
  const [comment, setComment] = useState('');
  const [postData, setPostData] = useState<PostDetailResponse | null>(null);
  const [isLoading, setIsLoading] = useState(true);
  const [isDeleting, setIsDeleting] = useState(false);
  const [isDeleteModalOpen, setIsDeleteModalOpen] = useState(false);
  // TODO: 실제 user_id 비교 로직 구현 필요
  // const currentUserId = getUserIdFromToken();

  useEffect(() => {
    const fetchPostDetail = async () => {
      if (!postId) return;

      try {
        setIsLoading(true);
        const data = await getPostDetail(Number(postId));
        setPostData(data);
      } catch (error) {
        console.error('게시글 상세 로드 실패:', error);
        setPostData(null);
      } finally {
        setIsLoading(false);
      }
    };

    fetchPostDetail();
  }, [postId]);

  // 날짜 포맷팅 함수
  const formatDate = (dateString: string) => {
    const date = new Date(dateString);
    const year = date.getFullYear();
    const month = String(date.getMonth() + 1).padStart(2, '0');
    const day = String(date.getDate()).padStart(2, '0');
    return `${year}.${month}.${day}`;
  };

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

  if (!postData) {
    return (
      <Container maxW="4xl" pt={10} pb={28}>
        <Box textAlign="center" py={12}>
          <Text textStyle="body-md" color="gray.500">
            게시글을 찾을 수 없습니다.
          </Text>
        </Box>
      </Container>
    );
  }

  const comments: Comment[] = [
    {
      id: 1,
      author: '싸피대 물리학과 길교수',
      authorImage: '/images/profile_temp.png',
      isAnonymous: false,
      content:
        '오 좋은데?? 잘됐다. 이제부터 점심시간마다 30분씩 투자해보는거야 어때?',
      likes: 15,
      date: '2025-11-03',
    },
    {
      id: 2,
      author: '익명',
      isAnonymous: true,
      content:
        '오 좋은데?? 잘됐다. 이제부터 점심시간마다 30분씩 투자해보는거야 어때?',
      likes: 0,
      date: '2025-11-03',
    },
  ];

  const handleSubmitComment = () => {
    if (!comment.trim()) return;
    // TODO: 댓글 작성 API 호출
    console.log('댓글 작성:', { comment });
    setComment('');
  };

  const handleDeleteClick = () => {
    setIsDeleteModalOpen(true);
  };

  const handleDeleteConfirm = async () => {
    if (!postId || !postData) return;

    try {
      setIsDeleting(true);
      await deletePost(Number(postId));
      setIsDeleteModalOpen(false);
      navigate('/community');
    } catch (error) {
      console.error('게시글 삭제 실패:', error);
      alert('게시글 삭제에 실패했습니다. 다시 시도해주세요.');
    } finally {
      setIsDeleting(false);
    }
  };

  const handleDeleteCancel = () => {
    setIsDeleteModalOpen(false);
  };

  return (
    <Container maxW="4xl" pt={10} pb={28}>
      <VStack align="stretch" gap={0}>
        {/* 게시글 헤더 */}
        <Box px={{ base: 4, md: 8 }} pb={4}>
          <VStack align="stretch" gap={4}>
            {/* 제목과 수정 버튼 */}
            <HStack justify="space-between" align="flex-start">
              <Text
                textStyle="heading-lg"
                fontWeight="semibold"
                color="gray.900"
                flex={1}
              >
                {postData.title}
              </Text>
              {/* TODO: 실제 user_id 비교 로직 구현 필요 - 임시로 항상 표시 */}
              <HStack gap={2}>
                <BaseButton
                  variant="ghost"
                  colorPalette="gray"
                  onClick={() => navigate(`/community/posts/${postId}/edit`)}
                  size="xs"
                  w="auto"
                  h="28px"
                  px={2}
                >
                  <HStack gap={1}>
                    <LuPencil size={12} />
                    <Text fontSize="xs">수정하기</Text>
                  </HStack>
                </BaseButton>
                <BaseButton
                  variant="ghost"
                  colorPalette="gray"
                  onClick={handleDeleteClick}
                  size="xs"
                  w="auto"
                  h="28px"
                  px={2}
                  disabled={isDeleting}
                >
                  <HStack gap={1} color="red.500">
                    <LuTrash2 size={12} />
                    <Text fontSize="xs">삭제하기</Text>
                  </HStack>
                </BaseButton>
              </HStack>
            </HStack>

            {/* 작성자 정보 */}
            <HStack gap={3} align="center" justify="space-between">
              <HStack gap={3} align="center">
                <Avatar.Root size="sm" bg="gray.100">
                  <Avatar.Image
                    src={postData.profile_image_url || undefined}
                    alt={postData.username}
                  />
                  <Avatar.Fallback name={postData.username} />
                </Avatar.Root>
                <Text textStyle="body-md" color="gray.700">
                  {postData.username}
                </Text>
              </HStack>
              <Text textStyle="body-sm" color="gray.500">
                {formatDate(postData.created_at)}
              </Text>
            </HStack>
          </VStack>
        </Box>

        <Box px={{ base: 4, md: 8 }}>
          <Separator />
        </Box>

        {/* 게시글 본문 */}
        <Box px={{ base: 4, md: 8 }} py={6} minH="200px">
          <VStack align="stretch" gap={6}>
            {/* 본문 텍스트 */}
            <Text
              textStyle="body-md"
              color="gray.800"
              whiteSpace="pre-wrap"
              lineHeight="1.8"
            >
              {postData.content}
            </Text>

            {/* 게시글 이미지 */}
            {postData.image_url && (
              <Box>
                <Image
                  src={postData.image_url}
                  alt="게시글 이미지"
                  w="100%"
                  h="auto"
                  objectFit="contain"
                  rounded="md"
                  onError={(e) => {
                    e.currentTarget.style.display = 'none';
                  }}
                />
              </Box>
            )}
          </VStack>
        </Box>

        {/* 좋아요/댓글 수 */}
        <Box px={{ base: 4, md: 8 }} pb={2}>
          <HStack gap={6}>
            <HStack gap={2} cursor="pointer" _hover={{ color: 'red.500' }}>
              <FaHeart size={18} />
              <Text textStyle="body-md" color="gray.600">
                {postData.likes_count}
              </Text>
            </HStack>
            <HStack gap={2}>
              <FaCommentDots size={18} color="gray" />
              <Text textStyle="body-md" color="gray.600">
                {postData.comments_count}
              </Text>
            </HStack>
          </HStack>
        </Box>

        {/* 댓글 입력란 */}
        <Box px={{ base: 4, md: 8 }} pt={2}>
          <VStack align="stretch" gap={3}>
            <HStack gap={3}>
              <Input
                placeholder="댓글을 입력해주세요."
                value={comment}
                onChange={(e) => setComment(e.target.value)}
                onKeyPress={(e) => {
                  if (e.key === 'Enter' && !e.shiftKey) {
                    e.preventDefault();
                    handleSubmitComment();
                  }
                }}
                flex={1}
                bg="white"
                borderColor="gray.300"
                rounded="3xl"
                _focus={{
                  borderColor: 'blue.300',
                  boxShadow: '0 0 0 1px #A4B8FB',
                }}
              />
              <BaseButton
                variant="primary"
                colorPalette="brand"
                onClick={handleSubmitComment}
                w="60px"
                h="40px"
                disabled={!comment.trim()}
              >
                작성
              </BaseButton>
            </HStack>
          </VStack>
        </Box>

        {/* 댓글 목록 */}
        <Box px={{ base: 4, md: 8 }} py={6}>
          <VStack align="stretch" gap={0}>
            {comments.map((comment, index) => (
              <Box key={comment.id}>
                <VStack align="stretch" gap={3} py={4}>
                  <HStack gap={3} align="center">
                    <Avatar.Root size="sm" bg="gray.100">
                      {!comment.isAnonymous && comment.authorImage ? (
                        <Avatar.Image
                          src={comment.authorImage}
                          alt={comment.author}
                        />
                      ) : null}
                      <Avatar.Fallback name={comment.author} />
                    </Avatar.Root>
                    <Text textStyle="body-md" fontWeight="600" color="gray.700">
                      {comment.author}
                    </Text>
                  </HStack>
                  <Text
                    textStyle="body-md"
                    color="gray.800"
                    whiteSpace="pre-wrap"
                    lineHeight="1.8"
                  >
                    {comment.content}
                  </Text>
                  <HStack gap={4}>
                    <HStack
                      gap={2}
                      cursor="pointer"
                      _hover={{ color: 'red.500' }}
                    >
                      <FaHeart size={14} />
                      <Text textStyle="body-sm" color="gray.500">
                        {comment.likes}
                      </Text>
                    </HStack>
                  </HStack>
                </VStack>
                {index < comments.length - 1 && <Separator />}
              </Box>
            ))}
          </VStack>
        </Box>
      </VStack>

      {/* 삭제 확인 모달 */}
      <Dialog.Root
        open={isDeleteModalOpen}
        onOpenChange={(e) => !e.open && handleDeleteCancel()}
      >
        <Portal>
          <Dialog.Backdrop />
          <Dialog.Positioner>
            <Dialog.Content>
              <Dialog.Header>
                <Dialog.Title>게시글 삭제</Dialog.Title>
              </Dialog.Header>
              <Dialog.Body>
                <Text>정말 이 게시글을 삭제하시겠습니까?</Text>
                <Text textStyle="body-sm" color="gray.500" mt={2}>
                  삭제된 게시글은 복구할 수 없습니다.
                </Text>
              </Dialog.Body>
              <Dialog.Footer>
                <HStack gap={2}>
                  <Button variant="outline" onClick={handleDeleteCancel}>
                    취소
                  </Button>
                  <Button
                    variant="solid"
                    bg="red.500"
                    color="white"
                    _hover={{ bg: 'red.600' }}
                    _active={{ bg: 'red.700' }}
                    onClick={handleDeleteConfirm}
                    disabled={isDeleting}
                  >
                    {isDeleting ? '삭제 중...' : '삭제'}
                  </Button>
                </HStack>
              </Dialog.Footer>
            </Dialog.Content>
          </Dialog.Positioner>
        </Portal>
      </Dialog.Root>
    </Container>
  );
};

export default CommunityPostDetailPage;

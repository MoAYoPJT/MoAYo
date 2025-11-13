import { useParams } from 'react-router-dom';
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
  Checkbox,
  Separator,
} from '@chakra-ui/react';
import { FaHeart, FaCommentDots } from 'react-icons/fa';
import { getPostDetail, type PostDetailResponse } from '@/api/community';

interface Comment {
  id: number;
  author: string;
  authorImage?: string;
  isAnonymous: boolean;
  content: string;
  likes: number;
  date: string;
}

const CommunityPostDetailPage = () => {
  const { postId } = useParams<{ postId: string }>();
  const [comment, setComment] = useState('');
  const [isAnonymous, setIsAnonymous] = useState(false);
  const [postData, setPostData] = useState<PostDetailResponse | null>(null);
  const [isLoading, setIsLoading] = useState(true);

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
    console.log('댓글 작성:', { comment, isAnonymous });
    setComment('');
  };

  return (
    <Container maxW="4xl" pt={10} pb={28}>
      <VStack align="stretch" gap={0}>
        {/* 게시글 헤더 */}
        <Box px={{ base: 4, md: 8 }} pb={6}>
          <VStack align="stretch" gap={4}>
            {/* 제목 */}
            <Text textStyle="heading-lg" fontWeight="bold" color="gray.900">
              {postData.title}
            </Text>

            {/* 작성자 정보 */}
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
              <Text textStyle="body-sm" color="gray.500">
                {formatDate(postData.created_at)}
              </Text>
            </HStack>
          </VStack>
        </Box>

        <Separator />

        {/* 게시글 본문 */}
        <Box px={{ base: 4, md: 8 }} py={6}>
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

        <Separator />

        {/* 좋아요/댓글 수 */}
        <Box px={{ base: 4, md: 8 }} py={4}>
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

        <Separator />

        {/* 댓글 입력란 */}
        <Box px={{ base: 4, md: 8 }} py={6}>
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
                _focus={{
                  borderColor: 'blue.300',
                  boxShadow: '0 0 0 1px #A4B8FB',
                }}
              />
              <Checkbox.Root
                checked={isAnonymous}
                onCheckedChange={(details) =>
                  setIsAnonymous(details.checked === true)
                }
                colorPalette="gray"
              >
                <Checkbox.HiddenInput />
                <Checkbox.Control />
                <Checkbox.Label>
                  <Text textStyle="body-sm" color="gray.600">
                    익명
                  </Text>
                </Checkbox.Label>
              </Checkbox.Root>
            </HStack>
          </VStack>
        </Box>

        <Separator />

        {/* 댓글 목록 */}
        <Box px={{ base: 4, md: 8 }} py={6}>
          <VStack align="stretch" gap={0}>
            {comments.map((comment, index) => (
              <Box key={comment.id}>
                <VStack align="stretch" gap={3} pb={6}>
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
    </Container>
  );
};

export default CommunityPostDetailPage;

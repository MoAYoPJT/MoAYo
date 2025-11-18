import { useEffect, useMemo, useState } from 'react';
import {
  Box,
  Center,
  Flex,
  Spinner,
  Text,
  Separator,
  VStack,
} from '@chakra-ui/react';
import { useNavigate } from 'react-router-dom';
import MyPageSidebar from '@/components/features/mypage/MyPageSidebar';
import PostListItem from '@/components/features/community/PostListItem';
import CommonPagination from '@/components/common/pagination/Pagination';
import {
  getMyPosts,
  type CommunityPostItem,
  type CommunityPostsMeta,
} from '@/api/communityPosts';
import { useAuthStore } from '@/stores/authStore';
import { TOPIC_NAMES } from '@/constants/topics';

const PAGE_SIZE = 10;

const MyPostsPage = () => {
  const navigate = useNavigate();
  const isLoggedIn = useAuthStore((state) => state.isLoggedIn());
  const [currentPage, setCurrentPage] = useState(1);
  const [posts, setPosts] = useState<CommunityPostItem[]>([]);
  const [postsMeta, setPostsMeta] = useState<CommunityPostsMeta>({
    page: 1,
    page_size: PAGE_SIZE,
    total: 0,
  });
  const [isPostsLoading, setIsPostsLoading] = useState(false);

  useEffect(() => {
    // 로그인 상태 확인 - 커뮤니티 페이지는 Outlet 안에서 렌더링되어 이미 인증된 상태
    if (!isLoggedIn) {
      return;
    }

    const fetchPosts = async () => {
      try {
        setIsPostsLoading(true);
        const response = await getMyPosts({
          page: currentPage,
          page_size: PAGE_SIZE,
        });

        setPosts(response.posts);
        setPostsMeta(response.meta);
      } catch (err) {
        console.error('게시글 목록 조회 실패:', err);
        // 커뮤니티 페이지와 동일하게 에러 상태만 설정하지 않고 조용히 처리
        setPosts([]);
        setPostsMeta({
          page: 1,
          page_size: PAGE_SIZE,
          total: 0,
        });
      } finally {
        setIsPostsLoading(false);
      }
    };

    fetchPosts();
  }, [currentPage, isLoggedIn]);

  const totalPages = useMemo(
    () => Math.ceil(postsMeta.total / PAGE_SIZE),
    [postsMeta.total]
  );

  return (
    <Flex minH="100vh" bg="white">
      {/* Sidebar */}
      <MyPageSidebar />

      {/* Main Content */}
      <Box flex={1} py={8} px={12} bg="white">
        <Box maxW="960px" mx="auto">
          <Text fontSize="2xl" fontWeight="bold" mb={0}>
            작성한 게시글
          </Text>
          <Separator mt={2} mb={8} borderColor="gray.400" borderWidth="1px" />

          {isPostsLoading ? (
            <Center py={20}>
              <Spinner size="lg" color="brand.500" />
            </Center>
          ) : posts.length === 0 ? (
            <Center
              py={20}
              border="1px"
              borderColor="gray.200"
              borderRadius="lg"
              bg="white"
            >
              <VStack gap={3}>
                <Text fontSize="lg" fontWeight="bold">
                  작성한 게시글이 없습니다
                </Text>
                <Text color="gray.600" fontSize="sm">
                  커뮤니티에 첫 게시글을 작성해보세요.
                </Text>
              </VStack>
            </Center>
          ) : (
            <>
              <VStack align="stretch" gap={0}>
                {posts.map((post, idx) => (
                  <Box key={post.id}>
                    <PostListItem
                      nickname={post.username}
                      title={post.title}
                      body={post.content}
                      likeCount={post.likes_count}
                      commentCount={post.comments_count}
                      createdAt={post.created_at}
                      thumbnailUrl={
                        post.attachments?.[0]?.file_url ?? undefined
                      }
                      profileImageUrl={post.profile_image_url ?? undefined}
                      announcementId={post.announcement_id ?? undefined}
                      announcementTitle={post.announcement_title ?? undefined}
                      announcementSummary={
                        post.announcement_summary ?? undefined
                      }
                      topicName={
                        TOPIC_NAMES[post.topic_name] ?? post.topic_name
                      }
                      paddingX={0}
                      paddingY={5}
                      isLiked={post.is_liked}
                      onClick={() =>
                        navigate(
                          `/community/topics/${post.topic_id}/posts/${post.id}`
                        )
                      }
                    />
                    {idx < posts.length - 1 && (
                      <Separator borderColor="gray.100" />
                    )}
                  </Box>
                ))}
              </VStack>

              {totalPages > 1 && (
                <Flex justify="center" mt={8}>
                  <CommonPagination
                    count={postsMeta.total}
                    pageSize={postsMeta.page_size || PAGE_SIZE}
                    page={currentPage}
                    onPageChange={setCurrentPage}
                  />
                </Flex>
              )}
            </>
          )}
        </Box>
      </Box>
    </Flex>
  );
};

export default MyPostsPage;

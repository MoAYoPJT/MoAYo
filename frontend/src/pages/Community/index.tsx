import {
  Box,
  Flex,
  Image,
  Text,
  VStack,
  Spinner,
  Center,
} from '@chakra-ui/react';
import { Link, useNavigate } from 'react-router-dom';
import { useEffect, useMemo, useState } from 'react';
import PostListItem from '@/components/features/community/PostListItem';
import CommonPagination from '@/components/common/pagination/Pagination';
import HotTopicCard, {
  type HotTopicItem,
} from '@/components/features/community/HotTopicCard';
import MyTopicList from '@/components/features/community/MyTopicList';
import noTopicIllustration from '@/assets/imgs/no-topic.png';
import { COMMUNITY_TOPICS, getTopicNameById } from '@/constants/topics';
import {
  getMyCommunityTopics,
  type CommunityTopicResponse,
} from '@/api/communityTopics';
import { useAuthStore } from '@/stores/authStore';
import {
  getCommunityPosts,
  type CommunityPostItem,
  type CommunityPostsMeta,
} from '@/api/communityPosts';
import { useHotTopicsStream } from '@/hooks/useHotTopicsStream';

const PAGE_SIZE = 10;

const CommunityListPage = () => {
  const navigate = useNavigate();
  const [currentPage, setCurrentPage] = useState(1);
  const [myTopics, setMyTopics] = useState<CommunityTopicResponse[]>([]);
  const [isMyTopicsLoading, setIsMyTopicsLoading] = useState(true);
  const [myTopicsError, setMyTopicsError] = useState<string | null>(null);
  const authUser = useAuthStore((state) => state.user);
  const { topics: streamedHotTopics, lastUpdatedAt: hotTopicsUpdatedAt } =
    useHotTopicsStream();
  const myTopicIds = useMemo(
    () => myTopics.map((topic) => topic.id),
    [myTopics]
  );
  const [posts, setPosts] = useState<CommunityPostItem[]>([]);
  const [isPostsLoading, setIsPostsLoading] = useState(true);
  const [postsError, setPostsError] = useState<string | null>(null);
  const [postsMeta, setPostsMeta] = useState<CommunityPostsMeta>({
    page: 1,
    page_size: PAGE_SIZE,
    total: 0,
  });

  const hotTopicItems = useMemo<HotTopicItem[]>(() => {
    if (streamedHotTopics.length > 0) {
      return streamedHotTopics.slice(0, 5).map((topic) => ({
        id: topic.topic_id,
        name: getTopicNameById(topic.topic_name) ?? topic.topic_name,
        rank: topic.rank,
        href: `/community/topics/${topic.topic_id}`,
      }));
    }
    return COMMUNITY_TOPICS.slice(0, 5).map((topic) => ({
      id: topic.id,
      name: topic.name,
      href: `/community/topics/${topic.id}`,
    }));
  }, [streamedHotTopics]);

  const hotTopicsUpdatedLabel = useMemo(() => {
    if (!hotTopicsUpdatedAt) return null;
    const date = new Date(hotTopicsUpdatedAt);
    if (Number.isNaN(date.getTime())) return null;
    const hours = String(date.getHours()).padStart(2, '0');
    return `${hours}:00 기준`;
  }, [hotTopicsUpdatedAt]);

  useEffect(() => {
    if (!isMyTopicsLoading) {
      setCurrentPage(1);
    }
  }, [isMyTopicsLoading, myTopicIds]);

  useEffect(() => {
    const fetchMyTopics = async () => {
      if (!authUser) {
        setMyTopics([]);
        setIsMyTopicsLoading(false);
        setMyTopicsError(null);
        return;
      }
      try {
        setIsMyTopicsLoading(true);
        setMyTopicsError(null);
        const data = await getMyCommunityTopics();
        setMyTopics(data);
      } catch (error) {
        console.error('나의 토픽 조회 실패:', error);
        setMyTopics([]);
        setMyTopicsError('관심 토픽 정보를 불러오지 못했습니다.');
      } finally {
        setIsMyTopicsLoading(false);
      }
    };

    fetchMyTopics();
  }, [authUser]);

  useEffect(() => {
    if (isMyTopicsLoading) {
      return;
    }

    const fetchPosts = async () => {
      try {
        setIsPostsLoading(true);
        setPostsError(null);

        if (myTopicIds.length === 0) {
          const response = await getCommunityPosts({
            page: currentPage,
            page_size: PAGE_SIZE,
          });
          setPosts(response.posts);
          setPostsMeta(response.meta);
          return;
        }

        const pageSizePerTopic = PAGE_SIZE * currentPage;
        const responses = await Promise.all(
          myTopicIds.map((topicId) =>
            getCommunityPosts({
              page: 1,
              page_size: pageSizePerTopic,
              topic_id: topicId,
            })
          )
        );

        const mergedPosts = responses.flatMap((res) => res.posts);
        const sortedPosts = mergedPosts.sort(
          (a, b) =>
            new Date(b.created_at).getTime() - new Date(a.created_at).getTime()
        );
        const total = responses.reduce(
          (acc, res) => acc + (res.meta?.total ?? 0),
          0
        );
        const start = (currentPage - 1) * PAGE_SIZE;
        const end = start + PAGE_SIZE;
        const paginated = sortedPosts.slice(start, end);

        setPosts(paginated);
        setPostsMeta({
          page: currentPage,
          page_size: PAGE_SIZE,
          total: total || sortedPosts.length,
        });
      } catch (error) {
        console.error('게시글 목록 조회 실패:', error);
        setPosts([]);
        setPostsMeta({ page: currentPage, page_size: PAGE_SIZE, total: 0 });
        setPostsError(
          '게시글을 불러오지 못했습니다. 잠시 후 다시 시도해주세요.'
        );
      } finally {
        setIsPostsLoading(false);
      }
    };

    fetchPosts();
  }, [currentPage, myTopicIds, isMyTopicsLoading]);

  return (
    <Box px="pageX" py={{ base: 8, md: 10 }}>
      <VStack align="stretch" gap={{ base: 6, md: 8 }}>
        <Flex align="center" gap="2" fontSize="sm" color="gray.400">
          <Link to="/" style={{ textDecoration: 'none' }}>
            <Text color="gray.500" _hover={{ color: 'gray.700' }}>
              홈
            </Text>
          </Link>
          <Text aria-hidden="true">&gt;</Text>
          <Link to="/community" style={{ textDecoration: 'none' }}>
            <Text color="gray.500" _hover={{ color: 'gray.700' }}>
              커뮤니티
            </Text>
          </Link>
        </Flex>

        <Flex
          align="flex-start"
          gap={{ base: 6, lg: 10 }}
          direction={{ base: 'column', lg: 'row' }}
        >
          <Box flex="1" minW="0">
            <VStack align="stretch" gap={{ base: 6, md: 8 }}>
              <Box>
                <Flex align="center" gap="3" mb="4">
                  <Text fontSize="xl" fontWeight="bold">
                    나의 TOPIC
                  </Text>
                  <Link
                    to="/community/topics"
                    style={{ textDecoration: 'none' }}
                  >
                    <Text fontSize="sm" color="gray.300" fontWeight="medium">
                      변경하기
                    </Text>
                  </Link>
                </Flex>

                {isMyTopicsLoading ? (
                  <Center py={10}>
                    <Spinner size="md" color="orange.400" />
                  </Center>
                ) : myTopics.length > 0 ? (
                  <MyTopicList topics={myTopics} />
                ) : authUser ? (
                  <Box textAlign="center">
                    <VStack align="center" gap="0">
                      <Image
                        src={noTopicIllustration}
                        alt="선택한 토픽이 없을 때 안내"
                        boxSize={{ base: '120px', md: '160px' }}
                        objectFit="contain"
                        mb="3"
                      />
                      <Text fontSize="md" color="gray.600" fontWeight="medium">
                        앗! 선택한 TOPIC이 없어요
                      </Text>
                      <Text fontSize="sm" color="gray.500">
                        '변경하기'를 통해 관심있는 주제를 선택해보세요
                      </Text>
                    </VStack>
                    {myTopicsError && (
                      <Text mt={3} fontSize="sm" color="red.500">
                        {myTopicsError}
                      </Text>
                    )}
                  </Box>
                ) : (
                  <Box textAlign="center">
                    <VStack align="center" gap="0">
                      <Image
                        src={noTopicIllustration}
                        alt="로그인 필요 안내"
                        boxSize={{ base: '120px', md: '160px' }}
                        objectFit="contain"
                        mb="3"
                      />
                      <Text fontSize="md" color="gray.600" fontWeight="medium">
                        아직 로그인하지 않았어요
                      </Text>
                      <Text fontSize="sm" color="gray.500">
                        로그인하고 관심 TOPIC을 확인해보세요
                      </Text>
                      <Link to="/login" style={{ textDecoration: 'none' }}>
                        <Text
                          mt={3}
                          fontSize="sm"
                          color="brand.500"
                          fontWeight="semibold"
                        >
                          로그인하러 가기
                        </Text>
                      </Link>
                    </VStack>
                    {myTopicsError && (
                      <Text mt={3} fontSize="sm" color="red.500">
                        {myTopicsError}
                      </Text>
                    )}
                  </Box>
                )}
              </Box>

              <Box>
                <Text fontSize="xl" fontWeight="bold" mb="0" mt="4">
                  전체게시글
                </Text>
                <VStack align="stretch" gap="0">
                  {isPostsLoading ? (
                    <Center py={10}>
                      <Spinner size="md" color="orange.400" />
                    </Center>
                  ) : postsError ? (
                    <Text mt={3} fontSize="sm" color="red.500">
                      {postsError}
                    </Text>
                  ) : posts.length > 0 ? (
                    posts.map((post, index) => {
                      const isLast = index === posts.length - 1;

                      return (
                        <Box
                          key={post.id}
                          borderBottom={isLast ? 'none' : '1px solid'}
                          borderColor="gray.100"
                          py="2"
                        >
                          <PostListItem
                            nickname={post.username}
                            reliabilityScore={post.reliability_score}
                            title={post.title}
                            body={post.content}
                            likeCount={post.likes_count}
                            commentCount={post.comments_count}
                            profileImageUrl={
                              post.profile_image_url ?? undefined
                            }
                            createdAt={post.created_at}
                            thumbnailUrl={
                              post.attachments?.[0]?.file_url ?? undefined
                            }
                            topicName={
                              getTopicNameById(post.topic_name) ??
                              post.topic_name
                            }
                            announcementId={post.announcement_id ?? undefined}
                            announcementTitle={
                              post.announcement_title ?? undefined
                            }
                            announcementContent={
                              post.announcement_content ?? undefined
                            }
                            isLiked={post.is_liked}
                            onClick={() =>
                              navigate(`/community/posts/${post.id}`)
                            }
                          />
                        </Box>
                      );
                    })
                  ) : (
                    <Center py={10} color="gray.500">
                      {myTopicIds.length > 0
                        ? '관심 TOPIC 관련 게시글이 아직 없습니다.'
                        : '아직 게시글이 없습니다.'}
                    </Center>
                  )}
                </VStack>

                <Flex justify="center" mt="6">
                  <CommonPagination
                    count={postsMeta.total}
                    pageSize={postsMeta.page_size || PAGE_SIZE}
                    page={currentPage}
                    onPageChange={setCurrentPage}
                  />
                </Flex>
              </Box>
            </VStack>
          </Box>

          <Box
            w={{ base: 'full', lg: '320px' }}
            position={{ lg: 'sticky' }}
            top={{ lg: '100px' }}
            alignSelf={{ base: 'stretch', lg: 'flex-start' }}
          >
            <HotTopicCard
              topics={hotTopicItems}
              lastUpdatedLabel={hotTopicsUpdatedLabel}
            />
          </Box>
        </Flex>
      </VStack>
    </Box>
  );
};

export default CommunityListPage;

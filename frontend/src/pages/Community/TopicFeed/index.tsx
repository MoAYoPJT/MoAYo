import {
  Box,
  Center,
  Flex,
  HStack,
  Image,
  Spinner,
  Text,
  VStack,
  chakra,
  Menu,
  Icon,
  Avatar,
} from '@chakra-ui/react';
import { useEffect, useMemo, useState } from 'react';
import { Link, useNavigate, useParams } from 'react-router-dom';
import {
  getAllCommunityTopics,
  getMyCommunityTopics,
  syncMyCommunityTopics,
  type CommunityTopicResponse,
} from '@/api/communityTopics';
import {
  getCommunityPosts,
  type CommunityPostItem,
  type CommunityPostsMeta,
} from '@/api/communityPosts';
import { useHotTopicsStream } from '@/hooks/useHotTopicsStream';
import { getUserProfile } from '@/api/users';
import { getTopicIconByName, COMMUNITY_TOPICS } from '@/constants/topics';
import PostListItem from '@/components/features/community/PostListItem';
import BaseButton from '@/components/common/basebutton/BaseButton';
import HotTopicCard, {
  type HotTopicItem,
} from '@/components/features/community/HotTopicCard';
import CommonPagination from '@/components/common/pagination/Pagination';
import { FiChevronDown } from 'react-icons/fi';
import { useAuthStore } from '@/stores/authStore';

const SubscribeButton = chakra('button');
const SortMenuButton = chakra('button');

const PAGE_SIZE = 10;

const CommunityTopicFeedPage = () => {
  const { topicId } = useParams<{ topicId: string }>();
  const navigate = useNavigate();
  const authUser = useAuthStore((state) => state.user);
  const { topics: streamedHotTopics, lastUpdatedAt: hotTopicsUpdatedAt } =
    useHotTopicsStream();
  const [topic, setTopic] = useState<CommunityTopicResponse | null>(null);
  const [isLoading, setIsLoading] = useState(true);
  const [errorMessage, setErrorMessage] = useState<string | null>(null);
  const [isSubscribed, setIsSubscribed] = useState(true);
  const [initiallySubscribed, setInitiallySubscribed] = useState(false);
  const [myTopicIds, setMyTopicIds] = useState<number[]>([]);
  const [isUpdatingSubscription, setIsUpdatingSubscription] = useState(false);
  const [currentPage, setCurrentPage] = useState(1);
  const [sortOrder, setSortOrder] = useState<'latest' | 'popular'>('latest');
  const [posts, setPosts] = useState<CommunityPostItem[]>([]);
  const [postsMeta, setPostsMeta] = useState<CommunityPostsMeta>({
    page: 1,
    page_size: PAGE_SIZE,
    total: 0,
  });
  const [isPostsLoading, setIsPostsLoading] = useState(false);
  const [reliabilityScore, setReliabilityScore] = useState<number | null>(null);

  useEffect(() => {
    setCurrentPage(1);
  }, [topicId]);

  useEffect(() => {
    const fetchTopics = async () => {
      const numericId = Number(topicId);
      if (!topicId || Number.isNaN(numericId)) {
        setErrorMessage('잘못된 토픽 경로입니다.');
        setIsLoading(false);
        return;
      }

      try {
        setIsLoading(true);
        setErrorMessage(null);
        const [allTopics, myTopics] = await Promise.all([
          getAllCommunityTopics(),
          getMyCommunityTopics(),
        ]);

        const foundTopic =
          allTopics.find((item) => item.id === numericId) ?? null;

        if (!foundTopic) {
          setErrorMessage('해당 토픽을 찾을 수 없습니다.');
        }
        setTopic(foundTopic);

        const myIdsFromApi = myTopics.map((item) => item.id);
        setMyTopicIds(myIdsFromApi);
        const isUserSubscribed = myIdsFromApi.includes(numericId);
        setIsSubscribed(isUserSubscribed);
        setInitiallySubscribed(isUserSubscribed);
      } catch (error) {
        console.error('토픽 목록 조회 실패:', error);
        setErrorMessage(
          '토픽 정보를 불러오지 못했습니다. 잠시 후 다시 시도해주세요.'
        );
      } finally {
        setIsLoading(false);
      }
    };

    fetchTopics();
  }, [topicId]);

  useEffect(() => {
    if (!authUser) {
      setReliabilityScore(null);
      return;
    }

    const fetchUserReliability = async () => {
      try {
        const profile = await getUserProfile();
        setReliabilityScore(
          typeof profile.reliability_score === 'number'
            ? profile.reliability_score
            : null
        );
      } catch (error) {
        console.error('사용자 프로필 조회 실패:', error);
      }
    };

    fetchUserReliability();
  }, [authUser]);

  useEffect(() => {
    const fetchPosts = async () => {
      const numericId = Number(topicId);
      if (!topicId || Number.isNaN(numericId)) {
        setPosts([]);
        setPostsMeta({ page: 1, page_size: PAGE_SIZE, total: 0 });
        return;
      }

      try {
        setIsPostsLoading(true);
        const response = await getCommunityPosts({
          page: currentPage,
          page_size: PAGE_SIZE,
          topic_id: numericId,
        });
        setPosts(response.posts);
        setPostsMeta(response.meta);
      } catch (error) {
        console.error('게시글 목록 조회 실패:', error);
      } finally {
        setIsPostsLoading(false);
      }
    };

    fetchPosts();
  }, [topicId, currentPage]);

  const sortedPosts = useMemo(() => {
    if (sortOrder === 'popular') {
      return [...posts].sort((a, b) => b.likes_count - a.likes_count);
    }
    return [...posts].sort(
      (a, b) =>
        new Date(b.created_at).getTime() - new Date(a.created_at).getTime()
    );
  }, [posts, sortOrder]);

  const paginatedPosts = sortedPosts;

  const totalCount = postsMeta.total;

  const displayInterestCount = Math.max(
    0,
    topic
      ? topic.interest_count +
          (isSubscribed ? 1 : 0) -
          (initiallySubscribed ? 1 : 0)
      : 0
  );

  const hotTopicItems = useMemo<HotTopicItem[]>(() => {
    if (streamedHotTopics.length > 0) {
      return streamedHotTopics.slice(0, 5).map((topicItem) => ({
        id: topicItem.topic_id,
        name: topicItem.topic_name,
        rank: topicItem.rank,
      }));
    }
    return COMMUNITY_TOPICS.slice(0, 5).map((topicItem) => ({
      id: topicItem.id,
      name: topicItem.name,
    }));
  }, [streamedHotTopics]);

  const hotTopicsUpdatedLabel = useMemo(() => {
    if (!hotTopicsUpdatedAt) return null;
    const date = new Date(hotTopicsUpdatedAt);
    if (Number.isNaN(date.getTime())) return null;
    const hours = String(date.getHours()).padStart(2, '0');
    return `${hours}:00 기준`;
  }, [hotTopicsUpdatedAt]);

  const defaultCategoryId = useMemo(() => {
    if (!topic) return null;
    const matched = COMMUNITY_TOPICS.find((item) => item.name === topic.name);
    return matched?.id ?? null;
  }, [topic]);

  const clampedReliabilityScore = Math.min(
    Math.max(reliabilityScore ?? 0, 0),
    100
  );

  const reliabilityDisplay =
    reliabilityScore !== null && !Number.isNaN(reliabilityScore)
      ? reliabilityScore
      : null;

  const handleToggleSubscribe = async () => {
    if (!topicId) return;
    const numericId = Number(topicId);
    if (Number.isNaN(numericId)) return;

    const nextSubscribed = !isSubscribed;
    const updatedIds = nextSubscribed
      ? Array.from(new Set([...myTopicIds, numericId]))
      : myTopicIds.filter((id) => id !== numericId);

    try {
      setIsUpdatingSubscription(true);
      await syncMyCommunityTopics(updatedIds);
      setMyTopicIds(updatedIds);
      setIsSubscribed(nextSubscribed);
    } catch (error) {
      console.error('관심 토픽 동기화 실패:', error);
    } finally {
      setIsUpdatingSubscription(false);
    }
  };

  if (isLoading) {
    return (
      <Center minH="60vh">
        <Spinner size="lg" color="orange.400" />
      </Center>
    );
  }

  if (!topic || !topicId) {
    return (
      <Center minH="60vh">
        <VStack gap={4}>
          <Text color="gray.500" textAlign="center">
            {errorMessage ?? '해당 토픽을 찾을 수 없습니다.'}
          </Text>
          <BaseButton
            variant="primary"
            colorPalette="brand"
            onClick={() => navigate('/community')}
            w="auto"
          >
            커뮤니티로 돌아가기
          </BaseButton>
        </VStack>
      </Center>
    );
  }

  return (
    <Box px="pageX" py={{ base: 8, md: 10 }}>
      <Box maxW="6xl" mx="auto">
        <VStack align="stretch" gap={{ base: 6, md: 10 }}>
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
            <Text aria-hidden="true">&gt;</Text>
            <Text color="gray.600" fontWeight="medium">
              {topic.name}
            </Text>
          </Flex>

          <VStack align="stretch" gap={0} mx={{ base: '-pageX', md: '-pageX' }}>
            <Box px={{ base: 'pageX', md: 'pageX' }}>
              <Flex
                direction={{ base: 'column', md: 'row' }}
                align={{ base: 'flex-start', md: 'flex-end' }}
                justify="space-between"
                gap={6}
                bg="white"
                borderBottom="1px solid"
                borderColor="gray.100"
                borderRadius="2xl"
                px={{ base: 6, md: 0 }}
                pt={{ base: 4, md: 0 }}
                pb={{ base: 6, md: 8 }}
              >
                <HStack align="flex-end" gap={6}>
                  <Image
                    src={getTopicIconByName(topic.name)}
                    alt={topic.name}
                    w={{ base: '80px', md: '100px' }}
                    h={{ base: '80px', md: '100px' }}
                    objectFit="cover"
                    rounded="full"
                    bg="orange.400"
                  />
                  <VStack align="flex-start" gap={0}>
                    <Text
                      fontSize={{ base: '2xl', md: '3xl' }}
                      fontWeight="bold"
                    >
                      {topic.name}
                    </Text>
                    <Text color="gray.600">
                      관심 {displayInterestCount.toLocaleString()}명
                    </Text>
                  </VStack>
                </HStack>
                <SubscribeButton
                  type="button"
                  onClick={handleToggleSubscribe}
                  bg={isSubscribed ? 'gray.100' : 'brand.500'}
                  color={isSubscribed ? 'gray.600' : 'white'}
                  borderRadius="md"
                  px="4"
                  py="2"
                  alignSelf={{ base: 'flex-start', md: 'flex-end' }}
                  disabled={isUpdatingSubscription}
                  opacity={isUpdatingSubscription ? 0.6 : 1}
                  style={{
                    cursor: isUpdatingSubscription ? 'not-allowed' : 'pointer',
                  }}
                  _focus={{ outline: 'none' }}
                  _focusVisible={{ outline: 'none' }}
                  boxShadow="none"
                  border="none"
                >
                  {isSubscribed ? '관심 해제' : '관심 토픽 추가'}
                </SubscribeButton>
              </Flex>
            </Box>

            <Box px={{ base: 'pageX', md: 'pageX' }} mt={{ base: 6, md: 8 }}>
              <Flex
                direction={{ base: 'column', md: 'row' }}
                align="flex-start"
                gap={{ base: 6, md: 10 }}
              >
                <Box w={{ base: 'full', md: '320px' }} flexShrink={0}>
                  <Box
                    bg="white"
                    borderWidth="1px"
                    borderColor="gray.200"
                    borderRadius="xl"
                    p={{ base: 5, md: 6 }}
                    mb={6}
                  >
                    <HStack align="center" gap={4}>
                      <Avatar.Root size="lg" bg="gray.100">
                        <Avatar.Image
                          src={authUser?.profile_url ?? undefined}
                          alt={authUser?.username ?? '사용자'}
                        />
                        <Avatar.Fallback
                          name={authUser?.username ?? '사용자'}
                        />
                      </Avatar.Root>
                      <Flex direction="column" gap={0} flex="1">
                        <Text fontWeight="bold" color="gray.800">
                          {authUser?.username ?? '로그인 사용자'}
                        </Text>
                        <Text fontSize="sm" color="gray.500" mt={0}>
                          내 게시글 {postsMeta.total.toLocaleString()}개
                        </Text>
                      </Flex>
                    </HStack>
                    <Box mt={4} mb={4} h="1px" bg="gray.100" w="full" />
                    <Flex align="center" justify="space-between">
                      <Text
                        fontSize="lg"
                        fontWeight="semibold"
                        color="gray.600"
                      >
                        신선도
                      </Text>
                      <HStack gap={1} align="baseline">
                        <Text
                          fontSize="2xl"
                          fontWeight="semibold"
                          color="brand.500"
                        >
                          {reliabilityDisplay !== null
                            ? reliabilityDisplay
                            : '--'}
                        </Text>
                        <Text
                          fontSize="md"
                          color="gray.700"
                          fontWeight="semibold"
                        >
                          /100
                        </Text>
                      </HStack>
                    </Flex>
                    <Box mt={3} h="3" bg="gray.100" borderRadius="full">
                      <Box
                        h="full"
                        w={`${clampedReliabilityScore}%`}
                        bg="brand.500"
                        borderRadius="full"
                      />
                    </Box>
                  </Box>
                  <HotTopicCard
                    title="HOT TOPIC"
                    topics={hotTopicItems}
                    lastUpdatedLabel={hotTopicsUpdatedLabel}
                    onTopicClick={(hotTopic) =>
                      navigate(`/community/topics/${hotTopic.id}`)
                    }
                  />
                  <BaseButton
                    mt={6}
                    variant="primary"
                    colorPalette="brand"
                    onClick={() =>
                      navigate('/community/posts/new', {
                        state: {
                          categoryId: defaultCategoryId,
                          topicName: topic?.name ?? null,
                        },
                      })
                    }
                    w="full"
                    px={8}
                    py={3}
                    rounded="lg"
                  >
                    게시글 작성하기 +
                  </BaseButton>
                </Box>
                <Box flex="1" w="full">
                  <Flex align="center" justify="space-between" mb={3} gap={4}>
                    <Text fontSize="2xl" fontWeight="bold">
                      게시글
                    </Text>
                    <Menu.Root>
                      <Menu.Trigger asChild>
                        <SortMenuButton
                          type="button"
                          display="flex"
                          alignItems="center"
                          gap={1}
                          color="gray.600"
                          fontSize="sm"
                          fontWeight="normal"
                          px={2}
                          py={1}
                          bg="transparent"
                          border="none"
                          _hover={{ color: 'gray.800' }}
                          _focus={{ outline: 'none' }}
                          _focusVisible={{ outline: 'none' }}
                        >
                          {sortOrder === 'latest' ? '최신순' : '인기순'}
                          <Icon as={FiChevronDown} />
                        </SortMenuButton>
                      </Menu.Trigger>
                      <Menu.Positioner>
                        <Menu.Content>
                          <Menu.Item
                            value="latest"
                            onSelect={() => {
                              setSortOrder('latest');
                              setCurrentPage(1);
                            }}
                          >
                            최신순
                          </Menu.Item>
                          <Menu.Item
                            value="popular"
                            onSelect={() => {
                              setSortOrder('popular');
                              setCurrentPage(1);
                            }}
                          >
                            인기순
                          </Menu.Item>
                        </Menu.Content>
                      </Menu.Positioner>
                    </Menu.Root>
                  </Flex>
                  {isPostsLoading ? (
                    <Center py={20}>
                      <Spinner size="md" color="orange.400" />
                    </Center>
                  ) : paginatedPosts.length > 0 ? (
                    <>
                      {paginatedPosts.map((post) => (
                        <Box
                          key={post.id}
                          borderBottom="1px solid"
                          borderColor="gray.100"
                          py={3}
                        >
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
                            profileImageUrl={
                              post.profile_image_url ?? undefined
                            }
                            announcementId={post.announcement_id ?? undefined}
                            announcementTitle={
                              post.announcement_title ?? undefined
                            }
                            announcementContent={
                              post.announcement_content ?? undefined
                            }
                            paddingX={0}
                            paddingY={5}
                            isLiked={post.is_liked}
                          />
                        </Box>
                      ))}
                      <Box borderBottom="1px solid" borderColor="gray.100" />
                    </>
                  ) : (
                    <Center
                      py={12}
                      color="gray.500"
                      flexDirection="column"
                      gap={0}
                    >
                      <Text>앗! 아직 작성된 게시글이 없어요</Text>
                      <Text>첫 게시글을 작성해보세요</Text>
                    </Center>
                  )}
                  <Flex justify="center" mt={8} mb={12}>
                    <CommonPagination
                      count={totalCount}
                      pageSize={postsMeta.page_size || PAGE_SIZE}
                      page={currentPage}
                      onPageChange={setCurrentPage}
                    />
                  </Flex>
                </Box>
              </Flex>
            </Box>
          </VStack>
        </VStack>
      </Box>
    </Box>
  );
};

export default CommunityTopicFeedPage;

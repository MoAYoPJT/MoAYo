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

type TopicPostResponse = {
  id: number;
  topic_id: number;
  user_id: number;
  title: string;
  content: string;
  image_url: string | null;
  created_at: string;
  likes_count: number;
  comments_count: number;
  views_count: number;
  is_notice: boolean;
  is_edited: boolean;
  username: string;
  profile_image_url: string | null;
  topic_name: string;
  announcement_id: number | null;
  announcement_title: string | null;
  announcement_content: string | null;
};

type TopicPostsMeta = {
  page: number;
  page_size: number;
  total: number;
};

const PLACEHOLDER_IMAGES = [
  'https://images.unsplash.com/photo-1556761175-4b46a572b786?auto=format&fit=crop&w=600&q=80',
  'https://images.unsplash.com/photo-1522202176988-66273c2fd55f?auto=format&fit=crop&w=600&q=80',
  'https://images.unsplash.com/photo-1521737604893-d14cc237f11d?auto=format&fit=crop&w=600&q=80',
  'https://images.unsplash.com/photo-1524995997946-a1c2e315a42f?auto=format&fit=crop&w=600&q=80',
];

const MOCK_TOPIC_POSTS_RESPONSE: {
  posts: TopicPostResponse[];
  meta: TopicPostsMeta;
} = (() => {
  const posts: TopicPostResponse[] = Array.from({ length: 32 }).map(
    (_, idx) => {
      const hasAnnouncement = idx % 5 === 0;
      return {
        id: idx + 1,
        topic_id: 1,
        user_id: (idx % 7) + 1,
        title: `취업 준비 꿀팁 모음 ${idx + 1}`,
        content:
          '취업 준비를 하면서 도움 됐던 사이트와 스터디 자료를 공유합니다. 필기 합격 전략과 면접 준비 노하우까지 정리해봤어요!',
        image_url: PLACEHOLDER_IMAGES[idx % PLACEHOLDER_IMAGES.length],
        created_at: new Date(
          2025,
          10,
          14 - (idx % 6),
          9 + (idx % 4)
        ).toISOString(),
        likes_count: 5 + (idx % 11),
        comments_count: 1 + (idx % 5),
        views_count: 120 + idx * 3,
        is_notice: idx === 0,
        is_edited: idx % 4 === 0,
        username: idx % 2 === 0 ? '취업마스터' : '취준러안냥',
        profile_image_url: null,
        topic_name: '취업준비생',
        announcement_id: hasAnnouncement ? idx + 100 : null,
        announcement_title: hasAnnouncement
          ? '2025 졸업생 취업 설명회 안내'
          : null,
        announcement_content: hasAnnouncement
          ? '서울 일자리 카페에서 진행되는 취업 설명회와 모의면접 이벤트가 열립니다. 사전 신청은 필수예요!'
          : null,
      };
    }
  );

  return {
    posts,
    meta: {
      page: 1,
      page_size: 8,
      total: posts.length,
    },
  };
})();

const PAGE_SIZE = MOCK_TOPIC_POSTS_RESPONSE.meta.page_size;

const CommunityTopicFeedPage = () => {
  const { topicId } = useParams<{ topicId: string }>();
  const navigate = useNavigate();
  const authUser = useAuthStore((state) => state.user);
  const [topic, setTopic] = useState<CommunityTopicResponse | null>(null);
  const [isLoading, setIsLoading] = useState(true);
  const [errorMessage, setErrorMessage] = useState<string | null>(null);
  const [isSubscribed, setIsSubscribed] = useState(true);
  const [initiallySubscribed, setInitiallySubscribed] = useState(false);
  const [myTopicIds, setMyTopicIds] = useState<number[]>([]);
  const [isUpdatingSubscription, setIsUpdatingSubscription] = useState(false);
  const [currentPage, setCurrentPage] = useState(1);
  const [sortOrder, setSortOrder] = useState<'latest' | 'popular'>('latest');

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

  const mockPosts = useMemo<TopicPostResponse[]>(() => {
    if (!topic) return [];
    return MOCK_TOPIC_POSTS_RESPONSE.posts.map((post) => ({
      ...post,
      topic_name: topic.name,
    }));
  }, [topic]);

  const sortedPosts = useMemo(() => {
    if (sortOrder === 'popular') {
      return [...mockPosts].sort((a, b) => b.likes_count - a.likes_count);
    }
    return [...mockPosts].sort(
      (a, b) =>
        new Date(b.created_at).getTime() - new Date(a.created_at).getTime()
    );
  }, [mockPosts, sortOrder]);

  const paginatedPosts = useMemo(() => {
    const start = (currentPage - 1) * PAGE_SIZE;
    return sortedPosts.slice(start, start + PAGE_SIZE);
  }, [currentPage, sortedPosts]);

  const totalCount = sortedPosts.length;

  const displayInterestCount = Math.max(
    0,
    topic
      ? topic.interest_count +
          (isSubscribed ? 1 : 0) -
          (initiallySubscribed ? 1 : 0)
      : 0
  );

  const hotTopicItems = useMemo<HotTopicItem[]>(
    () =>
      COMMUNITY_TOPICS.slice(0, 5).map((topicItem) => ({
        id: topicItem.id,
        name: topicItem.name,
      })),
    []
  );

  const defaultCategoryId = useMemo(() => {
    if (!topic) return null;
    const matched = COMMUNITY_TOPICS.find((item) => item.name === topic.name);
    return matched?.id ?? null;
  }, [topic]);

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
                          내 게시글 {sortedPosts.length.toLocaleString()}개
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
                          50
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
                        w="50%"
                        bg="brand.500"
                        borderRadius="full"
                      />
                    </Box>
                  </Box>
                  <HotTopicCard
                    title="HOT TOPIC"
                    topics={hotTopicItems}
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
                  <Flex align="center" justify="space-between" mb={0} gap={4}>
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
                        thumbnailUrl={post.image_url ?? undefined}
                        profileImageUrl={post.profile_image_url ?? undefined}
                        announcementId={post.announcement_id ?? undefined}
                        announcementTitle={post.announcement_title ?? undefined}
                        announcementContent={
                          post.announcement_content ?? undefined
                        }
                        paddingX={0}
                        paddingY={5}
                      />
                    </Box>
                  ))}
                  <Box borderBottom="1px solid" borderColor="gray.100" />
                  <Flex justify="center" mt={8} mb={12}>
                    <CommonPagination
                      count={totalCount}
                      pageSize={PAGE_SIZE}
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

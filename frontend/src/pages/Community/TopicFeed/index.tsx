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
  Avatar,
  IconButton,
  Icon,
  Dialog,
  Portal,
} from '@chakra-ui/react';
import { useEffect, useMemo, useState, useCallback } from 'react';
import { Link, useNavigate, useParams, Outlet } from 'react-router-dom';
import {
  getAllCommunityTopics,
  getMyCommunityTopics,
  syncMyCommunityTopics,
  type CommunityTopicResponse,
} from '@/api/communityTopics';
import { type CommunityPostsMeta, getMyPosts } from '@/api/communityPosts';
import { useHotTopicsStream } from '@/hooks/useHotTopicsStream';
import { getUserProfile } from '@/api/users';
import {
  getTopicIconById,
  COMMUNITY_TOPICS,
  getTopicNameById,
} from '@/constants/topics';
import BaseButton from '@/components/common/basebutton/BaseButton';
import HotTopicCard, {
  type HotTopicItem,
} from '@/components/features/community/HotTopicCard';
import { useAuthStore } from '@/stores/authStore';
import carrot1 from '@/assets/imgs/carrot/carrot1.png';
import carrot2 from '@/assets/imgs/carrot/carrot2.png';
import carrot3 from '@/assets/imgs/carrot/carrot3.png';
import carrot4 from '@/assets/imgs/carrot/carrot4.png';
import carrot5 from '@/assets/imgs/carrot/carrot5.png';
import carrot6 from '@/assets/imgs/carrot/carrot6.png';
import { Info } from 'lucide-react';
import { LuX, LuChevronRight } from 'react-icons/lu';

const SubscribeButton = chakra('button');

export type TopicFeedOutletContext = {
  topic: CommunityTopicResponse;
  topicId: number;
  onPostsMetaUpdate: (meta: CommunityPostsMeta) => void;
};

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
  const [postsMetaSummary, setPostsMetaSummary] =
    useState<CommunityPostsMeta | null>(null);
  const [reliabilityScore, setReliabilityScore] = useState<number | null>(null);
  const [isReliabilityModalOpen, setIsReliabilityModalOpen] = useState(false);
  const [myPostsTotal, setMyPostsTotal] = useState<number | null>(null);
  const handlePostsMetaUpdate = useCallback((meta: CommunityPostsMeta) => {
    setPostsMetaSummary(meta);
  }, []);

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

  // 현재 토픽에 해당하는 '내 게시글' 개수 로드 (프론트 계산)
  useEffect(() => {
    const loadMyPostsCountByTopic = async () => {
      if (!topic?.id) {
        setMyPostsTotal(0);
        return;
      }
      try {
        // 첫 페이지로 총 개수와 페이지 크기 확인
        let page = 1;
        const first = await getMyPosts({ page, page_size: 50 });
        const total = first.meta.total;
        const pageSize = first.meta.page_size || 50;
        let count = first.posts.filter((p) => p.topic_id === topic.id).length;
        // 남은 페이지 조회하며 누적
        const totalPages = Math.max(1, Math.ceil(total / pageSize));
        while (page < totalPages) {
          page += 1;
          const res = await getMyPosts({ page, page_size: 50 });
          count += res.posts.filter((p) => p.topic_id === topic.id).length;
        }
        setMyPostsTotal(count);
      } catch (e) {
        console.warn('내 게시글 개수(토픽별) 조회 실패:', e);
        setMyPostsTotal(0);
      }
    };
    loadMyPostsCountByTopic();
  }, [topic?.id]);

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
        name: getTopicNameById(topicItem.topic_name) ?? topicItem.topic_name,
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

  const carrotImageSrc =
    reliabilityScore !== null && !Number.isNaN(reliabilityScore)
      ? reliabilityScore >= 96
        ? carrot6
        : reliabilityScore >= 81
        ? carrot5
        : reliabilityScore >= 61
        ? carrot4
        : reliabilityScore >= 41
        ? carrot3
        : reliabilityScore >= 21
        ? carrot2
        : carrot1
      : undefined;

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
            <Link
              to={`/community/topics/${topicId}`}
              style={{ textDecoration: 'none' }}
            >
              <Text color="gray.600" fontWeight="medium">
                {getTopicNameById(topic.name) ?? topic.name}
              </Text>
            </Link>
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
                    src={topic ? getTopicIconById(topic.id) : ''}
                    alt={topic?.name ?? ''}
                    w={{ base: '80px', md: '100px' }}
                    h={{ base: '80px', md: '100px' }}
                    objectFit="cover"
                    rounded="full"
                    bg="orange.400"
                  />
                  <VStack align="flex-start" gap={0}>
                    <Link
                      to={`/community/topics/${topicId}`}
                      style={{ textDecoration: 'none' }}
                    >
                      <Text
                        fontSize={{ base: '2xl', md: '3xl' }}
                        fontWeight="bold"
                      >
                        {getTopicNameById(topic.name) ?? topic.name}
                      </Text>
                    </Link>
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
                        <HStack align="center" gap={0}>
                          <Text fontWeight="bold" color="gray.800">
                            {authUser?.username ?? '로그인 사용자'}
                          </Text>
                          {carrotImageSrc ? (
                            <Image
                              src={carrotImageSrc}
                              alt="신선도 뱃지"
                              boxSize="24px"
                              objectFit="contain"
                            />
                          ) : null}
                        </HStack>
                        <Link
                          to={`/community/topics/${topicId}/my-posts`}
                          style={{ textDecoration: 'none' }}
                        >
                          <Text
                            fontSize="sm"
                            color="gray.500"
                            mt={0}
                            cursor="pointer"
                          >
                            내 게시글{' '}
                            {(
                              myPostsTotal ??
                              postsMetaSummary?.total ??
                              0
                            ).toLocaleString()}
                            개
                          </Text>
                        </Link>
                      </Flex>
                    </HStack>
                    <Box mt={4} mb={4} h="1px" bg="gray.100" w="full" />
                    <Flex align="center" justify="space-between">
                      <HStack align="center" gap={0}>
                        <Text
                          fontSize="lg"
                          fontWeight="semibold"
                          color="gray.600"
                        >
                          신선도
                        </Text>
                        <IconButton
                          variant="ghost"
                          size="sm"
                          aria-label="신선도 정보"
                          onClick={() => setIsReliabilityModalOpen(true)}
                          colorPalette="gray"
                          cursor="pointer"
                          bg="transparent"
                          _hover={{ bg: 'transparent', opacity: 0.7 }}
                        >
                          <Icon as={Info} boxSize={4} color="gray.400" />
                        </IconButton>
                      </HStack>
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
                          topicId: topic?.id ?? null,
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
                  {topic ? (
                    <Outlet
                      context={{
                        topic,
                        topicId: topic.id,
                        onPostsMetaUpdate: handlePostsMetaUpdate,
                      }}
                    />
                  ) : null}
                </Box>
              </Flex>
            </Box>
          </VStack>
        </VStack>
      </Box>

      {/* 신선도 설명 모달 */}
      <Dialog.Root
        open={isReliabilityModalOpen}
        onOpenChange={(details) => setIsReliabilityModalOpen(details.open)}
        placement="center"
        size="lg"
      >
        <Portal>
          <Dialog.Backdrop />
          <Dialog.Positioner>
            <Dialog.Content p={0} borderRadius="xl" overflow="hidden">
              <VStack align="stretch" gap={0}>
                {/* 오렌지색 헤더 */}
                <Box bg="brand.500" p={8} color="white" position="relative">
                  <Dialog.CloseTrigger asChild>
                    <IconButton
                      variant="ghost"
                      aria-label="닫기"
                      position="absolute"
                      top={4}
                      right={4}
                      color="white"
                      bg="transparent"
                      _hover={{ bg: 'transparent', opacity: 0.7 }}
                    >
                      <Icon as={LuX} boxSize={5} />
                    </IconButton>
                  </Dialog.CloseTrigger>
                  <Text fontSize="2xl" fontWeight="bold" mb={5}>
                    신선도
                  </Text>
                  <Box w="20px" h="0.5px" bg="white" mb={4} />
                  <Text fontSize="sm" lineHeight="1.6">
                    신선도는 유저가 얼마나 유용한 정보를 나누고, 이웃과 활발히
                    소통하는가를 보여주는 지표예요.
                    <br />
                    활동을 통해 신선도를 올려 당근을 진화시켜 보세요
                  </Text>
                </Box>

                {/* 당근 진화 단계 */}
                <Box p={8} bg="white">
                  <HStack
                    align="center"
                    justify="center"
                    gap={2}
                    flexWrap="wrap"
                    w="full"
                  >
                    <VStack align="center" gap={2} flex="0 0 auto">
                      <Image
                        src={carrot1}
                        alt="못먹는 당근"
                        w="60px"
                        h="60px"
                        objectFit="contain"
                      />
                      <Text
                        fontSize="sm"
                        fontWeight="medium"
                        textAlign="center"
                        color="gray.700"
                      >
                        못먹는 당근
                      </Text>
                    </VStack>
                    <Icon as={LuChevronRight} boxSize={5} color="gray.400" />
                    <VStack align="center" gap={2} flex="0 0 auto">
                      <Image
                        src={carrot2}
                        alt="흙묻은 당근"
                        w="60px"
                        h="60px"
                        objectFit="contain"
                      />
                      <Text
                        fontSize="sm"
                        fontWeight="medium"
                        textAlign="center"
                        color="brown.600"
                      >
                        흙묻은 당근
                      </Text>
                    </VStack>
                    <Icon as={LuChevronRight} boxSize={5} color="gray.400" />
                    <VStack align="center" gap={2} flex="0 0 auto">
                      <Image
                        src={carrot3}
                        alt="세척 당근"
                        w="60px"
                        h="60px"
                        objectFit="contain"
                      />
                      <Text
                        fontSize="sm"
                        fontWeight="medium"
                        textAlign="center"
                        color="orange.400"
                      >
                        세척 당근
                      </Text>
                    </VStack>
                    <Icon as={LuChevronRight} boxSize={5} color="gray.400" />
                    <VStack align="center" gap={2} flex="0 0 auto">
                      <Image
                        src={carrot4}
                        alt="유기농 당근"
                        w="60px"
                        h="60px"
                        objectFit="contain"
                      />
                      <Text
                        fontSize="sm"
                        fontWeight="medium"
                        textAlign="center"
                        color="orange.500"
                      >
                        유기농 당근
                      </Text>
                    </VStack>
                    <Icon as={LuChevronRight} boxSize={5} color="gray.400" />
                    <VStack align="center" gap={2} flex="0 0 auto">
                      <Image
                        src={carrot5}
                        alt="황금 당근"
                        w="60px"
                        h="60px"
                        objectFit="contain"
                      />
                      <Text
                        fontSize="sm"
                        fontWeight="medium"
                        textAlign="center"
                        color="yellow.500"
                      >
                        황금 당근
                      </Text>
                    </VStack>
                    <Icon as={LuChevronRight} boxSize={5} color="gray.400" />
                    <VStack align="center" gap={2} flex="0 0 auto">
                      <Image
                        src={carrot6}
                        alt="유니콘 당근"
                        w="60px"
                        h="60px"
                        objectFit="contain"
                      />
                      <Text
                        fontSize="sm"
                        fontWeight="medium"
                        textAlign="center"
                        color="cyan.500"
                      >
                        유니콘 당근
                      </Text>
                    </VStack>
                  </HStack>
                </Box>
              </VStack>
            </Dialog.Content>
          </Dialog.Positioner>
        </Portal>
      </Dialog.Root>
    </Box>
  );
};

export default CommunityTopicFeedPage;

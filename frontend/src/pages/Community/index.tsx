import {
  Box,
  Flex,
  Image,
  Text,
  VStack,
  Spinner,
  Center,
  Separator,
} from '@chakra-ui/react';
import { Link, useNavigate } from 'react-router-dom';
import { useEffect, useMemo, useState } from 'react';
import PostListItem from '@/components/features/community/PostListItem';
import CommonPagination from '@/components/common/pagination/Pagination';
import HotTopicCard, {
  type HotTopicItem,
} from '@/components/features/community/HotTopicCard';
import MyTopicList from '@/components/features/community/MyTopicList';
import noTopicIllustration from '@/assets/imgs/no-topic.webp';
import { COMMUNITY_TOPICS, getTopicNameById } from '@/constants/topics';
import {
  getMyCommunityTopics,
  type CommunityTopicResponse,
} from '@/api/communityTopics';
import { useAuthStore } from '@/stores/authStore';
import {
  searchCommunityPosts,
  type CommunityPostItem,
  type CommunityPostsMeta,
} from '@/api/communityPosts';
import { useHotTopicsStream } from '@/hooks/useHotTopicsStream';
import SearchFilterBar from '@/components/common/searchfilter/SearchFilterBar';
import Dropdown, {
  type DropdownOption,
} from '@/components/common/dropdown/Dropdown';
import { likePost, unlikePost, getPostDetail } from '@/api/community';
import { toaster } from '@/components/ui/toaster';

const PAGE_SIZE = 10;

// 정렬 옵션
const SORT_OPTIONS: DropdownOption[] = [
  { label: '최신순', value: 'recent' },
  { label: '조회수순', value: 'views' },
  { label: '좋아요순', value: 'likes' },
  { label: '댓글수순', value: 'comments' },
] as const;

// 검색 타입 옵션
const SEARCH_TYPE_OPTIONS: DropdownOption[] = [
  { label: '제목+본문', value: 'title_content' },
  { label: '제목', value: 'title' },
  { label: '본문', value: 'content' },
] as const;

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
  const [searchKeyword, setSearchKeyword] = useState('');
  const [submittedSearchKeyword, setSubmittedSearchKeyword] = useState('');
  const [searchType, setSearchType] = useState<
    'title' | 'content' | 'title_content'
  >('title_content');
  const [sortBy, setSortBy] = useState<
    'recent' | 'views' | 'likes' | 'comments'
  >('recent');
  const [isLikeLoading, setIsLikeLoading] = useState<number | null>(null);

  const handleLikeClick = async (postId: number, currentIsLiked: boolean) => {
    if (isLikeLoading === postId) return;

    // 로그인 체크
    if (!authUser) {
      toaster.create({
        title: '로그인이 필요합니다',
        description: '좋아요 기능을 사용하려면 로그인해주세요.',
        type: 'warning',
        meta: { closable: true },
      });
      return;
    }

    try {
      setIsLikeLoading(postId);

      // 먼저 서버에서 최신 상태 확인
      const serverPost = await getPostDetail(postId);
      const serverIsLiked = serverPost.is_liked;

      // 서버 상태와 클라이언트 상태가 다르면 서버 상태로 동기화
      if (serverIsLiked !== currentIsLiked) {
        setPosts((prevPosts) =>
          prevPosts.map((post) =>
            post.id === postId
              ? {
                  ...post,
                  is_liked: serverPost.is_liked,
                  likes_count: serverPost.likes_count,
                }
              : post
          )
        );
        // 서버 상태에 따라 올바른 액션 수행
        if (serverIsLiked) {
          await unlikePost(postId);
        } else {
          await likePost(postId);
        }
      } else {
        // 상태가 일치하면 클라이언트 상태에 따라 액션 수행
        if (currentIsLiked) {
          await unlikePost(postId);
        } else {
          await likePost(postId);
        }
      }

      // 좋아요 성공 후 서버에서 최신 상태 조회하여 동기화
      const updatedPost = await getPostDetail(postId);
      setPosts((prevPosts) =>
        prevPosts.map((post) =>
          post.id === postId
            ? {
                ...post,
                is_liked: updatedPost.is_liked,
                likes_count: updatedPost.likes_count,
              }
            : post
        )
      );
    } catch (error) {
      console.error('좋아요 처리 실패:', error);

      // 에러 발생 시 서버 상태를 조회하여 동기화
      try {
        const updatedPost = await getPostDetail(postId);
        setPosts((prevPosts) =>
          prevPosts.map((post) =>
            post.id === postId
              ? {
                  ...post,
                  is_liked: updatedPost.is_liked,
                  likes_count: updatedPost.likes_count,
                }
              : post
          )
        );
      } catch (syncError) {
        console.error('상태 동기화 실패:', syncError);
      }

      // 사용자에게 피드백 제공
      const errorMessage = '좋아요 처리에 실패했습니다. 다시 시도해주세요.';
      console.warn(errorMessage);
    } finally {
      setIsLikeLoading(null);
    }
  };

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
        // 로그인 상태가 아니면 에러 메시지 설정하지 않음
        if (!authUser) {
          setMyTopics([]);
          setMyTopicsError(null);
          return;
        }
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

        // 선택한 토픽이 없을 때: 모든 게시글에서 검색/조회
        if (myTopicIds.length === 0) {
          const response = await searchCommunityPosts({
            find: submittedSearchKeyword.trim() || '',
            page: currentPage,
            page_size: PAGE_SIZE,
            sort_by: sortBy,
            search_type: searchType,
          });
          setPosts(response.posts);
          setPostsMeta(response.meta);

          // 로그인한 사용자가 있으면 각 게시글의 is_liked 상태를 서버에서 확인하여 동기화
          if (authUser) {
            const syncPromises = response.posts.map(async (post) => {
              try {
                const serverPost = await getPostDetail(post.id);
                return {
                  id: post.id,
                  is_liked: serverPost.is_liked,
                  likes_count: serverPost.likes_count,
                };
              } catch (error) {
                console.warn(`게시글 ${post.id} 상태 동기화 실패:`, error);
                return null;
              }
            });

            const syncResults = await Promise.all(syncPromises);
            setPosts((prevPosts) =>
              prevPosts.map((post) => {
                const syncResult = syncResults.find(
                  (r) => r && r.id === post.id
                );
                return syncResult
                  ? {
                      ...post,
                      is_liked: syncResult.is_liked,
                      likes_count: syncResult.likes_count,
                    }
                  : post;
              })
            );
          }
          return;
        }

        // 선택한 토픽이 있을 때: 선택한 토픽 내에서만 검색/조회
        // 각 토픽별로 검색 API 호출 (검색어가 있으면 검색, 없으면 조회)
        const pageSizePerTopic = PAGE_SIZE * currentPage;
        const responses = await Promise.all(
          myTopicIds.map((topicId) =>
            searchCommunityPosts({
              find: submittedSearchKeyword.trim() || '',
              page: 1,
              page_size: pageSizePerTopic,
              topic_id: topicId,
              sort_by: sortBy,
              search_type: searchType,
            })
          )
        );

        // 모든 토픽의 결과를 합치기
        const mergedPosts = responses.flatMap((res) => res.posts);

        // 정렬 (서버에서 이미 정렬되었지만, 여러 토픽 결과를 합쳤으므로 다시 정렬)
        let sortedPosts = mergedPosts;
        if (sortBy === 'recent') {
          sortedPosts = mergedPosts.sort(
            (a, b) =>
              new Date(b.created_at).getTime() -
              new Date(a.created_at).getTime()
          );
        } else if (sortBy === 'views') {
          sortedPosts = mergedPosts.sort(
            (a, b) => b.views_count - a.views_count
          );
        } else if (sortBy === 'likes') {
          sortedPosts = mergedPosts.sort(
            (a, b) => b.likes_count - a.likes_count
          );
        } else if (sortBy === 'comments') {
          sortedPosts = mergedPosts.sort(
            (a, b) => b.comments_count - a.comments_count
          );
        }

        // 페이지네이션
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

        // 로그인한 사용자가 있으면 각 게시글의 is_liked 상태를 서버에서 확인하여 동기화
        if (authUser) {
          const syncPromises = paginated.map(async (post) => {
            try {
              const serverPost = await getPostDetail(post.id);
              return {
                id: post.id,
                is_liked: serverPost.is_liked,
                likes_count: serverPost.likes_count,
              };
            } catch (error) {
              console.warn(`게시글 ${post.id} 상태 동기화 실패:`, error);
              return null;
            }
          });

          const syncResults = await Promise.all(syncPromises);
          setPosts((prevPosts) =>
            prevPosts.map((post) => {
              const syncResult = syncResults.find((r) => r && r.id === post.id);
              return syncResult
                ? {
                    ...post,
                    is_liked: syncResult.is_liked,
                    likes_count: syncResult.likes_count,
                  }
                : post;
            })
          );
        }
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
  }, [
    currentPage,
    myTopicIds,
    isMyTopicsLoading,
    submittedSearchKeyword,
    searchType,
    sortBy,
    authUser,
  ]);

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
                  {authUser && (
                    <Link
                      to="/community/topics"
                      style={{ textDecoration: 'none' }}
                    >
                      <Text fontSize="sm" color="gray.300" fontWeight="medium">
                        변경하기
                      </Text>
                    </Link>
                  )}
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
                        rounded="full"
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
                        rounded="full"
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
                <Flex
                  align="flex-end"
                  justify="space-between"
                  gap={4}
                  mb="4"
                  mt="4"
                  direction={{ base: 'column', md: 'row' }}
                  wrap="wrap"
                >
                  <Box flex="1" minW="0">
                    <SearchFilterBar
                      keyword={searchKeyword}
                      onKeywordChange={setSearchKeyword}
                      onSearch={(keyword) => {
                        setSubmittedSearchKeyword(keyword);
                        setCurrentPage(1);
                      }}
                      searchPlaceholder="게시글 제목, 내용으로 검색"
                      searchTypeOptions={SEARCH_TYPE_OPTIONS}
                      searchType={searchType}
                      searchTypeWidth={{ base: '40%', md: '240px' }}
                      onSearchTypeChange={(newSearchType) => {
                        setSearchType(
                          (newSearchType as
                            | 'title'
                            | 'content'
                            | 'title_content') ?? 'title_content'
                        );
                        setCurrentPage(1);
                      }}
                    />
                  </Box>
                  <Box w={{ base: '100%', md: '100px' }} flexShrink={0}>
                    <Dropdown
                      options={SORT_OPTIONS}
                      size="sm"
                      value={sortBy ? [sortBy] : []}
                      onValueChange={(details) => {
                        setSortBy(
                          (details.value[0] as
                            | 'recent'
                            | 'views'
                            | 'likes'
                            | 'comments') ?? 'recent'
                        );
                        setCurrentPage(1);
                      }}
                      fullWidth
                      controlProps={{
                        h: '36px',
                        bg: 'white',
                        color: 'gray.400',
                        fontWeight: 'normal',
                        indicatorColor: 'gray.400',
                        indicatorGap: '0',
                      }}
                    />
                  </Box>
                </Flex>
                <Separator mb="4" />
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
                            announcementSummary={
                              post.announcement_summary ?? undefined
                            }
                            isLiked={Boolean(post.is_liked)}
                            isLikeDisabled={isLikeLoading === post.id}
                            onLikeClick={() => {
                              handleLikeClick(post.id, post.is_liked);
                            }}
                            onClick={() =>
                              navigate(`/community/posts/${post.id}`)
                            }
                          />
                        </Box>
                      );
                    })
                  ) : (
                    <Center py={10} color="gray.500">
                      {submittedSearchKeyword
                        ? `'${submittedSearchKeyword}'에 대한 검색 결과가 없습니다.`
                        : myTopicIds.length > 0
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

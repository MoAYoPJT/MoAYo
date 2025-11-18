import { useEffect, useState } from 'react';
import { Box, Center, Flex, Separator, Spinner, Text } from '@chakra-ui/react';
import { useNavigate, useOutletContext, useLocation } from 'react-router-dom';
import PostListItem from '@/components/features/community/PostListItem';
import CommonPagination from '@/components/common/pagination/Pagination';
import {
  getMyPosts,
  searchCommunityPosts,
  type CommunityPostItem,
  type CommunityPostsMeta,
} from '@/api/communityPosts';
import { type TopicFeedOutletContext } from './index';
import SearchFilterBar from '@/components/common/searchfilter/SearchFilterBar';
import type { DropdownOption } from '@/components/common/dropdown/Dropdown';
import Dropdown from '@/components/common/dropdown/Dropdown';

const PAGE_SIZE = 10;

// 검색 타입 옵션
const SEARCH_TYPE_OPTIONS: DropdownOption[] = [
  { label: '제목+본문', value: 'title_content' },
  { label: '제목', value: 'title' },
  { label: '본문', value: 'content' },
] as const;

const TopicPostsList = () => {
  const navigate = useNavigate();
  const location = useLocation();
  const { topicId, onPostsMetaUpdate } =
    useOutletContext<TopicFeedOutletContext>();

  // 현재 경로가 /my-posts인지 확인
  const showMyPosts = location.pathname.includes('/my-posts');

  const [currentPage, setCurrentPage] = useState(1);
  const [posts, setPosts] = useState<CommunityPostItem[]>([]);
  const [postsMeta, setPostsMeta] = useState<CommunityPostsMeta>({
    page: 1,
    page_size: PAGE_SIZE,
    total: 0,
  });
  const [isPostsLoading, setIsPostsLoading] = useState(false);
  const [searchKeyword, setSearchKeyword] = useState('');
  const [submittedSearchKeyword, setSubmittedSearchKeyword] = useState('');
  const [searchType, setSearchType] = useState<
    'title' | 'content' | 'title_content'
  >('title_content');
  const [sortBy, setSortBy] = useState<
    'recent' | 'views' | 'likes' | 'comments'
  >('recent');

  useEffect(() => {
    setCurrentPage(1);
  }, [topicId, showMyPosts]);

  useEffect(() => {
    const fetchPosts = async () => {
      try {
        setIsPostsLoading(true);
        let response;

        if (showMyPosts) {
          // 내 모든 게시글을 페이지네이션으로 모아 현재 토픽 기준으로 필터
          const collected: CommunityPostItem[] = [];
          let page = 1;
          let total = 0;
          let pageSize = PAGE_SIZE;
          // 첫 페이지 요청
          let res = await getMyPosts({ page, page_size: 50 });
          collected.push(...res.posts);
          total = res.meta.total;
          pageSize = res.meta.page_size || 50;
          // 추가 페이지 반복 요청
          const totalPages = Math.max(1, Math.ceil(total / pageSize));
          while (page < totalPages) {
            page += 1;
            res = await getMyPosts({ page, page_size: 50 });
            collected.push(...res.posts);
          }
          // 토픽 기준 필터링
          const filtered = topicId
            ? collected.filter((p) => p.topic_id === Number(topicId))
            : collected;
          // 클라이언트 페이지네이션 계산
          const startIndex = (currentPage - 1) * PAGE_SIZE;
          const endIndex = startIndex + PAGE_SIZE;
          const paged = filtered.slice(startIndex, endIndex);

          setPosts(paged);
          const newMeta: CommunityPostsMeta = {
            page: currentPage,
            page_size: PAGE_SIZE,
            total: filtered.length,
          };
          setPostsMeta(newMeta);
          onPostsMetaUpdate(newMeta);
          return;
        } else {
          // 토픽별 게시글 조회
          if (!topicId) return;

          // 정렬 기능을 사용하기 위해 검색 API 사용 (검색어가 없어도 빈 문자열로 검색 가능)
          response = await searchCommunityPosts({
            find: submittedSearchKeyword.trim() || '',
            page: currentPage,
            page_size: PAGE_SIZE,
            topic_id: Number(topicId),
            sort_by: sortBy,
            search_type: searchType,
          });
        }

        setPosts(response.posts);
        setPostsMeta(response.meta);
        onPostsMetaUpdate(response.meta);
      } catch (error) {
        console.error('게시글 목록 조회 실패:', error);
      } finally {
        setIsPostsLoading(false);
      }
    };

    fetchPosts();
  }, [
    topicId,
    currentPage,
    onPostsMetaUpdate,
    showMyPosts,
    submittedSearchKeyword,
    searchType,
    sortBy,
  ]);

  // 서버에서 이미 정렬된 결과를 받으므로 클라이언트 정렬 불필요
  const sortedPosts = posts;

  const totalCount = postsMeta.total;

  // 정렬 옵션
  const sortOptions: DropdownOption[] = [
    { label: '최신순', value: 'recent' },
    { label: '조회수순', value: 'views' },
    { label: '좋아요순', value: 'likes' },
    { label: '댓글수순', value: 'comments' },
  ];

  return (
    <Box>
      {/* 검색창 */}
      <Box mb={10} bg="gray.50" p={4} borderRadius="md">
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
              (newSearchType as 'title' | 'content' | 'title_content') ??
                'title_content'
            );
            setCurrentPage(1);
          }}
        />
      </Box>

      <Flex align="center" justify="space-between" mb={3} gap={4}>
        <Text fontSize="2xl" fontWeight="bold">
          {showMyPosts ? '내 게시글' : '게시글'}
        </Text>
        <Box w="100px">
          <Dropdown
            options={sortOptions}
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
      <Separator mb={3} />

      {isPostsLoading ? (
        <Center py={20}>
          <Spinner size="md" color="orange.400" />
        </Center>
      ) : sortedPosts.length > 0 ? (
        <>
          {sortedPosts.map((post) => (
            <Box
              key={post.id}
              borderBottom="1px solid"
              borderColor="gray.100"
              py={3}
            >
              <PostListItem
                nickname={post.username}
                reliabilityScore={post.reliability_score}
                title={post.title}
                body={post.content}
                likeCount={post.likes_count}
                commentCount={post.comments_count}
                createdAt={post.created_at}
                thumbnailUrl={post.attachments?.[0]?.file_url ?? undefined}
                profileImageUrl={post.profile_image_url ?? undefined}
                announcementId={post.announcement_id ?? undefined}
                announcementTitle={post.announcement_title ?? undefined}
                announcementContent={post.announcement_content ?? undefined}
                paddingX={0}
                paddingY={5}
                isLiked={post.is_liked}
                onClick={() =>
                  navigate(`/community/topics/${topicId}/posts/${post.id}`)
                }
              />
            </Box>
          ))}
          <Box borderBottom="1px solid" borderColor="gray.100" />
        </>
      ) : (
        <Center py={12} color="gray.500" flexDirection="column" gap={0}>
          {submittedSearchKeyword ? (
            <>
              <Text>
                '{submittedSearchKeyword}'에 대한 검색 결과가 없습니다.
              </Text>
            </>
          ) : (
            <>
              <Text>앗! 아직 작성된 게시글이 없어요</Text>
              <Text>첫 게시글을 작성해보세요</Text>
            </>
          )}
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
  );
};

export default TopicPostsList;

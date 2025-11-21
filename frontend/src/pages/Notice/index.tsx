import { Box, Text, Stack, VStack, Flex } from '@chakra-ui/react';
import { useState, useEffect } from 'react';
import SearchFilterBar from '@/components/common/searchfilter/SearchFilterBar';
import ListHeader from '@/components/common/listheader/ListHeader';
import { useNavigate, useSearchParams } from 'react-router-dom';
import AnnouncementCard from '@/components/common/card/AnnouncementCard';
import {
  getAllNotices as getAllNoticesMock,
  type NoticeListItem,
} from '@/mocks/api';
import {
  searchAnnouncementsAPI,
  getAllNoticesAPI,
  type NoticeSearchResponse,
} from '@/api/announcements';
import BannerFullBackground from '@/components/common/section/BannerFullBackground';
import noticeBannerImage from '@/assets/imgs/banner/notice-banner2.webp';
import CommonPagination from '@/components/common/pagination/Pagination';
import { useRegionStore } from '@/stores/regionStore';
import { LIST_PAGE_SIZE } from '@/constants/pagination';
import {
  CATEGORY_KEYWORD_MAP,
  CATEGORY_OPTIONS,
  SORT_OPTIONS,
} from '@/constants/announcements';

const NoticeListPage = () => {
  const navigate = useNavigate();
  const [searchParams, setSearchParams] = useSearchParams();
  const [notices, setNotices] = useState<NoticeListItem[]>([]);
  const [isLoading, setIsLoading] = useState(true);
  const [totalCount, setTotalCount] = useState(0);

  const useMockAPI = import.meta.env.VITE_USE_MOCK_API === 'true';

  // URL 쿼리 파라미터에서 값 읽기
  const currentPage = Number(searchParams.get('page')) || 1;
  const category = searchParams.get('category') || '전체';
  const sortBy =
    (searchParams.get('sortBy') as 'popular' | 'recent') || 'recent';
  const findParam = searchParams.get('find') || '';
  const submittedKeyword = findParam;
  const region = useRegionStore((s) => s.region);

  // keyword는 로컬 상태로 관리 (입력 중에는 URL과 독립적)
  const [keyword, setKeyword] = useState(findParam);

  // URL의 find 파라미터가 변경될 때만 keyword 동기화 (검색 실행 후)
  useEffect(() => {
    setKeyword(findParam);
  }, [findParam]);

  useEffect(() => {
    const fetchNotices = async () => {
      try {
        setIsLoading(true);

        if (useMockAPI) {
          const allData = await getAllNoticesMock();
          setTotalCount(allData.length);

          // 클라이언트 사이드 페이지네이션
          const startIndex = (currentPage - 1) * LIST_PAGE_SIZE;
          const endIndex = startIndex + LIST_PAGE_SIZE;
          const paginatedData = allData.slice(startIndex, endIndex);
          setNotices(paginatedData);
        } else {
          // 검색/정렬 기반 조회 (공지사항만). 실패 시 기본 목록 API로 폴백
          let response: NoticeSearchResponse;
          try {
            response = await searchAnnouncementsAPI({
              page: currentPage,
              page_size: LIST_PAGE_SIZE,
              region,
              announcement_type: 'NOTICE',
              find: submittedKeyword || undefined,
              search_type: 'title_content',
              sort_by: sortBy,
              keyword_ids:
                category !== '전체'
                  ? [CATEGORY_KEYWORD_MAP[category]].filter((v) => v && v > 0)
                  : undefined,
            });
          } catch (e) {
            console.warn(
              '[NoticeList] search endpoint failed. Falling back to /announcements/notice.',
              e
            );
            response = await getAllNoticesAPI(
              currentPage,
              LIST_PAGE_SIZE,
              region
            );
          }
          setTotalCount(response.meta.total);

          // 백엔드 API 응답 구조 변환 (NoticeSearchItem -> NoticeListItem)
          setNotices(
            response.items.map((item) => ({
              id: item.id || 0,
              title: item.title || '',
              summary: item.summary || '',
              location: item.location || '',
              posted_at: item.posted_at || '',
              announcement_type: item.announcement_type,
              thumbnail_url: item.thumbnail_url,
              view_count: item.view_count,
            }))
          );
        }
      } catch (error) {
        console.error('공지사항 로드 실패:', error);
        setNotices([]);
        setTotalCount(0);
      } finally {
        setIsLoading(false);
      }
    };

    fetchNotices();
    // CATEGORY_KEYWORD_MAP은 정적 상수이므로 의존성에서 제외
  }, [useMockAPI, currentPage, region, submittedKeyword, sortBy, category]);

  const formatDate = (isoDate: string): string => {
    const date = new Date(isoDate);
    const year = date.getFullYear();
    const month = String(date.getMonth() + 1).padStart(2, '0');
    const day = String(date.getDate()).padStart(2, '0');
    return `${year}.${month}.${day}`;
  };

  return (
    <Box px="pageX">
      <VStack align="stretch" gap={0}>
        {/* 배너 - 페이지 패딩 제거하여 전체 너비 */}
        <Box mx="-pageX">
          <BannerFullBackground
            title="우리 동네 소식,"
            highlight={
              <Text>
                <Text as="span" fontWeight="800">
                  여기서 한번에
                </Text>{' '}
                확인하세요
              </Text>
            }
            description="지자체와 주민센터의 소식을 이곳에서 쉽고 빠르게 만나볼 수 있습니다."
            imageSrc={noticeBannerImage}
            overlayOpacity={0.5}
            minHeight={{ base: '280px', md: '320px' }}
            contentPx={{ base: 6, md: 16 }}
          />
        </Box>
        <Box>
          {/* 검색 및 정렬 영역 */}
          <Box mx="-pageX" px="pageX" py="4" bg="gray.50">
            <SearchFilterBar
              categoryOptions={CATEGORY_OPTIONS}
              category={category}
              onCategoryChange={(newCategory) => {
                const params: Record<string, string> = { page: '1' };
                if (newCategory && newCategory !== '전체') {
                  params.category = newCategory;
                }
                if (sortBy) params.sortBy = sortBy;
                if (submittedKeyword) params.find = submittedKeyword;
                setSearchParams(params);
              }}
              keyword={keyword}
              onKeywordChange={setKeyword}
              onSearch={(searchKeyword) => {
                const params: Record<string, string> = { page: '1' };
                if (category && category !== '전체') params.category = category;
                if (sortBy) params.sortBy = sortBy;
                if (searchKeyword) params.find = searchKeyword;
                setSearchParams(params);
              }}
              searchPlaceholder="검색어를 입력하세요"
            />
          </Box>

          {/* 정렬 드롭다운 */}
          <ListHeader
            totalCount={totalCount}
            sortOptions={SORT_OPTIONS}
            sortBy={sortBy}
            onSortChange={(newSort) => {
              const newSortValue =
                (newSort as 'popular' | 'recent') ?? 'recent';
              const params: Record<string, string> = { page: '1' };
              if (category && category !== '전체') params.category = category;
              params.sortBy = newSortValue;
              if (submittedKeyword) params.find = submittedKeyword;
              setSearchParams(params);
            }}
            py={2}
          />
        </Box>
        {/* 공지사항 목록 */}
        <Stack>
          {notices.map((notice) => (
            <Box key={notice.id}>
              <AnnouncementCard
                title={notice.title}
                content={notice.summary}
                date={formatDate(notice.posted_at)}
                source={notice.location}
                thumbnailUrl={notice.thumbnail_url || ''}
                onClick={() => navigate(`/notice/${notice.id}`)}
              />
            </Box>
          ))}
        </Stack>

        {notices.length === 0 && !isLoading && (
          <Box textAlign="center" py={12}>
            <Text textStyle="body-md" color="gray.500">
              등록된 공지사항이 없습니다.
            </Text>
          </Box>
        )}

        {/* Pagination */}
        {totalCount > 0 && (
          <Flex justify="center" py={6}>
            <CommonPagination
              count={totalCount}
              pageSize={LIST_PAGE_SIZE}
              page={currentPage}
              onPageChange={(page) => {
                const params: Record<string, string> = { page: String(page) };
                if (category && category !== '전체') params.category = category;
                if (sortBy) params.sortBy = sortBy;
                if (submittedKeyword) params.find = submittedKeyword;
                setSearchParams(params);
              }}
            />
          </Flex>
        )}
      </VStack>
    </Box>
  );
};

export default NoticeListPage;

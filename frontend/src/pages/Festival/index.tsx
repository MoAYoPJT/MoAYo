import { Box, Text, Stack, VStack, Flex } from '@chakra-ui/react';
import { useEffect, useState, useMemo } from 'react';
import { useNavigate, useSearchParams } from 'react-router-dom';
import AnnouncementCard from '@/components/common/card/AnnouncementCard';
import {
  getAllFestivals as getAllFestivalsMock,
  type NoticeListItem,
} from '@/mocks/api';
import {
  getAllFestivalsAPI,
  searchAnnouncementsAPI,
  type NoticeSearchResponse,
} from '@/api/announcements';
import BannerFullBackground from '@/components/common/section/BannerFullBackground';
import festivalBannerImage from '@/assets/imgs/banner/festival-banner3.png';
import CommonPagination from '@/components/common/pagination/Pagination';
import { LIST_PAGE_SIZE } from '@/constants/pagination';
import SearchFilterBar from '@/components/common/searchfilter/SearchFilterBar';
import { CATEGORY_KEYWORD_MAP, SORT_OPTIONS } from '@/constants/announcements';
import type { DropdownOption } from '@/components/common/dropdown/Dropdown';
import ListHeader from '@/components/common/listheader/ListHeader';
import regionsData from '@/constants/regions.json';
import { isCancelledFestival } from '@/utils/dateUtils';

const FestivalListPage = () => {
  const navigate = useNavigate();
  const [searchParams, setSearchParams] = useSearchParams();
  const [festivals, setFestivals] = useState<NoticeListItem[]>([]);
  const [isLoading, setIsLoading] = useState(true);
  const [totalCount, setTotalCount] = useState(0);
  const [category] = useState('전체');

  const useMockAPI = import.meta.env.VITE_USE_MOCK_API === 'true';

  // URL 쿼리 파라미터에서 값 읽기
  const currentPage = Number(searchParams.get('page')) || 1;
  const location = searchParams.get('location') || '전체';
  const sortBy =
    (searchParams.get('sortBy') as 'popular' | 'recent') || 'recent';
  const findParam = searchParams.get('find') || '';
  const submittedKeyword = findParam;

  // keyword는 로컬 상태로 관리 (입력 중에는 URL과 독립적)
  const [keyword, setKeyword] = useState(findParam);

  // URL의 find 파라미터가 변경될 때만 keyword 동기화 (검색 실행 후)
  useEffect(() => {
    setKeyword(findParam);
  }, [findParam]);

  // 지역 드롭다운 옵션 생성 (전체 + 전국 시/도)
  const locationOptions: DropdownOption[] = useMemo(() => {
    const provinces: DropdownOption[] = Object.keys(regionsData).map(
      (province) => ({
        label: province,
        value: province,
      })
    );
    return [{ label: '전체', value: '전체' }, ...provinces];
  }, []);

  useEffect(() => {
    const fetchFestivals = async () => {
      try {
        setIsLoading(true);

        if (useMockAPI) {
          const allData = await getAllFestivalsMock();
          setTotalCount(allData.length);

          // 클라이언트 사이드 페이지네이션
          const startIndex = (currentPage - 1) * LIST_PAGE_SIZE;
          const endIndex = startIndex + LIST_PAGE_SIZE;
          const paginatedData = allData.slice(startIndex, endIndex);
          setFestivals(paginatedData);
        } else {
          // 검색/정렬 기반 조회 (축제만). 실패 시 기본 목록 API로 폴백
          // location이 '전체'가 아니면 region 파라미터에 전달
          const regionParam = location && location !== '전체' ? location : null;

          let response: NoticeSearchResponse;
          try {
            response = await searchAnnouncementsAPI({
              page: currentPage,
              page_size: LIST_PAGE_SIZE,
              region: regionParam,
              announcement_type: 'FESTIVAL',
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
              '[FestivalList] search endpoint failed. Falling back to /announcements/festival.',
              e
            );
            response = await getAllFestivalsAPI(
              currentPage,
              LIST_PAGE_SIZE,
              regionParam
            );
          }
          setTotalCount(response.meta.total);

          // 백엔드 API 응답 구조 변환 (NoticeSearchItem -> NoticeListItem)
          setFestivals(
            response.items.map((item) => ({
              id: item.id || 0,
              title: item.title || '',
              summary: item.summary || '',
              location: item.location || '',
              posted_at: item.posted_at || '',
              announcement_type: item.announcement_type,
              thumbnail_url: item.thumbnail_url,
              view_count: item.view_count,
              start_at: item.start_at || null,
              end_at: item.end_at || null,
            }))
          );
        }
      } catch (e) {
        console.error('축제 목록 로드 실패:', e);
        setFestivals([]);
        setTotalCount(0);
      } finally {
        setIsLoading(false);
      }
    };
    fetchFestivals();
    // CATEGORY_KEYWORD_MAP은 정적 상수이므로 의존성에서 제외
  }, [useMockAPI, currentPage, location, submittedKeyword, sortBy, category]);

  const formatDate = (isoDate: string): string => {
    const date = new Date(isoDate);
    const y = date.getFullYear();
    const m = String(date.getMonth() + 1).padStart(2, '0');
    const d = String(date.getDate()).padStart(2, '0');
    return `${y}.${m}.${d}`;
  };

  // 축제 기간 포맷팅 함수
  const formatFestivalPeriod = (
    startAt: string | null | undefined,
    endAt: string | null | undefined
  ): string => {
    if (!startAt || !endAt) {
      return '';
    }
    
    // 취소된 축제 확인
    if (isCancelledFestival(startAt)) {
      return '';
    }
    
    const startDate = formatDate(startAt);
    const endDate = formatDate(endAt);
    return `${startDate} ~ ${endDate}`;
  };

  // 검색 조건 초기화 핸들러
  const handleReset = () => {
    setKeyword('');
    setSearchParams({ page: '1' });
  };

  return (
    <Box px="pageX">
      <VStack align="stretch" gap={0}>
        {/* 배너 - 페이지 패딩 제거하여 전체 너비 */}
        <Box mx="-pageX">
          <BannerFullBackground
            title="다양한 축제 정보를"
            highlight={
              <Text>
                <Text as="span" fontWeight="800">
                  여기서 한번에
                </Text>{' '}
                만나보세요
              </Text>
            }
            description="지역 축제와 문화 행사의 소식을 한눈에 확인하고 즐겨보세요."
            imageSrc={festivalBannerImage}
            overlayOpacity={0.7}
            minHeight={{ base: '280px', md: '320px' }}
            contentPx={{ base: 6, md: 16 }}
          />
        </Box>
        <Box>
          {/* 검색 및 정렬 영역 */}
          <Box
            // mt={{ base: -8, md: -10 }}
            mx="-pageX"
            px="pageX"
            py="4"
            bg="gray.50"
          >
            <SearchFilterBar
              locationOptions={locationOptions}
              location={location}
              onLocationChange={(newLocation) => {
                const params: Record<string, string> = { page: '1' };
                if (newLocation && newLocation !== '전체') {
                  params.location = newLocation;
                }
                if (sortBy) params.sortBy = sortBy;
                if (submittedKeyword) params.find = submittedKeyword;
                setSearchParams(params);
              }}
              locationWidth={{ base: '50%', md: '240px' }}
              keyword={keyword}
              onKeywordChange={setKeyword}
              onSearch={(searchKeyword) => {
                const params: Record<string, string> = { page: '1' };
                if (location && location !== '전체') params.location = location;
                if (sortBy) params.sortBy = sortBy;
                if (searchKeyword) params.find = searchKeyword;
                setSearchParams(params);
              }}
              searchPlaceholder="검색어를 입력하세요"
              onReset={handleReset}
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
              if (location && location !== '전체') params.location = location;
              params.sortBy = newSortValue;
              if (submittedKeyword) params.find = submittedKeyword;
              setSearchParams(params);
            }}
            py={2}
          />
        </Box>
        {/* 축제 목록 */}
        <Stack gap={0}>
          {festivals.map((f) => (
            <Box key={f.id}>
              <AnnouncementCard
                title={f.title}
                content={f.summary}
                date={formatFestivalPeriod(f.start_at, f.end_at)}
                source={f.location}
                thumbnailUrl={f.thumbnail_url || ''}
                onClick={() => navigate(`/festival/${f.id}`)}
              />
            </Box>
          ))}
        </Stack>

        {festivals.length === 0 && !isLoading && (
          <Box textAlign="center" py={12}>
            <Text textStyle="body-md" color="gray.500">
              등록된 축제가 없습니다.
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
                if (location && location !== '전체') params.location = location;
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

export default FestivalListPage;

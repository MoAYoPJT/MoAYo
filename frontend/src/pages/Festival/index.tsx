import { Box, Text, Stack, VStack, Flex } from '@chakra-ui/react';
import { useEffect, useState } from 'react';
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
import BannerSection from '@/components/common/section/BannerSection';
import CommonPagination from '@/components/common/pagination/Pagination';
import { useRegionStore } from '@/stores/regionStore';
import { LIST_PAGE_SIZE } from '@/constants/pagination';
import SearchFilterBar from '@/components/common/searchfilter/SearchFilterBar';
import type { DropdownOption } from '@/components/common/dropdown/Dropdown';

// 카테고리 → 백엔드 keyword_id 매핑 (공지사항과 동일)
const CATEGORY_KEYWORD_MAP: Record<string, number> = {
  전체: 0,
  '행사/이벤트': 1,
  '교육/강좌': 2,
  '모집/채용': 3,
  '복지/지원금': 4,
  '안전/재난': 5,
  '행정/제도': 6,
  '교통/도로': 7,
  '건강/보건': 8,
  '환경/청소': 9,
  '주거/부동산': 10,
  '시설/공공서비스': 11,
  '출산/육아': 12,
};

const FestivalListPage = () => {
  const navigate = useNavigate();
  const [searchParams, setSearchParams] = useSearchParams();
  const [festivals, setFestivals] = useState<NoticeListItem[]>([]);
  const [isLoading, setIsLoading] = useState(true);
  const [totalCount, setTotalCount] = useState(0);
  const [keyword, setKeyword] = useState('');
  const [submittedKeyword, setSubmittedKeyword] = useState('');
  const [category, setCategory] = useState('전체');
  const [sortBy, setSortBy] = useState<'popular' | 'latest'>('latest');
  const categoryOptions: DropdownOption[] = [
    { label: '전체', value: '전체' },
    { label: '행사/이벤트', value: '행사/이벤트' },
    { label: '교육/강좌', value: '교육/강좌' },
    { label: '모집/채용', value: '모집/채용' },
    { label: '복지/지원금', value: '복지/지원금' },
    { label: '안전/재난', value: '안전/재난' },
    { label: '행정/제도', value: '행정/제도' },
    { label: '교통/도로', value: '교통/도로' },
    { label: '건강/보건', value: '건강/보건' },
    { label: '환경/청소', value: '환경/청소' },
    { label: '주거/부동산', value: '주거/부동산' },
    { label: '시설/공공서비스', value: '시설/공공서비스' },
    { label: '출산/육아', value: '출산/육아' },
  ];

  // URL 쿼리 파라미터에서 페이지 번호 읽기 (없으면 기본값 1)
  const currentPage = Number(searchParams.get('page')) || 1;

  const useMockAPI = import.meta.env.VITE_USE_MOCK_API === 'true';

  // 지역 전역 상태 구독
  const region = useRegionStore((s) => s.region);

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
          let response: NoticeSearchResponse;
          try {
            response = await searchAnnouncementsAPI({
              page: currentPage,
              page_size: LIST_PAGE_SIZE,
              region,
              announcement_type: 'FESTIVAL',
              find: submittedKeyword || undefined,
              search_type: 'title_content',
              sort_by: sortBy === 'popular' ? 'popular' : 'recent',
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
              region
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
  }, [useMockAPI, currentPage, region, submittedKeyword, sortBy, category]);

  const formatDate = (isoDate: string): string => {
    const date = new Date(isoDate);
    const y = date.getFullYear();
    const m = String(date.getMonth() + 1).padStart(2, '0');
    const d = String(date.getDate()).padStart(2, '0');
    return `${y}.${m}.${d}`;
  };

  return (
    <Box px="pageX">
      <VStack align="stretch" gap={{ base: 8, md: 10 }}>
        {/* 배너 - 페이지 패딩 제거하여 전체 너비 */}
        <Box mx="-pageX">
          <BannerSection
            title="다양한 축제 정보를"
            highlight={
              <>
                <Box as="span" fontWeight="800">
                  여기서 한번에
                </Box>{' '}
                만나보세요
              </>
            }
            description="지역 축제와 문화 행사의 소식을 한눈에 확인하고 즐겨보세요."
          />
        </Box>

        {/* 검색 및 정렬 영역 */}
        <SearchFilterBar
          categoryOptions={categoryOptions}
          category={category}
          onCategoryChange={(newCategory) => setCategory(newCategory)}
          keyword={keyword}
          onKeywordChange={setKeyword}
          onSearch={(searchKeyword) => {
            const params: Record<string, string> = { page: '1' };
            if (searchKeyword) params.find = searchKeyword;
            setSearchParams(params);
            setSubmittedKeyword(searchKeyword);
          }}
          searchPlaceholder="검색어를 입력하세요"
          sortOptions={[
            { label: '인기순', value: 'popular' },
            { label: '최신순', value: 'latest' },
          ]}
          sortBy={sortBy}
          onSortChange={(newSort) =>
            setSortBy((newSort as 'popular' | 'latest') ?? 'latest')
          }
        />

        {/* 축제 목록 */}
        <Stack gap={0}>
          {festivals.map((f) => (
            <Box key={f.id}>
              <AnnouncementCard
                title={f.title}
                content={f.summary}
                date={formatDate(f.posted_at)}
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
                setSearchParams({ page: String(page) });
              }}
            />
          </Flex>
        )}
      </VStack>
    </Box>
  );
};

export default FestivalListPage;

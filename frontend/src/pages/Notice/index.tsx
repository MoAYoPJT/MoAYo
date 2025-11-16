import {
  Box,
  Text,
  Stack,
  VStack,
  Flex,
  HStack,
  Input,
  InputGroup,
} from '@chakra-ui/react';
import { useState, useEffect } from 'react';
import type React from 'react';
// import { NativeSelect } from '@chakra-ui/react';
import { LuSearch } from 'react-icons/lu';
import BaseButton from '@/components/common/basebutton/BaseButton';
import Dropdown, {
  type DropdownOption,
} from '@/components/common/dropdown/Dropdown';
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
import BannerSection from '@/components/common/section/BannerSection';
import CommonPagination from '@/components/common/pagination/Pagination';
import { useRegionStore } from '@/stores/regionStore';
import { LIST_PAGE_SIZE } from '@/constants/pagination';

// 카테고리 → 백엔드 keyword_id 매핑 (필요 시 값 수정)
const CATEGORY_KEYWORD_MAP: Record<string, number> = {
  전체: 0, // 사용 안 함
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

const NoticeListPage = () => {
  const navigate = useNavigate();
  const [searchParams, setSearchParams] = useSearchParams();
  const [notices, setNotices] = useState<NoticeListItem[]>([]);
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
              sort_by: sortBy === 'popular' ? 'popular' : 'recent',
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
      <VStack align="stretch" gap={{ base: 8, md: 10 }}>
        {/* 배너 - 페이지 패딩 제거하여 전체 너비 */}
        <Box mx="-pageX">
          <BannerSection
            title="우리 동네 소식,"
            highlight={
              <>
                <Box as="span" fontWeight="800">
                  여기서 한번에
                </Box>{' '}
                확인하세요
              </>
            }
            description="지자체와 주민센터의 소식을 이곳에서 쉽고 빠르게 만나볼 수 있습니다."
          />
        </Box>

        {/* 검색 및 정렬 영역 - UI만 구현 */}
        <Flex align="center" justify="space-between" gap={3} wrap="wrap">
          <HStack gap={3}>
            <Box w={{ base: '40%', md: '200px' }}>
              <Dropdown
                options={categoryOptions}
                size="sm"
                value={[category]}
                onValueChange={(details) =>
                  setCategory(details.value[0] ?? '전체')
                }
                fullWidth
                controlProps={{
                  h: '36px',
                  bg: 'white',
                  borderColor: 'gray.300',
                  rounded: 'md',
                  _hover: { borderColor: 'gray.300', boxShadow: 'none' },
                  _focus: { borderColor: 'gray.300', boxShadow: 'none' },
                  _focusVisible: { borderColor: 'gray.300', boxShadow: 'none' },
                }}
              />
            </Box>
            <InputGroup
              maxW={{ base: '100%', md: '480px' }}
              startElement={
                <Box as="span" color="gray.400">
                  <LuSearch size={18} />
                </Box>
              }
            >
              <Input
                h="36px"
                value={keyword}
                onChange={(e) => setKeyword(e.target.value)}
                onKeyDown={(e) => {
                  if (e.key === 'Enter') {
                    const params: Record<string, string> = { page: '1' };
                    if (keyword.trim()) params.find = keyword.trim();
                    setSearchParams(params);
                    setSubmittedKeyword(keyword.trim());
                  }
                }}
                placeholder="검색어를 입력하세요"
                bg="white"
              />
            </InputGroup>
            <BaseButton
              onClick={() => {
                const params: Record<string, string> = { page: '1' };
                if (keyword) params.find = keyword;
                setSearchParams(params);
                setSubmittedKeyword(keyword.trim());
              }}
              colorPalette="brand"
              size="sm"
              w="auto"
              h="36px"
            >
              검색
            </BaseButton>
          </HStack>

          {/* 정렬 선택 - 인기순 / 최신순 */}
          <HStack gap={0} align="center">
            <Box w="100px">
              <Dropdown
                options={[
                  { label: '인기순', value: 'popular' },
                  { label: '최신순', value: 'latest' },
                ]}
                size="sm"
                value={[sortBy]}
                onValueChange={(details) =>
                  setSortBy(
                    (details.value[0] as 'popular' | 'latest') ?? 'latest'
                  )
                }
                fullWidth
                controlProps={{
                  h: '36px',
                  bg: 'white',
                  rounded: 'md',
                }}
              />
            </Box>
          </HStack>
        </Flex>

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
                setSearchParams({ page: String(page) });
              }}
            />
          </Flex>
        )}
      </VStack>
    </Box>
  );
};

export default NoticeListPage;

import {
  Box,
  Text,
  Heading,
  Stack,
  VStack,
  Separator,
  Flex,
} from '@chakra-ui/react';
import { useEffect, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import AnnouncementCard from '@/components/common/card/AnnouncementCard';
import {
  getAllFestivals as getAllFestivalsMock,
  type NoticeListItem,
} from '@/mocks/api';
import {
  getAllFestivalsAPI,
  type NoticeSearchResponse,
} from '@/api/announcements';
import BannerSection from '@/components/common/section/BannerSection';
import CommonPagination from '@/components/common/pagination/Pagination';

const FestivalListPage = () => {
  const navigate = useNavigate();
  const [festivals, setFestivals] = useState<NoticeListItem[]>([]);
  const [isLoading, setIsLoading] = useState(true);
  const [currentPage, setCurrentPage] = useState(1);
  const [totalCount, setTotalCount] = useState(0);
  const pageSize = 10;

  const useMockAPI = import.meta.env.VITE_USE_MOCK_API === 'true';

  useEffect(() => {
    const fetchFestivals = async () => {
      try {
        setIsLoading(true);

        if (useMockAPI) {
          const allData = await getAllFestivalsMock();
          setTotalCount(allData.length);

          // 클라이언트 사이드 페이지네이션
          const startIndex = (currentPage - 1) * pageSize;
          const endIndex = startIndex + pageSize;
          const paginatedData = allData.slice(startIndex, endIndex);
          setFestivals(paginatedData);
        } else {
          const response: NoticeSearchResponse = await getAllFestivalsAPI(
            currentPage,
            pageSize
          );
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
  }, [useMockAPI, currentPage]);

  const formatDate = (isoDate: string): string => {
    const date = new Date(isoDate);
    const y = date.getFullYear();
    const m = String(date.getMonth() + 1).padStart(2, '0');
    const d = String(date.getDate()).padStart(2, '0');
    return `${y}.${m}.${d}`;
  };

  if (isLoading) {
    return (
      <Box px="pageX" py={12} textAlign="center">
        <Heading textStyle="heading-xl" mb={3}>
          축제 목록을 불러오는 중이에요
        </Heading>
        <Text textStyle="body-md" color="gray.600">
          잠시만 기다려 주세요.
        </Text>
      </Box>
    );
  }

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

        {/* 축제 목록 */}
        <Stack gap={4}>
          {festivals.map((f, index) => (
            <Box key={f.id}>
              <AnnouncementCard
                title={f.title}
                content={f.summary}
                date={formatDate(f.posted_at)}
                source={f.location}
                thumbnailUrl={f.thumbnail_url || ''}
                onClick={() => navigate(`/festival/${f.id}`)}
              />
              {index !== festivals.length - 1 && (
                <Separator my={4} borderColor="gray.200" />
              )}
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
              pageSize={pageSize}
              page={currentPage}
              onPageChange={(page) => setCurrentPage(page)}
            />
          </Flex>
        )}
      </VStack>
    </Box>
  );
};

export default FestivalListPage;

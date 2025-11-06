import { Box, Text, Heading, Stack, VStack, Separator, Flex } from '@chakra-ui/react';
import { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import AnnouncementCard from '@/components/common/card/AnnouncementCard';
import {
  getAllNotices as getAllNoticesMock,
  type NoticeListItem,
} from '@/mocks/api';
import { getAllNoticesAPI, type NoticeSearchResponse } from '@/api/announcements';
import BannerSection from '@/components/common/section/BannerSection';
import CommonPagination from '@/components/common/pagination/Pagination';

const NoticeListPage = () => {
  const navigate = useNavigate();
  const [notices, setNotices] = useState<NoticeListItem[]>([]);
  const [isLoading, setIsLoading] = useState(true);
  const [currentPage, setCurrentPage] = useState(1);
  const [totalCount, setTotalCount] = useState(0);
  const pageSize = 10;

  const useMockAPI = import.meta.env.VITE_USE_MOCK_API === 'true';

  useEffect(() => {
    const fetchNotices = async () => {
      try {
        setIsLoading(true);

        if (useMockAPI) {
          const allData = await getAllNoticesMock();
          setTotalCount(allData.length);
          
          // 클라이언트 사이드 페이지네이션
          const startIndex = (currentPage - 1) * pageSize;
          const endIndex = startIndex + pageSize;
          const paginatedData = allData.slice(startIndex, endIndex);
          setNotices(paginatedData);
        } else {
          const response: NoticeSearchResponse = await getAllNoticesAPI(currentPage, pageSize);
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
  }, [useMockAPI, currentPage]);

  const formatDate = (isoDate: string): string => {
    const date = new Date(isoDate);
    const year = date.getFullYear();
    const month = String(date.getMonth() + 1).padStart(2, '0');
    const day = String(date.getDate()).padStart(2, '0');
    return `${year}.${month}.${day}`;
  };

  if (isLoading) {
    return (
      <Box px="pageX" py={12} textAlign="center">
        <Heading textStyle="heading-xl" mb={3}>
          공지사항을 불러오는 중이에요
        </Heading>
        <Text textStyle="body-md" color="gray.600">
          최신 공지사항을 준비하고 있어요. 잠시만 기다려 주세요.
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

        {/* 공지사항 목록 */}
        <Stack gap={4}>
          {notices.map((notice, index) => (
            <Box key={notice.id}>
              <AnnouncementCard
                title={notice.title}
                content={notice.summary}
                date={formatDate(notice.posted_at)}
                source={notice.location}
                thumbnailUrl={notice.thumbnail_url || ''}
                onClick={() => navigate(`/notice/${notice.id}`)}
              />
              {index !== notices.length - 1 && (
                <Separator my={4} borderColor="gray.200" />
              )}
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
              pageSize={pageSize}
              page={currentPage}
              onPageChange={(page) => setCurrentPage(page)}
              size="md"
              variant="ghost"
            />
          </Flex>
        )}
      </VStack>
    </Box>
  );
};

export default NoticeListPage;

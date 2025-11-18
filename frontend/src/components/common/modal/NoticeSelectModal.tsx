import { useState, useEffect } from 'react';
// import { useMemo } from 'react';
import {
  Box,
  Text,
  VStack,
  Spinner,
  Stack,
  IconButton,
  Separator,
} from '@chakra-ui/react';
import { LuX } from 'react-icons/lu';
import { Dialog, Portal } from '@chakra-ui/react';
import AnnouncementCard from '@/components/common/card/AnnouncementCard';
import SearchFilterBar from '@/components/common/searchfilter/SearchFilterBar';
// import type { DropdownOption } from '@/components/common/dropdown/Dropdown';
import {
  searchAnnouncementsAPI,
  type NoticeSearchItem,
} from '@/api/announcements';
import { useRegionStore } from '@/stores/regionStore';
import CommonPagination from '@/components/common/pagination/Pagination';
import { LIST_PAGE_SIZE } from '@/constants/pagination';
// import regionsData from '@/constants/regions.mvp.json';

export interface NoticeSelectModalProps {
  isOpen: boolean;
  onClose: () => void;
  onSelect: (notice: { id: number; title: string; summary?: string }) => void;
}

const NoticeSelectModal = ({
  isOpen,
  onClose,
  onSelect,
}: NoticeSelectModalProps) => {
  const [notices, setNotices] = useState<NoticeSearchItem[]>([]);
  const [isLoading, setIsLoading] = useState(false);
  const [keyword, setKeyword] = useState('');
  const [submittedKeyword, setSubmittedKeyword] = useState('');
  // const [selectedLocation, setSelectedLocation] = useState<string>('');
  const [currentPage, setCurrentPage] = useState(1);
  const [totalCount, setTotalCount] = useState(0);
  const region = useRegionStore((s) => s.region);

  // 지역 드롭다운 옵션 생성 (전체 + 전국 시/도) - 보류
  // const locationOptions: DropdownOption[] = useMemo(() => {
  //   const provinces: DropdownOption[] = Object.keys(regionsData).map(
  //     (province) => ({
  //       label: province,
  //       value: province,
  //     })
  //   );
  //   return [{ label: '전체', value: '전체' }, ...provinces];
  // }, []);

  // 선택된 지역을 API에 전달할 형식으로 변환 - 보류
  // const regionForAPI = useMemo(() => {
  //   if (!selectedLocation || selectedLocation === '전체') {
  //     return region; // 전역 지역 설정 사용
  //   }
  //   return selectedLocation;
  // }, [selectedLocation, region]);

  // 모달이 열릴 때 검색어 초기화
  useEffect(() => {
    if (isOpen) {
      setKeyword('');
      setSubmittedKeyword('');
      // setSelectedLocation('');
      setCurrentPage(1);
    }
  }, [isOpen]);

  // 공지사항 목록 조회
  useEffect(() => {
    if (!isOpen) return;

    const fetchNotices = async () => {
      try {
        setIsLoading(true);
        const response = await searchAnnouncementsAPI({
          page: currentPage,
          page_size: LIST_PAGE_SIZE,
          region: region || undefined, // regionForAPI 대신 region 사용
          announcement_type: 'NOTICE',
          find: submittedKeyword || undefined,
          search_type: 'title_content',
          sort_by: 'recent',
        });

        setTotalCount(response.meta.total);
        setNotices(response.items);
      } catch (error) {
        console.error('공지사항 로드 실패:', error);
        setNotices([]);
        setTotalCount(0);
      } finally {
        setIsLoading(false);
      }
    };

    fetchNotices();
  }, [isOpen, currentPage, region, submittedKeyword]);

  // 검색어 제출
  const handleSearch = (searchKeyword: string) => {
    setSubmittedKeyword(searchKeyword);
    setCurrentPage(1);
  };

  // 검색 조건 초기화
  const handleReset = () => {
    setKeyword('');
    setSubmittedKeyword('');
    // setSelectedLocation('');
    setCurrentPage(1);
  };

  // 날짜 포맷팅
  const formatDate = (isoDate: string | null): string => {
    if (!isoDate) return '';
    const date = new Date(isoDate);
    const year = date.getFullYear();
    const month = String(date.getMonth() + 1).padStart(2, '0');
    const day = String(date.getDate()).padStart(2, '0');
    return `${year}.${month}.${day}`;
  };

  // 공지사항 선택
  const handleNoticeClick = (notice: NoticeSearchItem) => {
    if (notice.id) {
      onSelect({
        id: notice.id,
        title: notice.title || '',
        summary: notice.summary || undefined,
      });
      onClose();
    }
  };

  return (
    <Dialog.Root open={isOpen} onOpenChange={(e) => !e.open && onClose()}>
      <Portal>
        <Dialog.Backdrop />
        <Dialog.Positioner>
          <Dialog.Content maxH="90vh" w="90vw" maxW="800px">
            <Dialog.Header
              borderBottom="1px"
              borderColor="gray.200"
              pb="4"
              position="relative"
            >
              <Dialog.Title>
                <Text fontSize="2xl" fontWeight="bold">
                  공지사항 선택
                </Text>
              </Dialog.Title>
              <Dialog.CloseTrigger asChild>
                <IconButton
                  variant="ghost"
                  aria-label="닫기"
                  position="absolute"
                  top="4"
                  right="4"
                >
                  <LuX />
                </IconButton>
              </Dialog.CloseTrigger>
            </Dialog.Header>

            <Dialog.Body overflowY="auto" py="6">
              <VStack align="stretch" gap={4}>
                {/* 검색 필터 바 */}
                <SearchFilterBar
                  keyword={keyword}
                  onKeywordChange={setKeyword}
                  onSearch={handleSearch}
                  onReset={handleReset}
                  searchPlaceholder="공지사항 검색..."
                  // 지역 드롭다운 - 보류
                  // locationOptions={locationOptions}
                  // location={selectedLocation}
                  // onLocationChange={(location) => {
                  //   setSelectedLocation(location);
                  //   setCurrentPage(1);
                  // }}
                />

                {/* 로딩 상태 */}
                {isLoading && (
                  <Box textAlign="center" py={8}>
                    <Spinner size="lg" color="blue.500" />
                  </Box>
                )}

                {/* 공지사항 목록 */}
                {!isLoading && (
                  <>
                    <Stack gap={0}>
                      {notices
                        .filter((notice) => notice.id !== null)
                        .map((notice, index) => {
                          return (
                            <Box key={notice.id}>
                              <Box
                                cursor="pointer"
                                onClick={() => handleNoticeClick(notice)}
                              >
                                <AnnouncementCard
                                  title={notice.title || ''}
                                  content={notice.summary || ''}
                                  date={formatDate(notice.posted_at)}
                                  source={notice.location || ''}
                                  thumbnailUrl={notice.thumbnail_url || ''}
                                  showSeparator={false}
                                />
                              </Box>
                              {index <
                                notices.filter((n) => n.id !== null).length -
                                  1 && (
                                <Box px={2}>
                                  <Separator borderColor="gray.200" />
                                </Box>
                              )}
                            </Box>
                          );
                        })}
                    </Stack>

                    {/* 검색 결과 없음 */}
                    {notices.length === 0 && (
                      <Box textAlign="center" py={12}>
                        <Text textStyle="body-md" color="gray.500">
                          검색 결과가 없습니다.
                        </Text>
                      </Box>
                    )}

                    {/* 페이지네이션 */}
                    {totalCount > 0 && (
                      <Box pt={4} display="flex" justifyContent="center">
                        <CommonPagination
                          count={totalCount}
                          pageSize={LIST_PAGE_SIZE}
                          page={currentPage}
                          onPageChange={(page) => setCurrentPage(page)}
                        />
                      </Box>
                    )}
                  </>
                )}
              </VStack>
            </Dialog.Body>
          </Dialog.Content>
        </Dialog.Positioner>
      </Portal>
    </Dialog.Root>
  );
};

export default NoticeSelectModal;

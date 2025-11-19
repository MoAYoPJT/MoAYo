import { useState, useEffect, useMemo } from 'react';
import {
  Box,
  Text,
  VStack,
  Spinner,
  Stack,
  IconButton,
  Separator,
  Tabs,
} from '@chakra-ui/react';
import { LuX, LuCheck } from 'react-icons/lu';
import { Dialog, Portal } from '@chakra-ui/react';
import AnnouncementCard from '@/components/common/card/AnnouncementCard';
import SearchFilterBar from '@/components/common/searchfilter/SearchFilterBar';
import type { DropdownOption } from '@/components/common/dropdown/Dropdown';
import {
  searchAnnouncementsAPI,
  type NoticeSearchItem,
} from '@/api/announcements';
import { useRegionStore } from '@/stores/regionStore';
import CommonPagination from '@/components/common/pagination/Pagination';
import { LIST_PAGE_SIZE } from '@/constants/pagination';
import regionsData from '@/constants/regions.json';
import { SORT_OPTIONS } from '@/constants/announcements';
import ListHeader from '@/components/common/listheader/ListHeader';

export interface NoticeSelectModalProps {
  isOpen: boolean;
  onClose: () => void;
  onSelect: (notice: {
    id: number;
    title: string;
    summary?: string;
    announcementType: 'NOTICE' | 'FESTIVAL';
  }) => void;
  selectedAnnouncementId?: number | null;
}

type TabType = 'NOTICE' | 'FESTIVAL';

const NoticeSelectModal = ({
  isOpen,
  onClose,
  onSelect,
  selectedAnnouncementId,
}: NoticeSelectModalProps) => {
  const [notices, setNotices] = useState<NoticeSearchItem[]>([]);
  const [isLoading, setIsLoading] = useState(false);
  const [keyword, setKeyword] = useState('');
  const [submittedKeyword, setSubmittedKeyword] = useState('');
  const [selectedLocation, setSelectedLocation] = useState<string>('전체');
  const [sortBy, setSortBy] = useState<'recent' | 'popular'>('recent');
  const [currentPage, setCurrentPage] = useState(1);
  const [totalCount, setTotalCount] = useState(0);
  const [selectedTab, setSelectedTab] = useState<TabType>('NOTICE');
  const region = useRegionStore((s) => s.region);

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

  // 선택된 지역을 API에 전달할 형식으로 변환
  const regionForAPI = useMemo(() => {
    // 축제 탭에서는 드롭다운에서 명시적으로 선택한 지역만 사용
    // '전체'이거나 선택하지 않았으면 undefined 반환 (지역 필터 미적용)
    if (!selectedLocation || selectedLocation === '전체') {
      return undefined;
    }
    return selectedLocation;
  }, [selectedLocation]);

  // 모달이 열릴 때 검색어 초기화
  useEffect(() => {
    if (isOpen) {
      setKeyword('');
      setSubmittedKeyword('');
      setSelectedLocation('전체');
      setSortBy('recent');
      setCurrentPage(1);
      setSelectedTab('NOTICE');
    }
  }, [isOpen]);

  // 공지사항/축제 목록 조회
  useEffect(() => {
    if (!isOpen) return;

    const fetchNotices = async () => {
      try {
        setIsLoading(true);
        const response = await searchAnnouncementsAPI({
          page: currentPage,
          page_size: LIST_PAGE_SIZE,
          region:
            selectedTab === 'FESTIVAL' ? regionForAPI : region || undefined, // 공지사항 탭에서는 전역 지역 설정 사용
          announcement_type: selectedTab as 'NOTICE' | 'FESTIVAL', // 타입 명시
          find: submittedKeyword || undefined,
          search_type: 'title_content',
          sort_by: sortBy,
        });

        setTotalCount(response.meta.total);
        setNotices(response.items);
      } catch (error) {
        console.error(
          `${selectedTab === 'NOTICE' ? '공지사항' : '축제'} 로드 실패:`,
          error
        );
        setNotices([]);
        setTotalCount(0);
      } finally {
        setIsLoading(false);
      }
    };

    fetchNotices();
  }, [
    isOpen,
    currentPage,
    region,
    submittedKeyword,
    selectedTab,
    selectedLocation,
    sortBy,
    regionForAPI,
  ]);

  // 검색어 제출
  const handleSearch = (searchKeyword: string) => {
    setSubmittedKeyword(searchKeyword);
    setCurrentPage(1);
  };

  // 검색 조건 초기화
  const handleReset = () => {
    setKeyword('');
    setSubmittedKeyword('');
    setSelectedLocation('전체');
    setSortBy('recent');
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

  // 공지사항/축제 선택
  const handleNoticeClick = (notice: NoticeSearchItem) => {
    if (notice.id) {
      onSelect({
        id: notice.id,
        title: notice.title || '',
        summary: notice.summary || undefined,
        announcementType: selectedTab,
      });
      onClose();
    }
  };

  const handleTabChange = (details: { value: string }) => {
    const newTab = details.value;
    // 타입 안전성 체크: NOTICE 또는 FESTIVAL만 허용
    if (newTab === 'NOTICE' || newTab === 'FESTIVAL') {
      setSelectedTab(newTab as TabType);
      setCurrentPage(1);
      setKeyword('');
      setSubmittedKeyword('');
      setSelectedLocation('전체');
      setSortBy('recent');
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
                  공지사항ㆍ축제 공유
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
                {/* 탭 */}
                <Tabs.Root
                  value={selectedTab}
                  onValueChange={handleTabChange}
                  colorPalette="gray"
                >
                  <Tabs.List>
                    <Tabs.Trigger
                      value="NOTICE"
                      color="gray.700"
                      _selected={{
                        color: 'gray.900',
                        bg: 'gray.100',
                        fontWeight: 'semibold',
                      }}
                    >
                      공지사항
                    </Tabs.Trigger>
                    <Tabs.Trigger
                      value="FESTIVAL"
                      color="gray.700"
                      _selected={{
                        color: 'gray.900',
                        bg: 'gray.100',
                        fontWeight: 'semibold',
                      }}
                    >
                      축제
                    </Tabs.Trigger>
                  </Tabs.List>
                </Tabs.Root>

                {/* 검색 필터 바 */}
                <SearchFilterBar
                  keyword={keyword}
                  onKeywordChange={setKeyword}
                  onSearch={handleSearch}
                  onReset={handleReset}
                  searchPlaceholder={
                    selectedTab === 'NOTICE'
                      ? '공지사항 검색...'
                      : '축제 검색...'
                  }
                  locationOptions={
                    selectedTab === 'FESTIVAL' ? locationOptions : undefined
                  }
                  location={
                    selectedTab === 'FESTIVAL' ? selectedLocation : undefined
                  }
                  onLocationChange={(location) => {
                    setSelectedLocation(location);
                    setCurrentPage(1);
                  }}
                  locationWidth={{ base: '50%', md: '240px' }}
                />

                {/* 정렬 옵션 */}
                <ListHeader
                  totalCount={totalCount}
                  sortOptions={SORT_OPTIONS}
                  sortBy={sortBy}
                  onSortChange={(newSort) => {
                    const newSortValue =
                      (newSort as 'popular' | 'recent') ?? 'recent';
                    setSortBy(newSortValue);
                    setCurrentPage(1);
                  }}
                  py={2}
                />

                {/* 로딩 상태 */}
                {isLoading && (
                  <Box textAlign="center" py={8}>
                    <Spinner size="lg" color="blue.500" />
                  </Box>
                )}

                {/* 공지사항/축제 목록 */}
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
                                position="relative"
                              >
                                <AnnouncementCard
                                  title={notice.title || ''}
                                  content={notice.summary || ''}
                                  date={formatDate(notice.posted_at)}
                                  source={notice.location || ''}
                                  thumbnailUrl={notice.thumbnail_url || ''}
                                  showSeparator={false}
                                />
                                {selectedAnnouncementId === notice.id && (
                                  <Box
                                    position="absolute"
                                    top="4"
                                    right="4"
                                    bg="brand.500"
                                    color="white"
                                    borderRadius="full"
                                    p="1.5"
                                    boxShadow="md"
                                    zIndex={1}
                                  >
                                    <LuCheck size={16} />
                                  </Box>
                                )}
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

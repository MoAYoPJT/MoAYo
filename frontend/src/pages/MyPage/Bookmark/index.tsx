import { useEffect, useMemo, useRef, useState } from 'react';
import {
  Box,
  Flex,
  Text,
  VStack,
  Stack,
  Spinner,
  Center,
  Button,
  Separator,
} from '@chakra-ui/react';
import MyPageSidebar from '@/components/features/mypage/MyPageSidebar';
import AnnouncementCard from '@/components/common/card/AnnouncementCard';
import {
  getBookmarks,
  type BookmarkItem,
  deleteBookmark,
} from '@/api/bookmark';
import { useNavigate } from 'react-router-dom';
import CommonPagination from '@/components/common/pagination/Pagination';
import { getAnnouncementDetail } from '@/api/announcements';
import { toaster } from '@/components/ui/toaster';
import { FiBookmark } from 'react-icons/fi';

const PAGE_SIZE = 12;

type BookmarkCardItem = BookmarkItem & {
  locationText?: string | null;
  summaryText?: string | null;
};

const summarizeContent = (content: string | null): string | null => {
  if (!content) return null;
  const normalized = content
    .replace(/\r?\n+/g, ' ')
    .replace(/\s+/g, ' ')
    .trim();
  if (!normalized) return null;
  return normalized.length > 120
    ? `${normalized.slice(0, 120)}...`
    : normalized;
};

const BookmarkPage = () => {
  const [bookmarks, setBookmarks] = useState<BookmarkCardItem[]>([]);
  const [page, setPage] = useState(1);
  const [total, setTotal] = useState(0);
  const [isInitialLoading, setIsInitialLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);
  const [deletingId, setDeletingId] = useState<number | null>(null);

  const navigate = useNavigate();
  const detailCacheRef = useRef(
    new Map<number, { location: string | null; summary: string | null }>()
  );

  const fetchBookmarks = async (nextPage: number) => {
    try {
      if (nextPage === 1) {
        setIsInitialLoading(true);
      }
      const response = await getBookmarks(nextPage, PAGE_SIZE);
      const meta = response.meta ?? {
        page: response.page ?? nextPage,
        page_size: response.size ?? PAGE_SIZE,
        total: response.total ?? response.bookmarks.length,
      };
      const enriched = await Promise.all(
        response.bookmarks.map(async (bookmark) => {
          const cached = detailCacheRef.current.get(bookmark.announcement_id);
          if (cached) {
            return {
              ...bookmark,
              locationText: cached.location,
              summaryText: bookmark.summary ?? cached.summary,
            };
          }
          try {
            const detail = await getAnnouncementDetail(
              bookmark.announcement_id
            );
            const summary = summarizeContent(detail.content_text ?? null);
            const location = detail.location ?? null;
            detailCacheRef.current.set(bookmark.announcement_id, {
              location,
              summary,
            });
            return {
              ...bookmark,
              locationText: location,
              summaryText: bookmark.summary ?? summary,
            };
          } catch (detailError) {
            console.error('북마크 상세 정보 조회 실패:', detailError);
            return {
              ...bookmark,
              locationText: null,
              summaryText: null,
            };
          }
        })
      );
      setBookmarks(enriched);
      setTotal(meta.total);
      setPage(meta.page);
      setError(null);
    } catch (err) {
      console.error('북마크 조회 실패:', err);
      setError('북마크 정보를 불러오지 못했습니다. 잠시 후 다시 시도해주세요.');
    } finally {
      setIsInitialLoading(false);
    }
  };

  useEffect(() => {
    fetchBookmarks(1);
  }, []);

  const totalPages = useMemo(() => Math.ceil(total / PAGE_SIZE), [total]);

  const computeNextPage = (currentPage: number, remainingTotal: number) => {
    if (remainingTotal <= 0) {
      return 1;
    }
    const maxPage = Math.ceil(remainingTotal / PAGE_SIZE);
    return Math.min(currentPage, maxPage);
  };

  const formatPostedAt = (dateString: string | null) => {
    if (!dateString) return '등록일 미상';
    const date = new Date(dateString);
    if (Number.isNaN(date.getTime())) {
      return '등록일 미상';
    }
    const year = date.getFullYear();
    const month = String(date.getMonth() + 1).padStart(2, '0');
    const day = String(date.getDate()).padStart(2, '0');
    return `${year}.${month}.${day}`;
  };

  const handleDelete = async (announcementId: number) => {
    setDeletingId(announcementId);
    try {
      await deleteBookmark(announcementId);
      const newTotal = Math.max(total - 1, 0);
      const nextPage = computeNextPage(page, newTotal);
      await fetchBookmarks(nextPage);
      toaster.create({
        title: '북마크 해제 완료',
        description: '선택한 공지사항을 북마크에서 삭제했습니다.',
        type: 'success',
        meta: { closable: true },
      });
    } catch (err) {
      console.error('북마크 해제 실패:', err);
      toaster.create({
        title: '북마크 해제 실패',
        description: '북마크를 해제하지 못했습니다. 잠시 후 다시 시도해주세요.',
        type: 'error',
        meta: { closable: true },
      });
    } finally {
      setDeletingId(null);
    }
  };

  return (
    <Flex minH="100vh" bg="white">
      <MyPageSidebar />

      <Box flex={1} py={8} px={12} bg="white">
        <Box maxW="960px" mx="auto">
          <Flex
            align="center"
            justify="space-between"
            flexWrap="wrap"
            gap={4}
            mb={4}
          >
            <Text fontSize="2xl" fontWeight="bold" mb={0} whiteSpace="nowrap">
              북마크한 공지사항
              <Text fontSize="2xl" fontWeight="medium" mb={0} as="span">
                을 확인하세요
              </Text>
            </Text>
          </Flex>
          <Separator mb={8} borderColor="gray.400" borderWidth="1px" />

          {isInitialLoading ? (
            <Center py={20}>
              <Spinner size="lg" color="brand.500" />
            </Center>
          ) : error ? (
            <Center py={20}>
              <VStack gap={4}>
                <Text color="gray.600">{error}</Text>
                <Button
                  variant="solid"
                  colorPalette="brand"
                  onClick={() => fetchBookmarks(1)}
                >
                  다시 시도
                </Button>
              </VStack>
            </Center>
          ) : bookmarks.length === 0 ? (
            <Center
              py={20}
              border="1px"
              borderColor="gray.200"
              borderRadius="lg"
              bg="white"
            >
              <VStack gap={3}>
                <Text fontSize="lg" fontWeight="bold">
                  저장된 북마크가 없습니다
                </Text>
                <Text color="gray.600" fontSize="sm">
                  관심 있는 공지사항을 북마크하면 이곳에서 바로 확인할 수
                  있어요.
                </Text>
              </VStack>
            </Center>
          ) : (
            <VStack align="stretch" gap={6}>
              <Stack gap={4}>
                {bookmarks.map((bookmark) => (
                  <Flex
                    key={bookmark.announcement_id}
                    gap={4}
                    align="flex-start"
                    flexWrap="wrap"
                  >
                    <VStack align="center" gap={3} minW="40px" pt={4}>
                      <Box
                        as="button"
                        aria-label="북마크 해제"
                        bg="transparent"
                        border="none"
                        outline="none"
                        color="brand.500"
                        cursor={
                          deletingId === bookmark.announcement_id
                            ? 'not-allowed'
                            : 'pointer'
                        }
                        px={0}
                        py={0}
                        _hover={{ color: 'brand.600' }}
                        _active={{ color: 'brand.700' }}
                        _focus={{ outline: 'none' }}
                        _focusVisible={{ outline: 'none' }}
                        onClick={() =>
                          deletingId === bookmark.announcement_id
                            ? undefined
                            : handleDelete(bookmark.announcement_id)
                        }
                      >
                        {deletingId === bookmark.announcement_id ? (
                          <Spinner size="sm" color="brand.500" />
                        ) : (
                          <FiBookmark
                            size={22}
                            fill="currentColor"
                            color="currentColor"
                          />
                        )}
                      </Box>
                    </VStack>
                    <Box flex="1" minW="0">
                      <AnnouncementCard
                        title={bookmark.title ?? '제목 없음'}
                        content={bookmark.summaryText ?? undefined}
                        date={formatPostedAt(bookmark.posted_at ?? null)}
                        source={bookmark.locationText ?? undefined}
                        thumbnailUrl={bookmark.thumbnail_url ?? undefined}
                        onClick={() =>
                          navigate(
                            `/${bookmark.announcement_type?.toLowerCase()}/${
                              bookmark.announcement_id
                            }`
                          )
                        }
                      />
                    </Box>
                  </Flex>
                ))}
              </Stack>
            </VStack>
          )}
          {totalPages > 1 && (
            <Center py={6}>
              <CommonPagination
                count={total}
                pageSize={PAGE_SIZE}
                page={page}
                onPageChange={(nextPage) => fetchBookmarks(nextPage)}
              />
            </Center>
          )}
        </Box>
      </Box>
    </Flex>
  );
};

export default BookmarkPage;

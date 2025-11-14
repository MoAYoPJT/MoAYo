import { useEffect, useMemo, useState } from 'react';
import type { KeyboardEvent } from 'react';
import {
  Box,
  Flex,
  Text,
  Spinner,
  HStack,
  Separator,
  Badge,
} from '@chakra-ui/react';
import {
  getNotifications,
  markNotificationsRead,
  type NotificationItem,
} from '@/api/notifications';
import { toaster } from '@/components/ui/toaster';
import { useNavigate } from 'react-router-dom';
import CommonPagination from '@/components/common/pagination/Pagination';
import BaseButton from '@/components/common/basebutton/BaseButton';

const PAGE_SIZE = 10;

const formatRelativeTime = (isoString: string): string => {
  const target = new Date(isoString);
  if (Number.isNaN(target.getTime())) return '';

  const now = Date.now();
  const diff = now - target.getTime();

  const minute = 60 * 1000;
  const hour = 60 * minute;
  const day = 24 * hour;
  const month = 30 * day;

  if (diff < minute) {
    return '방금 전';
  }
  if (diff < hour) {
    const minutes = Math.floor(diff / minute);
    return `${minutes}분 전`;
  }
  if (diff < day) {
    const hours = Math.floor(diff / hour);
    return `${hours}시간 전`;
  }
  if (diff < month) {
    const days = Math.floor(diff / day);
    return `${days}일 전`;
  }

  const year = target.getFullYear();
  const monthNum = target.getMonth() + 1;
  const date = target.getDate();
  return `${year}년 ${monthNum}월 ${date}일`;
};

const NotificationsPage = () => {
  const [notifications, setNotifications] = useState<NotificationItem[]>([]);
  const [isLoading, setIsLoading] = useState(true);
  const [isMarking, setIsMarking] = useState(false);
  const [currentPage, setCurrentPage] = useState(1);
  const navigate = useNavigate();

  const unreadNotifications = useMemo(
    () =>
      notifications.filter((notification) => notification.status !== 'read'),
    [notifications]
  );

  useEffect(() => {
    const fetchNotifications = async () => {
      try {
        setIsLoading(true);
        const response = await getNotifications();
        setNotifications(response.notifications);
      } catch (error) {
        console.error('알림 조회 실패:', error);
        toaster.create({
          title: '알림 조회 실패',
          description: '알림 목록을 불러오는데 실패했습니다.',
          type: 'error',
          meta: { closable: true },
        });
      } finally {
        setIsLoading(false);
      }
    };

    fetchNotifications();
  }, []);

  const sortedNotifications = useMemo(() => {
    return [...notifications].sort(
      (a, b) =>
        new Date(b.created_at).getTime() - new Date(a.created_at).getTime()
    );
  }, [notifications]);

  const pageCount = useMemo(() => {
    if (sortedNotifications.length === 0) return 0;
    return Math.ceil(sortedNotifications.length / PAGE_SIZE);
  }, [sortedNotifications]);

  useEffect(() => {
    if (pageCount === 0) {
      setCurrentPage(1);
      return;
    }
    if (currentPage > pageCount) {
      setCurrentPage(pageCount);
    }
  }, [currentPage, pageCount]);

  const paginatedNotifications = useMemo(() => {
    const start = (currentPage - 1) * PAGE_SIZE;
    return sortedNotifications.slice(start, start + PAGE_SIZE);
  }, [currentPage, sortedNotifications]);

  const markNotificationsAsRead = async (
    ids: number[],
    options?: { silent?: boolean }
  ) => {
    if (ids.length === 0) return;

    const silent = options?.silent ?? false;

    if (!silent) setIsMarking(true);
    try {
      const response = await markNotificationsRead(ids);
      setNotifications((prev) =>
        prev.map((notification) =>
          response.marked_notification_ids.includes(notification.id)
            ? { ...notification, status: 'read' }
            : notification
        )
      );
      if (!silent) {
        toaster.create({
          title: '알림을 읽음 처리했습니다',
          description: `${response.marked_notification_ids.length}개의 알림이 읽음 처리되었습니다.`,
          type: 'success',
          meta: { closable: true },
        });
      }
    } catch (error) {
      console.error('알림 읽음 처리 실패:', error);
      if (!silent) {
        toaster.create({
          title: '알림 읽음 처리 실패',
          description: '알림을 읽음 처리하는 중 문제가 발생했습니다.',
          type: 'error',
          meta: { closable: true },
        });
      }
      throw error;
    } finally {
      if (!silent) setIsMarking(false);
    }
  };

  const handleNotificationOpen = async (notification: NotificationItem) => {
    if (notification.status !== 'read') {
      try {
        await markNotificationsAsRead([notification.id], { silent: true });
      } catch (error) {
        console.error('알림 읽음 처리 실패:', error);
        toaster.create({
          title: '알림 읽음 처리 실패',
          description: '알림을 읽음 처리하는 중 문제가 발생했습니다.',
          type: 'error',
          meta: { closable: true },
        });
      }
    }

    if (notification.announcement_id) {
      navigate(`/notice/${notification.announcement_id}`);
    }
  };

  const handleNotificationKeyDown = async (
    event: KeyboardEvent<HTMLDivElement>,
    notification: NotificationItem
  ) => {
    if (event.key === 'Enter' || event.key === ' ') {
      event.preventDefault();
      await handleNotificationOpen(notification);
    }
  };

  const renderNotification = (notification: NotificationItem) => {
    const { announcement_title, keyword_name, created_at, status } =
      notification;
    const isUnread = status !== 'read';

    return (
      <Flex
        key={notification.id}
        align="center"
        justify="space-between"
        gap={4}
        py={{ base: 3, md: 4 }}
        borderBottom="1px solid"
        borderColor="gray.100"
        opacity={isUnread ? 1 : 0.35}
      >
        <Box
          flex={1}
          minW={0}
          role="button"
          tabIndex={0}
          onClick={() => handleNotificationOpen(notification)}
          onKeyDown={(event) => handleNotificationKeyDown(event, notification)}
          cursor="pointer"
          _hover={{ bg: 'gray.50' }}
          borderRadius="md"
          px={2}
          py={2}
          css={{
            outline: '0px solid transparent !important',
            '&:focus': {
              outline: '0px solid transparent !important',
              boxShadow: '0 0 0 0 transparent !important',
            },
            '&:focus-visible': {
              outline: '0px solid transparent !important',
              boxShadow: '0 0 0 0 transparent !important',
            },
          }}
        >
          <HStack align="center" gap={3} minW={0}>
            <Text
              fontWeight="semibold"
              color="gray.800"
              fontSize="md"
              flexShrink={0}
            >
              {announcement_title || '알림 상세 정보가 없습니다.'}
            </Text>
            {keyword_name && (
              <Badge
                colorPalette="gray"
                fontSize="xs"
                px={2}
                py={1}
                borderRadius="full"
              >
                {keyword_name}
              </Badge>
            )}
          </HStack>
        </Box>
        <Text fontSize="sm" color="gray.500" minW="80px" textAlign="right">
          {formatRelativeTime(created_at)}
        </Text>
      </Flex>
    );
  };

  return (
    <Flex direction="column" minH="100vh" bg="white" px="pageX" py="10">
      <Box maxW="960px" mx="auto" w="full">
        <HStack justify="space-between" align="center" mb="4">
          <Text
            fontSize={{ base: 'lg', md: '2xl' }}
            fontWeight="bold"
            color="gray.900"
          >
            알림함
          </Text>
          <BaseButton
            size="sm"
            variant="ghost"
            bg="white"
            color="gray.600"
            border="1px solid"
            borderColor="gray.200"
            _hover={{ bg: 'white', borderColor: 'gray.300' }}
            _active={{ bg: 'gray.50', borderColor: 'gray.300' }}
            disabled={unreadNotifications.length === 0 || isMarking}
            onClick={() =>
              markNotificationsAsRead(
                unreadNotifications.map((item) => item.id)
              )
            }
            loading={isMarking}
            w="auto"
          >
            전체 읽음 처리
          </BaseButton>
        </HStack>
        <Separator mb="6" borderColor="gray.200" borderWidth="1px" />

        {isLoading ? (
          <Flex justify="center" align="center" minH="200px">
            <Spinner size="lg" color="orange.500" />
          </Flex>
        ) : sortedNotifications.length === 0 ? (
          <Flex
            direction="column"
            align="center"
            justify="center"
            minH="240px"
            bg="white"
            borderRadius="lg"
            border="1px solid"
            borderColor="gray.100"
            px={6}
            py={12}
            textAlign="center"
          >
            <Text fontSize="lg" fontWeight="medium" color="gray.700">
              아직 받은 알림이 없습니다.
            </Text>
            <Text fontSize="sm" color="gray.500" mt={2}>
              키워드를 설정하면 관련 알림을 받아볼 수 있어요.
            </Text>
          </Flex>
        ) : (
          <Box
            border="1px solid"
            borderColor="gray.100"
            borderRadius="lg"
            bg="white"
          >
            {paginatedNotifications.map((notification, index) => (
              <Box key={notification.id ?? index} px={{ base: 4, md: 6 }}>
                {renderNotification(notification)}
              </Box>
            ))}
          </Box>
        )}

        {pageCount > 1 && (
          <Flex justify="center" mt={6}>
            <CommonPagination
              count={sortedNotifications.length}
              pageSize={PAGE_SIZE}
              page={currentPage}
              onPageChange={setCurrentPage}
            />
          </Flex>
        )}
      </Box>
    </Flex>
  );
};

export default NotificationsPage;

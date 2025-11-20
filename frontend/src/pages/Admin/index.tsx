import {
  Box,
  Container,
  VStack,
  Text,
  Card,
  Grid,
  Spinner,
  Flex,
} from '@chakra-ui/react';
import { LuFileText, LuGlobe, LuClock } from 'react-icons/lu';
import { useEffect, useState } from 'react';
import { Link as RouterLink } from 'react-router-dom';
import { getDashboardStats } from '@/api/crawling';
import type { DashboardStatsResponse } from '@/api/crawling';

const AdminPage = () => {
  const [stats, setStats] = useState<DashboardStatsResponse | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    const fetchStats = async () => {
      try {
        setLoading(true);
        const data = await getDashboardStats();
        setStats(data);
        setError(null);
      } catch (err) {
        console.error('대시보드 통계 조회 실패:', err);
        setError('데이터를 불러오는데 실패했습니다.');
      } finally {
        setLoading(false);
      }
    };

    fetchStats();
  }, []);

  const formatTime = (hour: number, minute: number) => {
    const h = hour.toString().padStart(2, '0');
    const m = minute.toString().padStart(2, '0');
    return `${h}:${m}`;
  };

  const getStatusText = (status: string | null) => {
    switch (status) {
      case 'success':
        return '성공';
      case 'failed':
        return '실패';
      case 'running':
        return '진행 중';
      default:
        return '알 수 없음';
    }
  };

  const adminStats = [
    {
      title: '크롤링 중인 사이트 수',
      value: stats?.total_sites?.toLocaleString() || '0',
      icon: LuGlobe,
      color: 'blue',
      linkText: '크롤링 중인 사이트 보러가기',
      linkPath: '/admin/crawling',
    },
    {
      title: '다음 스케줄',
      value: stats?.next_schedule
        ? `${stats.next_schedule.region_pattern} ${formatTime(
            stats.next_schedule.hour,
            stats.next_schedule.minute
          )}`
        : '없음',
      icon: LuClock,
      color: 'green',
      linkText: '크롤링 스케줄 보러가기',
      linkPath: '/admin/crawling-schedule',
    },
    {
      title: '최근 크롤링 상태',
      value: stats?.latest_crawl_log?.status
        ? getStatusText(stats.latest_crawl_log.status)
        : '없음',
      description: stats?.latest_crawl_log?.crawling_site_name || null,
      icon: LuFileText,
      color: 'purple',
      linkText: '크롤링 로그 보러가기',
      linkPath: '/admin/crawl-logs',
    },
  ];

  if (loading) {
    return (
      <Box minH="100vh" bg="gray.50" p={{ base: '4', md: '6' }}>
        <Container maxW="7xl">
          <VStack gap="8" align="center" justify="center" minH="50vh">
            <Spinner size="xl" color="blue.500" />
            <Text color="gray.600">데이터를 불러오는 중...</Text>
          </VStack>
        </Container>
      </Box>
    );
  }

  if (error) {
    return (
      <Box minH="100vh" bg="gray.50" p={{ base: '4', md: '6' }}>
        <Container maxW="7xl">
          <VStack gap="8" align="center" justify="center" minH="50vh">
            <Text color="red.500">{error}</Text>
          </VStack>
        </Container>
      </Box>
    );
  }

  return (
    <Box minH="100vh" bg="gray.50" p={{ base: '4', md: '6' }}>
      <Container maxW="7xl">
        <VStack gap="8" align="stretch">
          {/* 페이지 헤더 */}
          <Box>
            <Text fontSize="3xl" fontWeight="bold" color="gray.900" mb="2">
              관리자 대시보드
            </Text>
            <Text color="gray.600">서비스 현황을 한눈에 확인하세요</Text>
          </Box>

          {/* 통계 카드 */}
          <Grid
            templateColumns={{
              base: '1fr',
              md: 'repeat(auto-fit, minmax(290px, 300px))',
              lg: 'repeat(auto-fit, minmax(310px, 320px))',
            }}
            gap="6"
            justifyContent="start"
          >
            {adminStats.map((stat, index) => (
              <Card.Root
                key={index}
                variant="elevated"
                p="6"
                _hover={{ shadow: 'lg' }}
                transition="all 0.2s"
                h="100%"
                position="relative"
              >
                <Flex direction="row" justify="space-between" h="100%">
                  {/* 왼쪽: 텍스트 영역 */}
                  <VStack
                    gap="2"
                    align="start"
                    flex="1"
                    justify="space-between"
                  >
                    <VStack
                      gap="2"
                      align="start"
                      flex={stat.description ? '0' : '1'}
                      justify={stat.description ? 'flex-start' : 'center'}
                      w="100%"
                    >
                      <Text fontSize="sm" color="gray.600">
                        {stat.title}
                      </Text>
                      <Text fontSize="4xl" fontWeight="bold" color="gray.900">
                        {stat.value}
                      </Text>
                      {stat.description && (
                        <Text fontSize="sm" color="gray.500">
                          {stat.description}
                        </Text>
                      )}
                    </VStack>

                    {/* 하단: 링크 */}
                    <RouterLink
                      to={stat.linkPath}
                      style={{ textDecoration: 'none' }}
                    >
                      <Text
                        fontSize="sm"
                        color={`${stat.color}.600`}
                        _hover={{
                          color: `${stat.color}.700`,
                          textDecoration: 'underline',
                        }}
                        cursor="pointer"
                      >
                        {stat.linkText}
                      </Text>
                    </RouterLink>
                  </VStack>

                  {/* 오른쪽: 아이콘 */}
                  <Flex align="center" justify="center" ml="4">
                    <stat.icon
                      size="80px"
                      color={`var(--chakra-colors-${stat.color}-600)`}
                    />
                  </Flex>
                </Flex>
              </Card.Root>
            ))}
          </Grid>
        </VStack>
      </Container>
    </Box>
  );
};

export default AdminPage;

import { useState, useEffect } from 'react';
import {
  Box,
  Container,
  VStack,
  Text,
  Card,
  Grid,
  Spinner,
  Flex,
  Heading,
} from '@chakra-ui/react';
import BaseButton from '@/components/common/basebutton/BaseButton';
import TimeInput from '@/components/common/input/TimeInput';
import { toaster } from '@/components/ui/toaster';
import {
  getCrawlingSchedules,
  updateCrawlingSchedules,
  type CrawlingScheduleItem,
  type CrawlingScheduleUpdateRequest,
} from '@/api/crawling';
import { LuSave } from 'react-icons/lu';

const CrawlingSchedulePage = () => {
  const [schedules, setSchedules] = useState<CrawlingScheduleItem[]>([]);
  const [loading, setLoading] = useState(true);
  const [saving, setSaving] = useState(false);

  useEffect(() => {
    loadSchedules();
  }, []);

  const loadSchedules = async () => {
    setLoading(true);
    try {
      const response = await getCrawlingSchedules();
      setSchedules(response.schedules);
    } catch (error) {
      console.error('크롤링 스케줄 조회 실패:', error);
      toaster.error({
        title: '오류',
        description: '크롤링 스케줄을 불러오는데 실패했습니다.',
      });
    } finally {
      setLoading(false);
    }
  };

  const handleUpdateTime = (index: number, hour: number, minute: number) => {
    const updated = [...schedules];
    updated[index] = {
      ...updated[index],
      hour,
      minute,
    };
    setSchedules(updated);
  };

  const handleSave = async () => {
    setSaving(true);
    try {
      const request: CrawlingScheduleUpdateRequest = {
        schedules,
      };
      await updateCrawlingSchedules(request);
      toaster.success({
        title: '성공',
        description: '크롤링 스케줄이 저장되었습니다.',
      });
      await loadSchedules();
    } catch (error) {
      console.error('크롤링 스케줄 저장 실패:', error);
      toaster.error({
        title: '오류',
        description: '크롤링 스케줄 저장에 실패했습니다.',
      });
    } finally {
      setSaving(false);
    }
  };

  if (loading) {
    return (
      <Box
        minH="100vh"
        bg="gray.50"
        display="flex"
        alignItems="center"
        justifyContent="center"
      >
        <VStack gap="4">
          <Spinner size="xl" color="blue.600" />
          <Text color="gray.600">로딩 중...</Text>
        </VStack>
      </Box>
    );
  }

  return (
    <Box minH="100vh" bg="gray.50" p={{ base: '4', md: '6' }}>
      <Container maxW="7xl">
        <VStack align="stretch" gap={6}>
          {/* 헤더 */}
          <Flex justify="space-between" align="center">
            <Heading fontSize="xl" fontWeight="bold">
              크롤링 스케줄 관리
            </Heading>
            <BaseButton
              onClick={handleSave}
              loading={saving}
              loadingText="저장 중..."
              w="auto"
            >
              <LuSave /> 저장
            </BaseButton>
          </Flex>

          {/* 스케줄 카드 그리드 */}
          {schedules.length === 0 ? (
            <Card.Root variant="elevated">
              <Box textAlign="center" py="12" color="gray.500">
                등록된 스케줄이 없습니다.
              </Box>
            </Card.Root>
          ) : (
            <Grid
              templateColumns={{
                base: 'repeat(2, 1fr)',
                md: 'repeat(3, 1fr)',
                lg: 'repeat(4, 1fr)',
                xl: 'repeat(4, 1fr)',
              }}
              gap={10}
            >
              {schedules.map((schedule, index) => (
                <Card.Root
                  key={index}
                  variant="elevated"
                  p={3}
                  _hover={{ shadow: 'lg', transform: 'translateY(-2px)' }}
                  transition="all 0.2s"
                >
                  <VStack gap={3} align="stretch">
                    {/* 지역 이름 - 카드 제목 */}
                    <Box
                      display="flex"
                      alignItems="center"
                      justifyContent="center"
                      pb={2}
                      borderBottom="1px solid"
                      borderColor="gray.300"
                    >
                      <Text
                        fontWeight="bold"
                        fontSize={{ base: 'lg', md: 'xl' }}
                        color="gray.800"
                        textAlign="center"
                      >
                        {schedule.region_pattern}
                      </Text>
                    </Box>
                    {/* 시간 입력 */}
                    <Box
                      display="flex"
                      alignItems="center"
                      justifyContent="center"
                      pt={2}
                    >
                      <TimeInput
                        hour={schedule.hour}
                        minute={schedule.minute}
                        onHourChange={(hour) =>
                          handleUpdateTime(index, hour, schedule.minute)
                        }
                        onMinuteChange={(minute) =>
                          handleUpdateTime(index, schedule.hour, minute)
                        }
                      />
                    </Box>
                  </VStack>
                </Card.Root>
              ))}
            </Grid>
          )}
        </VStack>
      </Container>
    </Box>
  );
};

export default CrawlingSchedulePage;

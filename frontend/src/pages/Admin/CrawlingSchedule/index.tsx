import React, { useState, useEffect } from 'react';
import {
  Box,
  Container,
  VStack,
  HStack,
  Text,
  Card,
  Table,
  Badge,
  Spinner,
  Flex,
  Heading,
  Switch,
  Input,
  NativeSelect,
  IconButton,
} from '@chakra-ui/react';
import BaseButton from '@/components/common/basebutton/BaseButton';
import { toaster } from '@/components/ui/toaster';
import {
  getCrawlingSchedules,
  updateCrawlingSchedules,
  type CrawlingScheduleItem,
  type CrawlingScheduleUpdateRequest,
} from '@/api/crawling';
import { LuPlus, LuTrash2, LuSave } from 'react-icons/lu';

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

  const handleAddSchedule = () => {
    setSchedules([
      ...schedules,
      {
        region_pattern: '',
        hour: 0,
        minute: 0,
        enabled: true,
      },
    ]);
  };

  const handleDeleteSchedule = (index: number) => {
    setSchedules(schedules.filter((_, i) => i !== index));
  };

  const handleUpdateSchedule = (
    index: number,
    field: keyof CrawlingScheduleItem,
    value: string | number | boolean
  ) => {
    const updated = [...schedules];
    updated[index] = {
      ...updated[index],
      [field]: value,
    };
    setSchedules(updated);
  };

  const handleSave = async () => {
    // 유효성 검사
    for (const schedule of schedules) {
      if (!schedule.region_pattern.trim()) {
        toaster.error({
          title: '오류',
          description: '지역 패턴을 입력해주세요.',
        });
        return;
      }
      if (schedule.hour < 0 || schedule.hour > 23) {
        toaster.error({
          title: '오류',
          description: '시간은 0-23 사이의 값이어야 합니다.',
        });
        return;
      }
      if (schedule.minute < 0 || schedule.minute > 59) {
        toaster.error({
          title: '오류',
          description: '분은 0-59 사이의 값이어야 합니다.',
        });
        return;
      }
    }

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
      <Container maxW="container.xl" py={8}>
        <Flex justify="center" align="center" minH="400px">
          <Spinner size="xl" />
        </Flex>
      </Container>
    );
  }

  return (
    <Container maxW="container.xl" py={8}>
      <VStack align="stretch" gap={6}>
        {/* 헤더 */}
        <Flex justify="space-between" align="center">
          <Heading size="lg">크롤링 스케줄 관리</Heading>
          <HStack gap={2}>
            <BaseButton
              leftIcon={<LuPlus />}
              onClick={handleAddSchedule}
              variant="outline"
            >
              스케줄 추가
            </BaseButton>
            <BaseButton
              leftIcon={<LuSave />}
              onClick={handleSave}
              isLoading={saving}
              loadingText="저장 중..."
            >
              저장
            </BaseButton>
          </HStack>
        </Flex>

        {/* 스케줄 테이블 */}
        <Card>
          <Table.Root>
            <Table.Header>
              <Table.Row>
                <Table.ColumnHeader>지역 패턴</Table.ColumnHeader>
                <Table.ColumnHeader>시간</Table.ColumnHeader>
                <Table.ColumnHeader>분</Table.ColumnHeader>
                <Table.ColumnHeader>활성화</Table.ColumnHeader>
                <Table.ColumnHeader>작업</Table.ColumnHeader>
              </Table.Row>
            </Table.Header>
            <Table.Body>
              {schedules.length === 0 ? (
                <Table.Row>
                  <Table.Cell colSpan={5} textAlign="center" py={8}>
                    <Text color="gray.500">등록된 스케줄이 없습니다.</Text>
                  </Table.Cell>
                </Table.Row>
              ) : (
                schedules.map((schedule, index) => (
                  <Table.Row key={index}>
                    <Table.Cell>
                      <Input
                        value={schedule.region_pattern}
                        onChange={(e) =>
                          handleUpdateSchedule(
                            index,
                            'region_pattern',
                            e.target.value
                          )
                        }
                        placeholder="예: 서울"
                        size="sm"
                      />
                    </Table.Cell>
                    <Table.Cell>
                      <NativeSelect.Root size="sm">
                        <NativeSelect.Field
                          value={schedule.hour.toString()}
                          onChange={(e) =>
                            handleUpdateSchedule(
                              index,
                              'hour',
                              parseInt(e.target.value)
                            )
                          }
                        >
                          {Array.from({ length: 24 }, (_, i) => (
                            <option key={i} value={i.toString()}>
                              {i.toString().padStart(2, '0')}시
                            </option>
                          ))}
                        </NativeSelect.Field>
                      </NativeSelect.Root>
                    </Table.Cell>
                    <Table.Cell>
                      <NativeSelect.Root size="sm">
                        <NativeSelect.Field
                          value={schedule.minute.toString()}
                          onChange={(e) =>
                            handleUpdateSchedule(
                              index,
                              'minute',
                              parseInt(e.target.value)
                            )
                          }
                        >
                          {Array.from({ length: 60 }, (_, i) => (
                            <option key={i} value={i.toString()}>
                              {i.toString().padStart(2, '0')}분
                            </option>
                          ))}
                        </NativeSelect.Field>
                      </NativeSelect.Root>
                    </Table.Cell>
                    <Table.Cell>
                      <Switch
                        checked={schedule.enabled}
                        onCheckedChange={(e) =>
                          handleUpdateSchedule(index, 'enabled', e.checked)
                        }
                      />
                    </Table.Cell>
                    <Table.Cell>
                      <IconButton
                        aria-label="삭제"
                        icon={<LuTrash2 />}
                        variant="ghost"
                        colorScheme="red"
                        onClick={() => handleDeleteSchedule(index)}
                      />
                    </Table.Cell>
                  </Table.Row>
                ))
              )}
            </Table.Body>
          </Table.Root>
        </Card>

        {/* 안내 메시지 */}
        <Box p={4} bg="blue.50" borderRadius="md">
          <Text fontSize="sm" color="gray.700">
            <strong>안내:</strong> 크롤링 스케줄은 지역 패턴별로 설정할 수 있습니다.
            시간과 분을 설정하여 해당 지역의 크롤링이 실행될 시각을 지정하세요.
            활성화된 스케줄만 실행됩니다.
          </Text>
        </Box>
      </VStack>
    </Container>
  );
};

export default CrawlingSchedulePage;


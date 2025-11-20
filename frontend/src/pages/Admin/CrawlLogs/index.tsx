import { useState, useEffect, useCallback } from 'react';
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
  Input,
  InputGroup,
  Heading,
  IconButton,
} from '@chakra-ui/react';
import CommonPagination from '@/components/common/pagination/Pagination';
import Dropdown from '@/components/common/dropdown/Dropdown';
import BaseButton from '@/components/common/basebutton/BaseButton';
import { toaster } from '@/components/ui/toaster';
import {
  getCrawlLogs,
  type CrawlLogItem,
  type CrawlLogQueryParams,
  type CrawlLogSearchField,
} from '@/api/crawling';
import { LuSearch, LuChevronsLeft, LuChevronsRight } from 'react-icons/lu';

const CrawlLogsPage = () => {
  const [logs, setLogs] = useState<CrawlLogItem[]>([]);
  const [loading, setLoading] = useState(true);
  const [currentPage, setCurrentPage] = useState(1);
  const [total, setTotal] = useState(0);
  const pageSize = 20;

  // 필터 상태 (입력용)
  const [levelFilter, setLevelFilter] = useState<string>('');
  const [keyword, setKeyword] = useState(''); // 입력 필드용
  const [searchField, setSearchField] = useState<CrawlLogSearchField>('ALL');

  // 실제 검색에 사용되는 필터 상태
  const [submittedLevelFilter, setSubmittedLevelFilter] = useState<string>('');
  const [submittedKeyword, setSubmittedKeyword] = useState(''); // 실제 검색에 사용
  const [submittedSearchField, setSubmittedSearchField] =
    useState<CrawlLogSearchField>('ALL');

  const loadLogs = useCallback(async () => {
    setLoading(true);
    try {
      const params: CrawlLogQueryParams = {
        page: currentPage,
        page_size: pageSize,
      };

      if (submittedLevelFilter) {
        params.level = submittedLevelFilter;
      }

      if (submittedKeyword.trim()) {
        params.find = submittedKeyword.trim();
        params.search_field = submittedSearchField;
      }

      const response = await getCrawlLogs(params);
      setLogs(response.items);
      setTotal(response.total);
    } catch (error) {
      console.error('크롤링 로그 로드 실패:', error);
      toaster.create({
        title: '로그 조회 실패',
        description: '크롤링 로그를 불러오는 중 오류가 발생했습니다.',
        type: 'error',
        meta: { closable: true },
      });
    } finally {
      setLoading(false);
    }
  }, [
    currentPage,
    submittedLevelFilter,
    submittedKeyword,
    submittedSearchField,
  ]);

  useEffect(() => {
    loadLogs();
  }, [loadLogs]);

  const handleKeywordChange = useCallback(
    (e: React.ChangeEvent<HTMLInputElement>) => {
      setKeyword(e.target.value);
    },
    []
  );

  const handleKeyPress = useCallback(
    (e: React.KeyboardEvent<HTMLInputElement>) => {
      if (e.key === 'Enter') {
        setSubmittedLevelFilter(levelFilter);
        setSubmittedKeyword(keyword);
        setSubmittedSearchField(searchField);
        setCurrentPage(1);
      }
    },
    [keyword, levelFilter, searchField]
  );

  const handleSearch = useCallback(() => {
    setSubmittedLevelFilter(levelFilter);
    setSubmittedKeyword(keyword);
    setSubmittedSearchField(searchField);
    setCurrentPage(1);
  }, [keyword, levelFilter, searchField]);

  const handleReset = useCallback(() => {
    setLevelFilter('');
    setKeyword('');
    setSearchField('ALL');
    setSubmittedLevelFilter('');
    setSubmittedKeyword('');
    setSubmittedSearchField('ALL');
    setCurrentPage(1);
  }, []);

  const getLevelBadgeColor = (level: string | null) => {
    if (!level) return 'gray';
    const upperLevel = level.toUpperCase();
    if (upperLevel === 'ERROR') return 'red';
    if (upperLevel === 'WARNING') return 'orange';
    if (upperLevel === 'INFO') return 'blue';
    return 'gray';
  };

  const formatDate = (dateString: string) => {
    try {
      const date = new Date(dateString);
      return date.toLocaleString('ko-KR', {
        year: 'numeric',
        month: '2-digit',
        day: '2-digit',
        hour: '2-digit',
        minute: '2-digit',
        second: '2-digit',
      });
    } catch {
      return dateString;
    }
  };

  const totalPages = Math.ceil(total / pageSize);

  if (loading && logs.length === 0) {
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
        {/* Header */}
        <Heading fontSize="xl" fontWeight="bold" mb="6">
          크롤링 로그
        </Heading>

        {/* Filter Bar */}
        <Card.Root variant="elevated" mb="6" p={{ base: '3', md: '4' }}>
          <VStack gap="4" align="stretch">
            <VStack
              gap="4"
              align="stretch"
              display={{ base: 'flex', md: 'none' }}
            >
              {/* 모바일: 가로 배치 (로그 레벨 + 검색 대상) */}
              <HStack gap="4" align="flex-start">
                {/* 로그 레벨 필터 */}
                <Box flex="1">
                  <Text fontSize="sm" fontWeight="medium" mb="2" px="2">
                    로그 레벨
                  </Text>
                  <Dropdown
                    options={[
                      { label: '전체', value: '' },
                      { label: 'INFO', value: 'INFO' },
                      { label: 'WARNING', value: 'WARNING' },
                      { label: 'ERROR', value: 'ERROR' },
                    ]}
                    value={levelFilter ? [levelFilter] : []}
                    onValueChange={(details) =>
                      setLevelFilter(details.value[0] || '')
                    }
                    placeholder="전체"
                    size="sm"
                  />
                </Box>

                {/* 검색 필드 선택 */}
                <Box flex="1">
                  <Text fontSize="sm" fontWeight="medium" mb="2" px="2">
                    검색 대상
                  </Text>
                  <Dropdown
                    options={[
                      { label: '전체', value: 'ALL' },
                      { label: '메시지', value: 'MESSAGE' },
                      { label: '사이트명', value: 'SITE_NAME' },
                    ]}
                    value={[searchField]}
                    onValueChange={(details) =>
                      setSearchField(
                        (details.value[0] || 'ALL') as CrawlLogSearchField
                      )
                    }
                    size="sm"
                  />
                </Box>
              </HStack>

              {/* 검색어 */}
              <Box w="full">
                <Text fontSize="sm" fontWeight="medium" mb="2" px="2">
                  검색어
                </Text>
                <InputGroup startElement={<LuSearch />}>
                  <Input
                    placeholder="검색어를 입력하세요"
                    value={keyword}
                    onChange={handleKeywordChange}
                    onKeyPress={handleKeyPress}
                  />
                </InputGroup>
              </Box>

              {/* 검색 및 초기화 버튼 */}
              <HStack gap="2" w="full">
                <BaseButton
                  onClick={handleReset}
                  variant="outline"
                  size="sm"
                  flex="1"
                >
                  초기화
                </BaseButton>
                <BaseButton
                  onClick={handleSearch}
                  colorPalette="brand"
                  variant="primary"
                  size="sm"
                  flex="1"
                >
                  검색
                </BaseButton>
              </HStack>
            </VStack>

            {/* 데스크톱: 가로 배치 */}
            <HStack
              gap="4"
              flexWrap="wrap"
              display={{ base: 'none', md: 'flex' }}
            >
              {/* 로그 레벨 필터 */}
              <Box minW="150px">
                <Text fontSize="sm" fontWeight="medium" mb="2" px="2">
                  로그 레벨
                </Text>
                <Dropdown
                  options={[
                    { label: '전체', value: '' },
                    { label: 'INFO', value: 'INFO' },
                    { label: 'WARNING', value: 'WARNING' },
                    { label: 'ERROR', value: 'ERROR' },
                  ]}
                  value={levelFilter ? [levelFilter] : []}
                  onValueChange={(details) =>
                    setLevelFilter(details.value[0] || '')
                  }
                  placeholder="전체"
                  size="sm"
                />
              </Box>

              {/* 검색 필드 선택 */}
              <Box minW="150px">
                <Text fontSize="sm" fontWeight="medium" mb="2" px="2">
                  검색 대상
                </Text>
                <Dropdown
                  options={[
                    { label: '전체', value: 'ALL' },
                    { label: '메시지', value: 'MESSAGE' },
                    { label: '사이트명', value: 'SITE_NAME' },
                  ]}
                  value={[searchField]}
                  onValueChange={(details) =>
                    setSearchField(
                      (details.value[0] || 'ALL') as CrawlLogSearchField
                    )
                  }
                  size="sm"
                />
              </Box>

              {/* 검색어 */}
              <Box flex="1" minW="200px">
                <Text fontSize="sm" fontWeight="medium" mb="2" px="2">
                  검색어
                </Text>
                <InputGroup startElement={<LuSearch />}>
                  <Input
                    placeholder="검색어를 입력하세요"
                    value={keyword}
                    onChange={handleKeywordChange}
                    onKeyPress={handleKeyPress}
                  />
                </InputGroup>
              </Box>

              {/* 검색 및 초기화 버튼 */}
              <Box minW="200px">
                <Text
                  fontSize="sm"
                  fontWeight="medium"
                  mb="2"
                  px="2"
                  color="transparent"
                  userSelect="none"
                >
                  레이블
                </Text>
                <HStack gap="2">
                  <BaseButton
                    onClick={handleReset}
                    variant="outline"
                    size="sm"
                    w="auto"
                    flex="1"
                  >
                    초기화
                  </BaseButton>
                  <BaseButton
                    onClick={handleSearch}
                    colorPalette="brand"
                    variant="primary"
                    size="sm"
                    w="auto"
                    flex="1"
                  >
                    검색
                  </BaseButton>
                </HStack>
              </Box>
            </HStack>
          </VStack>
        </Card.Root>

        {/* Table */}
        <Card.Root variant="elevated">
          {logs.length === 0 ? (
            <Box textAlign="center" py="12" color="gray.500">
              {submittedKeyword || submittedLevelFilter
                ? '검색 결과가 없습니다.'
                : '크롤링 로그가 없습니다.'}
            </Box>
          ) : (
            <Table.Root
              variant="outline"
              style={{ tableLayout: 'fixed', width: '100%' }}
              size="md"
            >
              <Table.Header>
                <Table.Row>
                  <Table.ColumnHeader w="8%" textAlign="center">
                    레벨
                  </Table.ColumnHeader>
                  <Table.ColumnHeader w="10%" textAlign="center">
                    상태
                  </Table.ColumnHeader>
                  <Table.ColumnHeader w="20%" textAlign="center">
                    생성 시각
                  </Table.ColumnHeader>
                  <Table.ColumnHeader w="18%">사이트명</Table.ColumnHeader>
                  <Table.ColumnHeader w="44%">메시지</Table.ColumnHeader>
                </Table.Row>
              </Table.Header>
              <Table.Body>
                {logs.map((log) => (
                  <Table.Row key={log.id} _hover={{ bg: 'gray.50' }}>
                    <Table.Cell textAlign="center">
                      <Badge
                        variant="subtle"
                        colorPalette={getLevelBadgeColor(log.level)}
                      >
                        {log.level || '-'}
                      </Badge>
                    </Table.Cell>
                    <Table.Cell textAlign="center">
                      {log.crawl_job_status ? (
                        <Badge
                          variant="subtle"
                          colorPalette={
                            log.crawl_job_status === 'success'
                              ? 'green'
                              : log.crawl_job_status === 'failed'
                              ? 'red'
                              : 'gray'
                          }
                        >
                          {log.crawl_job_status}
                        </Badge>
                      ) : (
                        <Text fontSize="sm" color="gray.400">
                          -
                        </Text>
                      )}
                    </Table.Cell>
                    <Table.Cell textAlign="center">
                      <Text fontSize="sm" color="gray.600">
                        {formatDate(log.created_at)}
                      </Text>
                    </Table.Cell>
                    <Table.Cell>
                      <Text fontSize="sm" fontWeight="medium">
                        {log.crawling_site_name || '-'}
                      </Text>
                    </Table.Cell>
                    <Table.Cell>
                      <Text
                        fontSize="sm"
                        whiteSpace="pre-wrap"
                        wordBreak="break-word"
                      >
                        {log.message}
                      </Text>
                    </Table.Cell>
                  </Table.Row>
                ))}
              </Table.Body>
            </Table.Root>
          )}
        </Card.Root>

        {/* Pagination */}
        {logs.length > 0 && (
          <Flex justify="center" mt="6">
            <HStack gap="2">
              <IconButton
                aria-label="첫 페이지"
                variant="ghost"
                size="sm"
                disabled={currentPage === 1}
                onClick={() => setCurrentPage(1)}
                _focus={{ outline: 'none', boxShadow: 'none' }}
              >
                <LuChevronsLeft />
              </IconButton>
              <CommonPagination
                count={total}
                pageSize={pageSize}
                page={currentPage}
                onPageChange={(page) => setCurrentPage(page)}
              />
              <IconButton
                aria-label="마지막 페이지"
                variant="ghost"
                size="sm"
                disabled={currentPage === totalPages}
                onClick={() => setCurrentPage(totalPages)}
                _focus={{ outline: 'none', boxShadow: 'none' }}
              >
                <LuChevronsRight />
              </IconButton>
            </HStack>
          </Flex>
        )}

        {/* Total Count */}
        {logs.length > 0 && (
          <Flex justify="center" mt="4">
            <Text fontSize="sm" color="gray.600">
              총 {total.toLocaleString()}개의 로그
            </Text>
          </Flex>
        )}
      </Container>
    </Box>
  );
};

export default CrawlLogsPage;

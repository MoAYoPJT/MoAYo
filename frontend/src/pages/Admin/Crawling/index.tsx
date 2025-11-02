import React, { useState, useEffect } from 'react';
import { Link as ChakraLink } from '@chakra-ui/react';
import {
  Box,
  VStack,
  HStack,
  Text,
  Card,
  Table,
  Textarea,
  Badge,
  Spinner,
  Flex,
  IconButton,
  Input,
  InputGroup,
  Checkbox,
  Heading,
  Icon,
} from '@chakra-ui/react';
import BaseButton from '@/components/common/basebutton/BaseButton';
import TextInput from '@/components/common/input/TextInput';
import Modal from '@/components/common/modal/Modal';
import Pagination from '@/components/common/pagination/Pagination';
import { toaster } from '@/components/ui/toaster';
import { getSites } from '@/api/crawling';
import {
  LuPlus,
  LuX,
  LuSearch,
  LuChevronsLeft,
  LuChevronsRight,
  LuPower,
} from 'react-icons/lu';

interface SubUrl {
  name: string;
  url: string;
  isActive?: boolean;
}

interface CrawlSite {
  id: string;
  site_name: string;
  site_url: string;
  site_description: string | null;
  sub_urls: SubUrl[] | null;
  crawl_policy: unknown;
  is_active: boolean;
  created_at: string;
  updated_at: string;
}

const CrawlingPage = () => {
  const [sites, setSites] = useState<CrawlSite[]>([]);
  const [loading, setLoading] = useState(true);
  const [showAddModal, setShowAddModal] = useState(false);
  const [showDetailModal, setShowDetailModal] = useState(false);
  const [selectedSite, setSelectedSite] = useState<CrawlSite | null>(null);
  const [editingSite, setEditingSite] = useState<CrawlSite | null>(null);
  const [formData, setFormData] = useState({
    site_name: '',
    site_url: '',
    site_description: '',
  });
  const [subUrls, setSubUrls] = useState<SubUrl[]>([]);
  const [detailSubUrls, setDetailSubUrls] = useState<SubUrl[]>([]);
  const [selectedSubUrlIndices, setSelectedSubUrlIndices] = useState<number[]>(
    []
  );
  const [selectedAllSubUrls, setSelectedAllSubUrls] = useState(false);
  const [editingSiteUrl, setEditingSiteUrl] = useState('');
  const [newSubUrlName, setNewSubUrlName] = useState('');
  const [newSubUrlAddress, setNewSubUrlAddress] = useState('');
  const [searchQuery, setSearchQuery] = useState('');
  const [selectedSiteIds, setSelectedSiteIds] = useState<string[]>([]);
  const [selectedAll, setSelectedAll] = useState(false);
  const [currentPage, setCurrentPage] = useState(1);
  const pageSize = 10;

  useEffect(() => {
    loadSites();
  }, []);

  const loadSites = async () => {
    try {
      // API 호출 테스트
      const response = await getSites(0, 10);
      console.log('크롤링 사이트 조회 API 응답:', response);
      console.log('사이트 목록:', response.sites);
      console.log('전체 개수:', response.total);
      console.log('현재 페이지:', response.page);
      console.log('페이지 크기:', response.size);

      // Mock 데이터로 대체 (실제 API 연결 전까지)
      const mockSites: CrawlSite[] = [
        {
          id: '1',
          site_name: '진주시청',
          site_url: 'https://www.jinju.go.kr/main.web',
          site_description: '진주시 공식 홈페이지',
          sub_urls: [
            {
              name: '진주축제',
              url: 'https://www.jinju.go.kr/00130/00139/06912.web',
            },
            {
              name: '행사 및 축제',
              url: 'https://www.jinju.go.kr/00130/00139/06912.web',
            },
          ],
          crawl_policy: null,
          is_active: true,
          created_at: '2024-01-01T00:00:00Z',
          updated_at: '2024-01-01T00:00:00Z',
        },
        {
          id: '2',
          site_name: '서울시청',
          site_url: 'https://www.seoul.go.kr',
          site_description: '서울특별시 공식 홈페이지',
          sub_urls: [
            { name: '행사 및 축제', url: 'https://www.seoul.go.kr/festival' },
          ],
          crawl_policy: null,
          is_active: true,
          created_at: '2024-01-02T00:00:00Z',
          updated_at: '2024-01-02T00:00:00Z',
        },
        {
          id: '3',
          site_name: '부산시청',
          site_url: 'https://www.busan.go.kr',
          site_description: '부산광역시 공식 홈페이지',
          sub_urls: [
            { name: '공지사항', url: 'https://www.busan.go.kr/notice' },
            { name: '보도자료', url: 'https://www.busan.go.kr/news' },
          ],
          crawl_policy: null,
          is_active: true,
          created_at: '2024-01-03T00:00:00Z',
          updated_at: '2024-01-03T00:00:00Z',
        },
      ];

      setSites(mockSites);
    } catch (error) {
      console.error('크롤링 사이트 로드 실패:', error);
    } finally {
      setLoading(false);
    }
  };

  // 검색 필터링
  const filteredSites = sites.filter(
    (site) =>
      site.site_name.toLowerCase().includes(searchQuery.toLowerCase()) ||
      site.site_url.toLowerCase().includes(searchQuery.toLowerCase())
  );

  // 페이지네이션 계산
  const totalPages = Math.ceil(filteredSites.length / pageSize);
  const startIndex = (currentPage - 1) * pageSize;
  const endIndex = startIndex + pageSize;
  const paginatedSites = filteredSites.slice(startIndex, endIndex);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();

    try {
      const siteData = {
        site_name: formData.site_name,
        site_url: formData.site_url,
        site_description: formData.site_description || null,
        sub_urls: subUrls.length > 0 ? subUrls : null,
      };

      // Mock 데이터 추가/수정
      if (editingSite) {
        setSites(
          sites.map((site) =>
            site.id === editingSite.id
              ? { ...site, ...siteData, updated_at: new Date().toISOString() }
              : site
          )
        );
        // 수정 성공 토스트
        toaster.create({
          title: '수정성공!',
          type: 'success',
          meta: { closable: true },
        });
      } else {
        const newSite: CrawlSite = {
          id: Date.now().toString(),
          ...siteData,
          crawl_policy: null,
          is_active: true,
          created_at: new Date().toISOString(),
          updated_at: new Date().toISOString(),
        };
        setSites([newSite, ...sites]);
      }

      setFormData({ site_name: '', site_url: '', site_description: '' });
      setSubUrls([]);
      setShowAddModal(false);
      setEditingSite(null);
    } catch (error) {
      console.error('사이트 저장 실패:', error);
      alert('사이트 저장에 실패했습니다.');
    }
  };

  const handleEdit = (site: CrawlSite) => {
    setEditingSite(site);
    setFormData({
      site_name: site.site_name,
      site_url: site.site_url,
      site_description: site.site_description || '',
    });
    setSubUrls(site.sub_urls || []);
    setShowAddModal(true);
  };

  const handleDelete = async (id: string) => {
    if (!confirm('정말 삭제하시겠습니까?')) return;

    try {
      setSites(sites.filter((site) => site.id !== id));
    } catch (error) {
      console.error('사이트 삭제 실패:', error);
      alert('사이트 삭제에 실패했습니다.');
    }
  };

  const handleToggleActive = async (site: CrawlSite) => {
    try {
      setSites(
        sites.map((s) =>
          s.id === site.id
            ? {
                ...s,
                is_active: !s.is_active,
                updated_at: new Date().toISOString(),
              }
            : s
        )
      );
    } catch (error) {
      console.error('상태 변경 실패:', error);
      alert('상태 변경에 실패했습니다.');
    }
  };

  const handleCloseModal = () => {
    setShowAddModal(false);
    setEditingSite(null);
    setFormData({ site_name: '', site_url: '', site_description: '' });
    setSubUrls([]);
  };

  const handleRowClick = (site: CrawlSite) => {
    setSelectedSite(site);
    setEditingSiteUrl(site.site_url);
    setDetailSubUrls(
      (site.sub_urls || []).map((subUrl) => ({
        ...subUrl,
        isActive: subUrl.isActive !== undefined ? subUrl.isActive : true, // 기존 상태 유지, 없으면 기본값으로 활성화
      }))
    );
    setSelectedSubUrlIndices([]);
    setSelectedAllSubUrls(false);
    setNewSubUrlName('');
    setNewSubUrlAddress('');
    setShowDetailModal(true);
  };

  const handleCloseDetailModal = () => {
    setShowDetailModal(false);
    setSelectedSite(null);
    setDetailSubUrls([]);
    setSelectedSubUrlIndices([]);
    setSelectedAllSubUrls(false);
    setEditingSiteUrl('');
    setNewSubUrlName('');
    setNewSubUrlAddress('');
  };

  const handleDetailModalConfirm = () => {
    if (!selectedSite) return;

    // 선택된 서브 URL 업데이트 및 새 항목 추가 처리
    const updatedSubUrls = [...detailSubUrls];

    // 새 항목 추가
    if (newSubUrlName.trim() && newSubUrlAddress.trim()) {
      updatedSubUrls.push({
        name: newSubUrlName.trim(),
        url: newSubUrlAddress.trim(),
        isActive: true,
      });
    }

    // 사이트 업데이트
    setSites(
      sites.map((site) =>
        site.id === selectedSite.id
          ? {
              ...site,
              site_url: editingSiteUrl.trim(),
              sub_urls: updatedSubUrls.map(({ name, url, isActive }) => ({
                name,
                url,
                isActive,
              })),
              updated_at: new Date().toISOString(),
            }
          : site
      )
    );

    toaster.create({
      title: '저장 성공!',
      type: 'success',
      meta: { closable: true },
    });

    handleCloseDetailModal();
  };

  const handleSubUrlNameChange = (index: number, value: string) => {
    const updated = [...detailSubUrls];
    updated[index].name = value;
    setDetailSubUrls(updated);
  };

  const handleSubUrlUrlChange = (index: number, value: string) => {
    const updated = [...detailSubUrls];
    updated[index].url = value;
    setDetailSubUrls(updated);
  };

  const handleDeleteSubUrls = () => {
    // 선택된 항목들 삭제
    const updated = detailSubUrls.filter(
      (_, index) => !selectedSubUrlIndices.includes(index)
    );
    setDetailSubUrls(updated);
    setSelectedSubUrlIndices([]);
    setSelectedAllSubUrls(false);
  };

  const handleToggleSubUrlActive = (index: number) => {
    const updated = [...detailSubUrls];
    updated[index].isActive = !updated[index].isActive;
    setDetailSubUrls(updated);
  };

  const handleAddNewSubUrl = () => {
    if (newSubUrlName.trim() && newSubUrlAddress.trim()) {
      setDetailSubUrls([
        ...detailSubUrls,
        {
          name: newSubUrlName.trim(),
          url: newSubUrlAddress.trim(),
          isActive: true,
        },
      ]);
      setNewSubUrlName('');
      setNewSubUrlAddress('');
    }
  };

  const handleAddSubUrl = () => {
    setSubUrls([...subUrls, { name: '', url: '' }]);
  };

  const handleRemoveSubUrl = (index: number) => {
    setSubUrls(subUrls.filter((_, i) => i !== index));
  };

  const handleSubUrlChange = (
    index: number,
    field: 'name' | 'url',
    value: string
  ) => {
    const updated = [...subUrls];
    updated[index][field] = value;
    setSubUrls(updated);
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
    <Box minH="100vh" bg="white" p="6">
      {/* Header */}
      <Heading fontSize="xl" fontWeight="bold" mb="6">
        총 {filteredSites.length}개의 사이트를 크롤링하고 있습니다
      </Heading>

      {/* Search and Action Bar */}
      <Flex justify="space-between" align="center" mb="6" gap="4">
        <InputGroup maxW="400px" startElement={<LuSearch />}>
          <Input
            placeholder="사이트 검색"
            value={searchQuery}
            onChange={(e) => {
              setSearchQuery(e.target.value);
              setCurrentPage(1);
            }}
          />
        </InputGroup>
        <HStack gap="4">
          <BaseButton
            onClick={() => setShowAddModal(true)}
            colorPalette="gray"
            w="auto"
            size="md"
            variant="outline"
            _focus={{ outline: 'none', boxShadow: 'none' }}
          >
            <LuPlus />
            사이트 추가
          </BaseButton>
        </HStack>
      </Flex>

      {/* Control Bar */}
      {filteredSites.length > 0 && (
        <Flex justify="space-between" align="center" mb="4">
          <Checkbox.Root
            checked={selectedAll}
            onCheckedChange={(details) => {
              setSelectedAll(!!details.checked);
              if (details.checked) {
                setSelectedSiteIds(paginatedSites.map((site) => site.id));
              } else {
                setSelectedSiteIds([]);
              }
            }}
            variant="outline"
            size="md"
          >
            <Checkbox.HiddenInput />
            <Checkbox.Control />
            <Checkbox.Label>전체선택</Checkbox.Label>
          </Checkbox.Root>
          <Text
            color={
              selectedSiteIds.length > 0 || selectedAll ? 'red.600' : 'gray.400'
            }
            cursor={
              selectedSiteIds.length > 0 || selectedAll
                ? 'pointer'
                : 'not-allowed'
            }
            onClick={() => {
              if (selectedSiteIds.length > 0 || selectedAll) {
                // 삭제 로직
              }
            }}
          >
            삭제
          </Text>
        </Flex>
      )}

      {/* Table */}
      <Card.Root variant="elevated">
        {filteredSites.length === 0 ? (
          <Box textAlign="center" py="12" color="gray.500">
            {searchQuery
              ? '검색 결과가 없습니다.'
              : '등록된 크롤링 사이트가 없습니다.'}
          </Box>
        ) : (
          <Table.Root variant="outline">
            <Table.Header>
              <Table.Row>
                <Table.ColumnHeader w="50px"></Table.ColumnHeader>
                <Table.ColumnHeader minW="200px">
                  사이트 이름
                </Table.ColumnHeader>
                <Table.ColumnHeader minW="300px">
                  사이트 주소
                </Table.ColumnHeader>
                <Table.ColumnHeader minW="200px">
                  크롤링 대상 URL
                </Table.ColumnHeader>
              </Table.Row>
            </Table.Header>
            <Table.Body>
              {paginatedSites.map((site) => (
                <Table.Row
                  key={site.id}
                  _hover={{ bg: 'gray.50' }}
                  cursor="pointer"
                  onClick={(e) => {
                    // 체크박스 클릭 시에는 행 클릭 이벤트 발생하지 않도록
                    if (
                      (e.target as HTMLElement).closest(
                        'input[type="checkbox"]'
                      )
                    ) {
                      return;
                    }
                    handleRowClick(site);
                  }}
                >
                  <Table.Cell>
                    <Checkbox.Root
                      checked={selectedSiteIds.includes(site.id)}
                      onCheckedChange={(details) => {
                        if (!!details.checked) {
                          setSelectedSiteIds([...selectedSiteIds, site.id]);
                        } else {
                          setSelectedSiteIds(
                            selectedSiteIds.filter((id) => id !== site.id)
                          );
                        }
                        setSelectedAll(false);
                      }}
                      variant="outline"
                      size="md"
                    >
                      <Checkbox.HiddenInput />
                      <Checkbox.Control />
                    </Checkbox.Root>
                  </Table.Cell>
                  <Table.Cell>
                    <Text fontWeight="medium">{site.site_name}</Text>
                  </Table.Cell>
                  <Table.Cell>
                    <ChakraLink
                      href={site.site_url}
                      target="_blank"
                      rel="noopener noreferrer"
                      color="blue.600"
                      _hover={{ textDecoration: 'underline' }}
                    >
                      {site.site_url}
                    </ChakraLink>
                  </Table.Cell>
                  <Table.Cell>
                    {site.sub_urls && site.sub_urls.length > 0 ? (
                      <HStack gap="2" flexWrap="wrap">
                        {site.sub_urls.map((subUrl, idx) => (
                          <Badge
                            key={idx}
                            variant="subtle"
                            colorPalette={
                              subUrl.isActive === false ? 'red' : 'gray'
                            }
                            fontSize="sm"
                            px="2"
                            py="1"
                          >
                            {subUrl.name}
                          </Badge>
                        ))}
                      </HStack>
                    ) : (
                      <Text color="gray.400">-</Text>
                    )}
                  </Table.Cell>
                </Table.Row>
              ))}
            </Table.Body>
          </Table.Root>
        )}
      </Card.Root>

      {/* Pagination */}
      {filteredSites.length > 0 && (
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
            <Pagination
              count={filteredSites.length}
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

      {/* Detail Modal */}
      <Modal
        open={showDetailModal}
        onOpenChange={(details) => {
          setShowDetailModal(details.open);
          if (!details.open) {
            handleCloseDetailModal();
          }
        }}
        title={selectedSite?.site_name || ''}
        size="xl"
        footer={
          <Flex justify="center" w="full" pt="2">
            <BaseButton
              type="button"
              onClick={handleDetailModalConfirm}
              colorPalette="brand"
              variant="primary"
              w="full"
              maxW="200px"
            >
              확인
            </BaseButton>
          </Flex>
        }
      >
        <VStack gap="4" align="stretch">
          {/* 사이트 URL */}
          <Box w="full">
            <Text fontSize="sm" fontWeight="medium" mb="1.5">
              사이트 URL
            </Text>
            <Input
              value={editingSiteUrl}
              onChange={(e) => setEditingSiteUrl(e.target.value)}
              fontSize="sm"
              placeholder="https://example.com"
            />
          </Box>

          {/* 크롤링 대상 URL */}
          <Box w="full">
            <Text fontSize="sm" fontWeight="medium" mb="2">
              크롤링 대상 URL
            </Text>

            {detailSubUrls.length === 0 ? (
              <Box
                textAlign="center"
                py="8"
                bg="gray.50"
                rounded="lg"
                border="1px"
                borderColor="gray.200"
              >
                <Text fontSize="sm" color="gray.500">
                  크롤링 대상 URL이 없습니다.
                </Text>
              </Box>
            ) : (
              <>
                {/* 전체선택과 삭제 */}
                <Flex justify="space-between" align="center" mb="3" py="1">
                  <Checkbox.Root
                    checked={selectedAllSubUrls}
                    onCheckedChange={(details) => {
                      setSelectedAllSubUrls(!!details.checked);
                      if (details.checked) {
                        setSelectedSubUrlIndices(
                          detailSubUrls.map((_, index) => index)
                        );
                      } else {
                        setSelectedSubUrlIndices([]);
                      }
                    }}
                    variant="outline"
                    size="sm"
                  >
                    <Checkbox.HiddenInput />
                    <Checkbox.Control />
                    <Checkbox.Label fontSize="sm" ml="1">
                      전체선택
                    </Checkbox.Label>
                  </Checkbox.Root>
                  <Text
                    color={
                      selectedSubUrlIndices.length > 0 || selectedAllSubUrls
                        ? 'red.600'
                        : 'gray.400'
                    }
                    cursor={
                      selectedSubUrlIndices.length > 0 || selectedAllSubUrls
                        ? 'pointer'
                        : 'not-allowed'
                    }
                    fontSize="sm"
                    onClick={() => {
                      if (
                        selectedSubUrlIndices.length > 0 ||
                        selectedAllSubUrls
                      ) {
                        handleDeleteSubUrls();
                      }
                    }}
                  >
                    삭제
                  </Text>
                </Flex>

                <Box
                  border="1px"
                  borderColor="gray.200"
                  borderRadius="md"
                  overflow="hidden"
                >
                  <Table.Root variant="outline" size="sm">
                    <Table.Header bg="gray.50">
                      <Table.Row>
                        <Table.ColumnHeader w="50px"></Table.ColumnHeader>
                        <Table.ColumnHeader>이름</Table.ColumnHeader>
                        <Table.ColumnHeader>URL</Table.ColumnHeader>
                        <Table.ColumnHeader w="80px" textAlign="center">
                          상태
                        </Table.ColumnHeader>
                      </Table.Row>
                    </Table.Header>
                    <Table.Body>
                      {detailSubUrls.map((subUrl, index) => (
                        <Table.Row key={index}>
                          <Table.Cell>
                            <Checkbox.Root
                              checked={selectedSubUrlIndices.includes(index)}
                              onCheckedChange={(details) => {
                                if (!!details.checked) {
                                  setSelectedSubUrlIndices([
                                    ...selectedSubUrlIndices,
                                    index,
                                  ]);
                                } else {
                                  setSelectedSubUrlIndices(
                                    selectedSubUrlIndices.filter(
                                      (i) => i !== index
                                    )
                                  );
                                }
                                setSelectedAllSubUrls(false);
                              }}
                              variant="outline"
                              size="sm"
                            >
                              <Checkbox.HiddenInput />
                              <Checkbox.Control />
                            </Checkbox.Root>
                          </Table.Cell>
                          <Table.Cell>
                            <Input
                              value={subUrl.name}
                              onChange={(e) =>
                                handleSubUrlNameChange(index, e.target.value)
                              }
                              fontSize="sm"
                              size="sm"
                              variant="outline"
                              border="none"
                              px="2"
                              py="1"
                              _focus={{
                                bg: 'blue.50',
                                border: '1px solid',
                                borderColor: 'blue.300',
                                borderRadius: 'md',
                              }}
                              _hover={{
                                bg: 'gray.50',
                              }}
                            />
                          </Table.Cell>
                          <Table.Cell>
                            <Input
                              value={subUrl.url}
                              onChange={(e) =>
                                handleSubUrlUrlChange(index, e.target.value)
                              }
                              fontSize="sm"
                              size="sm"
                              variant="outline"
                              border="none"
                              px="2"
                              py="1"
                              _focus={{
                                bg: 'blue.50',
                                border: '1px solid',
                                borderColor: 'blue.300',
                                borderRadius: 'md',
                              }}
                              _hover={{
                                bg: 'gray.50',
                              }}
                            />
                          </Table.Cell>
                          <Table.Cell textAlign="center">
                            <IconButton
                              type="button"
                              variant="ghost"
                              size="sm"
                              onClick={() => handleToggleSubUrlActive(index)}
                              aria-label={
                                subUrl.isActive ? '비활성화' : '활성화'
                              }
                              colorPalette={subUrl.isActive ? 'green' : 'gray'}
                              color={subUrl.isActive ? undefined : 'gray.300'}
                              _hover={{
                                color: subUrl.isActive ? undefined : 'gray.400',
                              }}
                            >
                              <Icon as={LuPower} />
                            </IconButton>
                          </Table.Cell>
                        </Table.Row>
                      ))}
                    </Table.Body>
                  </Table.Root>
                </Box>
              </>
            )}

            {/* 새 항목 추가 입력 */}
            <HStack gap="2" mt="3" align="stretch">
              <Input
                placeholder="이름 입력"
                value={newSubUrlName}
                onChange={(e) => setNewSubUrlName(e.target.value)}
                onKeyDown={(e) => {
                  if (
                    e.key === 'Enter' &&
                    newSubUrlName.trim() &&
                    newSubUrlAddress.trim()
                  ) {
                    handleAddNewSubUrl();
                  }
                }}
                size="sm"
                flex="1"
              />
              <Input
                placeholder="주소 입력"
                value={newSubUrlAddress}
                onChange={(e) => setNewSubUrlAddress(e.target.value)}
                onKeyDown={(e) => {
                  if (
                    e.key === 'Enter' &&
                    newSubUrlName.trim() &&
                    newSubUrlAddress.trim()
                  ) {
                    handleAddNewSubUrl();
                  }
                }}
                size="sm"
                flex="1"
              />
              <IconButton
                type="button"
                variant="outline"
                size="sm"
                onClick={handleAddNewSubUrl}
                aria-label="추가"
                disabled={!newSubUrlName.trim() || !newSubUrlAddress.trim()}
                minW="40px"
                h="auto"
              >
                <LuPlus />
              </IconButton>
            </HStack>
          </Box>
        </VStack>
      </Modal>

      {/* Add/Edit Modal */}
      <Modal
        open={showAddModal}
        onOpenChange={(details) => {
          setShowAddModal(details.open);
          if (!details.open) {
            handleCloseModal();
          }
        }}
        title={editingSite ? '사이트 수정' : '사이트 추가'}
        size="xl"
        onConfirm={() => {
          const form = document.getElementById('site-form') as HTMLFormElement;
          if (form) {
            form.requestSubmit();
          }
        }}
        confirmText={editingSite ? '수정하기' : '추가하기'}
        onCancel={handleCloseModal}
      >
        <form onSubmit={handleSubmit} id="site-form">
          <VStack gap="4" align="stretch">
            <Box w="full">
              <Text fontSize="sm" fontWeight="medium" mb="1">
                사이트 이름 *
              </Text>
              <TextInput
                required
                value={formData.site_name}
                onChange={(e) =>
                  setFormData({ ...formData, site_name: e.target.value })
                }
                placeholder="예: 서울시 공지사항"
              />
            </Box>

            <Box w="full">
              <Text fontSize="sm" fontWeight="medium" mb="1">
                사이트 URL *
              </Text>
              <TextInput
                type="url"
                required
                value={formData.site_url}
                onChange={(e) =>
                  setFormData({ ...formData, site_url: e.target.value })
                }
                placeholder="https://example.com"
              />
            </Box>

            <Box w="full">
              <Text fontSize="sm" fontWeight="medium" mb="1">
                사이트 설명
              </Text>
              <Textarea
                value={formData.site_description}
                onChange={(e) =>
                  setFormData({
                    ...formData,
                    site_description: e.target.value,
                  })
                }
                rows={3}
                placeholder="사이트에 대한 설명을 입력하세요"
                variant="outline"
              />
            </Box>

            <Box w="full">
              <Flex justify="space-between" align="center" mb="2">
                <Text fontSize="sm" fontWeight="medium">
                  크롤링 URL
                </Text>
                <BaseButton
                  type="button"
                  onClick={handleAddSubUrl}
                  size="sm"
                  color="gray"
                  w="auto"
                >
                  <LuPlus />
                  추가
                </BaseButton>
              </Flex>

              {subUrls.length === 0 ? (
                <Box
                  textAlign="center"
                  py="4"
                  bg="gray.50"
                  rounded="lg"
                  border="1px"
                  borderColor="gray.200"
                >
                  <Text fontSize="sm" color="gray.500">
                    하위 URL을 추가하려면 위의 추가 버튼을 클릭하세요
                  </Text>
                </Box>
              ) : (
                <VStack gap="3" maxH="64" overflowY="auto">
                  {subUrls.map((subUrl, index) => (
                    <HStack key={index} gap="2" align="start" w="full">
                      <VStack gap="2" flex="1">
                        <TextInput
                          value={subUrl.name}
                          onChange={(e) =>
                            handleSubUrlChange(index, 'name', e.target.value)
                          }
                          placeholder="페이지 이름 또는 설명"
                          size="sm"
                        />
                        <TextInput
                          type="url"
                          value={subUrl.url}
                          onChange={(e) =>
                            handleSubUrlChange(index, 'url', e.target.value)
                          }
                          placeholder="https://example.com/page"
                          size="sm"
                        />
                      </VStack>
                      <IconButton
                        type="button"
                        onClick={() => handleRemoveSubUrl(index)}
                        variant="ghost"
                        colorPalette="red"
                        title="삭제"
                      >
                        <LuX />
                      </IconButton>
                    </HStack>
                  ))}
                </VStack>
              )}
            </Box>
          </VStack>
        </form>
      </Modal>
    </Box>
  );
};

export default CrawlingPage;

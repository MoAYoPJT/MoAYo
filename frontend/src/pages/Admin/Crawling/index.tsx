import React, { useState, useEffect, useCallback } from 'react';
import { Link as ChakraLink } from '@chakra-ui/react';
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
  IconButton,
  Input,
  InputGroup,
  Checkbox,
  Heading,
  Icon,
  Textarea,
} from '@chakra-ui/react';
import BaseButton from '@/components/common/basebutton/BaseButton';
import Modal from '@/components/common/modal/Modal';
import CommonPagination from '@/components/common/pagination/Pagination';
import Dropdown, {
  type DropdownOption,
} from '@/components/common/dropdown/Dropdown';
import { toaster } from '@/components/ui/toaster';
import {
  getSites,
  createSite,
  updateSite,
  deleteSite,
  triggerManualCrawling,
  type SiteCreateRequest,
  type SiteUpdateRequest,
} from '@/api/crawling';
import { useAuthStore } from '@/stores/authStore';
import {
  LuPlus,
  LuX,
  LuChevronsLeft,
  LuChevronsRight,
  LuPower,
  LuSearch,
  LuChevronDown,
  LuChevronUp,
  LuPlay,
} from 'react-icons/lu';

// 지역 목록 상수
const REGION_OPTIONS: DropdownOption[] = [
  { label: '서울특별시', value: '서울특별시' },
  { label: '부산광역시', value: '부산광역시' },
  { label: '대구광역시', value: '대구광역시' },
  { label: '인천광역시', value: '인천광역시' },
  { label: '광주광역시', value: '광주광역시' },
  { label: '대전광역시', value: '대전광역시' },
  { label: '울산광역시', value: '울산광역시' },
  { label: '세종특별자치시', value: '세종특별자치시' },
  { label: '경기도', value: '경기도' },
  { label: '강원특별자치도', value: '강원특별자치도' },
  { label: '충청북도', value: '충청북도' },
  { label: '충청남도', value: '충청남도' },
  { label: '전북특별자치도', value: '전북특별자치도' },
  { label: '전라남도', value: '전라남도' },
  { label: '경상북도', value: '경상북도' },
  { label: '경상남도', value: '경상남도' },
  { label: '제주특별자치도', value: '제주특별자치도' },
];

interface SubUrl {
  id?: number;
  name: string;
  url: string;
  isActive?: boolean;
  crawl_rule_json?: Record<string, unknown> | null;
  crawl_rule_json_string?: string; // 편집 중인 JSON 문자열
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
  const [total, setTotal] = useState(0);
  const [loading, setLoading] = useState(true);
  const [showAddModal, setShowAddModal] = useState(false);
  const [showDetailModal, setShowDetailModal] = useState(false);
  const [selectedSite, setSelectedSite] = useState<CrawlSite | null>(null);
  const [editingSite, setEditingSite] = useState<CrawlSite | null>(null);
  const [formData, setFormData] = useState({
    site_name: '',
    site_url: '',
    site_description: '',
    region_name: '서울특별시',
  });
  const [subUrls, setSubUrls] = useState<SubUrl[]>([]);
  const [detailSubUrls, setDetailSubUrls] = useState<SubUrl[]>([]);
  const [selectedSubUrlIndices, setSelectedSubUrlIndices] = useState<number[]>(
    []
  );
  const [selectedAllSubUrls, setSelectedAllSubUrls] = useState(false);
  const [editingSiteUrl, setEditingSiteUrl] = useState('');
  const [expandedRuleIndices, setExpandedRuleIndices] = useState<Set<number>>(
    new Set()
  );
  const [expandedDetailRuleIndices, setExpandedDetailRuleIndices] = useState<
    Set<number>
  >(new Set());
  const [keyword, setKeyword] = useState(''); // 입력 필드용
  const [submittedKeyword, setSubmittedKeyword] = useState(''); // 실제 검색에 사용
  const [selectedSiteIds, setSelectedSiteIds] = useState<string[]>([]);
  const [selectedAll, setSelectedAll] = useState(false);
  const [currentPage, setCurrentPage] = useState(1);
  const pageSize = 10;
  const [crawlingSiteIds, setCrawlingSiteIds] = useState<Set<string>>(
    new Set()
  );

  const loadSites = useCallback(async () => {
    setLoading(true);
    try {
      // 인증 정보 확인
      const authStore = useAuthStore.getState();
      console.log('인증 상태:', {
        accessToken: authStore.accessToken ? '있음' : '없음',
        isLoggedIn: authStore.isLoggedIn,
        user: authStore.user,
        isAdmin: authStore.isAdmin(),
      });

      // API 호출 (page는 1부터 시작)
      const response = await getSites(
        currentPage,
        pageSize,
        undefined,
        submittedKeyword || undefined
      );
      console.log('크롤링 사이트 조회 API 응답:', response);
      console.log('사이트 목록:', response.sites);
      console.log('전체 개수:', response.total);
      console.log('현재 페이지:', response.page);
      console.log('페이지 크기:', response.size);

      // API 응답을 CrawlSite 형식으로 변환
      const transformedSites: CrawlSite[] = response.sites.map((site) => ({
        id: site.id.toString(),
        site_name: site.name,
        site_url: site.base_url,
        site_description: null, // API에 없는 필드
        sub_urls:
          site.crawling_sites?.map((cs) => ({
            id: cs.id,
            name: cs.crawlsite_name,
            url: cs.crawlsite_url,
            isActive: cs.is_active,
            crawl_rule_json: cs.crawl_rule_json || null,
          })) || null,
        crawl_policy: site.crawl_rule_json,
        is_active: true, // TODO: API에서 제공하는지 확인 필요
        created_at: site.created_at,
        updated_at: site.updated_at,
      }));

      setSites(transformedSites);
      setTotal(response.total);
    } catch (error) {
      console.error('크롤링 사이트 로드 실패:', error);

      // 에러 상세 정보 로깅
      if (error && typeof error === 'object' && 'response' in error) {
        const axiosError = error as {
          response?: { data?: unknown; status?: number; statusText?: string };
        };
        console.error('에러 상세:', {
          status: axiosError.response?.status,
          statusText: axiosError.response?.statusText,
          data: axiosError.response?.data,
        });
        // 에러 데이터를 자세히 출력
        if (axiosError.response?.data) {
          console.error(
            '에러 응답 데이터:',
            JSON.stringify(axiosError.response.data, null, 2)
          );
        }
      }

      // 에러가 발생하면 Mock 데이터로 대체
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
    } finally {
      setLoading(false);
    }
  }, [currentPage, pageSize, submittedKeyword]);

  useEffect(() => {
    loadSites();
  }, [loadSites]);

  // 페이지네이션 계산 (서버 사이드 페이지네이션 사용)
  const totalPages = Math.ceil(total / pageSize);
  const paginatedSites = sites;

  const handleReset = useCallback(() => {
    setKeyword('');
    setSubmittedKeyword('');
    setCurrentPage(1);
  }, []);

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault();

    try {
      if (editingSite) {
        // 수정 API 호출
        const updateData: SiteUpdateRequest = {
          name: formData.site_name.trim(),
          base_url: formData.site_url.trim(),
          region_name: formData.region_name,
          crawl_rule_json: null,
          crawling_sites:
            subUrls.length > 0
              ? subUrls.map((subUrl) => ({
                  id: subUrl.id,
                  crawlsite_name: subUrl.name.trim(),
                  crawlsite_url: subUrl.url.trim(),
                  is_active: subUrl.isActive !== false,
                  crawl_rule_json: subUrl.crawl_rule_json || null,
                }))
              : null,
        };

        await updateSite(Number(editingSite.id), updateData);

        toaster.create({
          title: '수정 완료',
          description: '사이트 정보가 수정되었습니다.',
          type: 'success',
          meta: { closable: true },
        });

        // 목록 새로고침
        await loadSites();

        handleCloseModal();
        return;
      }

      // 새 사이트 생성 API 호출
      const requestData: SiteCreateRequest = {
        name: formData.site_name.trim(),
        base_url: formData.site_url.trim(),
        region_name: formData.region_name,
        crawl_rule_json: null,
        crawling_sites:
          subUrls.length > 0
            ? subUrls.map((subUrl) => ({
                crawlsite_name: subUrl.name.trim(),
                crawlsite_url: subUrl.url.trim(),
                is_active: true, // 기본값 true
                crawl_rule_json: subUrl.crawl_rule_json || null,
              }))
            : null,
      };

      await createSite(requestData);

      // 성공 토스트
      toaster.create({
        title: '사이트 추가 성공!',
        type: 'success',
        meta: { closable: true },
      });

      // 목록 새로고침
      await loadSites();

      // 모달 닫기 및 폼 초기화
      handleCloseModal();
    } catch (error: unknown) {
      console.error('사이트 저장 실패:', error);

      // 에러 메시지 처리
      const errorMessage =
        (
          error as {
            response?: { data?: { detail?: Array<{ msg?: string }> } };
          }
        )?.response?.data?.detail?.[0]?.msg ||
        (error as { message?: string })?.message ||
        '사이트 저장에 실패했습니다.';

      toaster.create({
        title: '저장 실패',
        description: errorMessage,
        type: 'error',
        meta: { closable: true },
      });
    }
  };

  const handleCloseModal = () => {
    setShowAddModal(false);
    setEditingSite(null);
    setFormData({
      site_name: '',
      site_url: '',
      site_description: '',
      region_name: '서울특별시',
    });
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
    setShowDetailModal(true);
  };

  const handleCloseDetailModal = () => {
    setShowDetailModal(false);
    setSelectedSite(null);
    setDetailSubUrls([]);
    setSelectedSubUrlIndices([]);
    setSelectedAllSubUrls(false);
    setEditingSiteUrl('');
  };

  const handleDetailModalConfirm = async () => {
    if (!selectedSite) return;

    try {
      // 수정 API 호출
      const updateData: SiteUpdateRequest = {
        name: selectedSite.site_name,
        base_url: editingSiteUrl.trim(),
        region_name: '서울특별시', // 상세보기 모달에서는 변경 불가
        crawl_rule_json: null,
        crawling_sites:
          detailSubUrls.length > 0
            ? detailSubUrls.map((subUrl) => ({
                id: subUrl.id,
                crawlsite_name: subUrl.name.trim(),
                crawlsite_url: subUrl.url.trim(),
                is_active: subUrl.isActive !== false,
                crawl_rule_json: subUrl.crawl_rule_json || null,
              }))
            : null,
      };

      await updateSite(Number(selectedSite.id), updateData);

      toaster.create({
        title: '저장 성공!',
        description: '사이트 정보가 업데이트되었습니다.',
        type: 'success',
        meta: { closable: true },
      });

      // 목록 새로고침
      await loadSites();

      handleCloseDetailModal();
    } catch (error) {
      console.error('사이트 수정 실패:', error);
      toaster.create({
        title: '저장 실패',
        description: '사이트 수정 중 오류가 발생했습니다.',
        type: 'error',
        meta: { closable: true },
      });
    }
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

  const handleToggleRuleExpanded = (
    index: number,
    isDetail: boolean = false
  ) => {
    if (isDetail) {
      setExpandedDetailRuleIndices((prev) => {
        const newSet = new Set(prev);
        if (newSet.has(index)) {
          newSet.delete(index);
        } else {
          newSet.add(index);
        }
        return newSet;
      });
    } else {
      setExpandedRuleIndices((prev) => {
        const newSet = new Set(prev);
        if (newSet.has(index)) {
          newSet.delete(index);
        } else {
          newSet.add(index);
        }
        return newSet;
      });
    }
  };

  const handleRuleJsonChange = (
    index: number,
    value: string,
    isDetail: boolean = false
  ) => {
    const urls = isDetail ? detailSubUrls : subUrls;
    const setUrls = isDetail ? setDetailSubUrls : setSubUrls;

    const updated = [...urls];
    // 입력 중에는 항상 문자열로 저장
    updated[index].crawl_rule_json_string = value;

    // 유효한 JSON이면 파싱해서 함께 저장
    try {
      const parsed = value.trim() === '' ? null : JSON.parse(value);
      updated[index].crawl_rule_json = parsed;
    } catch {
      // JSON 파싱 에러는 무시 (입력 중일 수 있음)
    }

    setUrls(updated);
  };

  const handleAddNewSubUrl = () => {
    setDetailSubUrls([
      ...detailSubUrls,
      {
        name: '',
        url: '',
        isActive: true,
        crawl_rule_json: null,
      },
    ]);
  };

  const handleAddSubUrl = () => {
    setSubUrls([...subUrls, { name: '', url: '', crawl_rule_json: null }]);
  };

  const handleManualCrawl = async (siteId: string) => {
    setCrawlingSiteIds((prev) => new Set(prev).add(siteId));

    try {
      const result = await triggerManualCrawling(Number(siteId));

      if (result.success) {
        toaster.create({
          title: '크롤링 완료',
          description:
            result.message ||
            `${result.list_items || 0}개의 항목을 수집했습니다.`,
          type: 'success',
          meta: { closable: true },
        });
        // 목록 새로고침
        await loadSites();
      } else {
        toaster.create({
          title: '크롤링 실패',
          description:
            result.message || result.error || '크롤링 중 오류가 발생했습니다.',
          type: 'error',
          meta: { closable: true },
        });
      }
    } catch (error) {
      console.error('수동 크롤링 오류:', error);
      toaster.create({
        title: '크롤링 실패',
        description: '크롤링 중 오류가 발생했습니다.',
        type: 'error',
        meta: { closable: true },
      });
    } finally {
      setCrawlingSiteIds((prev) => {
        const next = new Set(prev);
        next.delete(siteId);
        return next;
      });
    }
  };

  const handleDeleteSites = async () => {
    if (selectedSiteIds.length === 0) return;

    if (
      !confirm(
        `선택한 ${selectedSiteIds.length}개의 사이트를 삭제하시겠습니까?`
      )
    ) {
      return;
    }

    try {
      // 선택된 사이트들 삭제 (병렬 처리)
      await Promise.all(selectedSiteIds.map((id) => deleteSite(Number(id))));

      toaster.create({
        title: '삭제 완료',
        description: `${selectedSiteIds.length}개의 사이트가 삭제되었습니다.`,
        type: 'success',
        meta: { closable: true },
      });

      // 선택 초기화
      setSelectedSiteIds([]);
      setSelectedAll(false);

      // 목록 새로고침
      await loadSites();
    } catch (error) {
      console.error('사이트 삭제 오류:', error);
      toaster.create({
        title: '삭제 실패',
        description: '사이트 삭제 중 오류가 발생했습니다.',
        type: 'error',
        meta: { closable: true },
      });
    }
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
    <Box minH="100vh" bg="gray.50" p={{ base: '4', md: '6' }}>
      <Container maxW="7xl">
        {/* Header */}
        <Heading fontSize="xl" fontWeight="bold" mb="6">
          {submittedKeyword ? (
            <>
              <Box as="span" color="brand.500">
                "{submittedKeyword}"
              </Box>{' '}
              검색결과{' '}
            </>
          ) : (
            <>총 {total}개의 사이트를 크롤링하고 있습니다</>
          )}
        </Heading>

        {/* Search and Action Bar */}
        <Flex
          direction={{ base: 'column', md: 'row' }}
          justify="space-between"
          align={{ base: 'stretch', md: 'center' }}
          mb="6"
          gap="4"
        >
          <HStack gap="2" flex="1" maxW={{ base: '100%', md: '800px' }}>
            <InputGroup
              flex="1"
              startElement={
                <Box as="span" color="gray.400">
                  <LuSearch size={18} />
                </Box>
              }
            >
              <Input
                placeholder="사이트 검색"
                value={keyword}
                onChange={(e) => setKeyword(e.target.value)}
                onKeyDown={(e) => {
                  if (e.key === 'Enter') {
                    setSubmittedKeyword(keyword);
                    setCurrentPage(1);
                  }
                }}
              />
            </InputGroup>
            <BaseButton
              onClick={handleReset}
              variant="outline"
              size={{ base: 'sm', md: 'md' }}
              w={{ base: 'auto', md: 'auto' }}
            >
              초기화
            </BaseButton>
            <BaseButton
              onClick={() => {
                setSubmittedKeyword(keyword);
                setCurrentPage(1);
              }}
              colorPalette="brand"
              variant="primary"
              size={{ base: 'sm', md: 'md' }}
              w={{ base: 'auto', md: 'auto' }}
            >
              검색
            </BaseButton>
          </HStack>
          <HStack gap="4" w={{ base: 'full', md: 'auto' }}>
            <BaseButton
              onClick={() => {
                // 폼 초기화
                setFormData({
                  site_name: '',
                  site_url: '',
                  site_description: '',
                  region_name: '서울특별시',
                });
                setSubUrls([]);
                setEditingSite(null);
                setShowAddModal(true);
              }}
              colorPalette="brand"
              w={{ base: 'full', md: 'auto' }}
              size={{ base: 'sm', md: 'md' }}
              variant="outline"
              _hover={{ borderColor: 'brand.500' }}
            >
              <LuPlus />
              사이트 추가
            </BaseButton>
          </HStack>
        </Flex>

        {/* Control Bar */}
        {sites.length > 0 && (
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
                selectedSiteIds.length > 0 || selectedAll
                  ? 'red.600'
                  : 'gray.400'
              }
              cursor={
                selectedSiteIds.length > 0 || selectedAll
                  ? 'pointer'
                  : 'not-allowed'
              }
              onClick={handleDeleteSites}
            >
              삭제
            </Text>
          </Flex>
        )}

        {/* Table */}
        <Card.Root variant="elevated">
          {sites.length === 0 && !loading ? (
            <Box textAlign="center" py="12" color="gray.500">
              {submittedKeyword
                ? '검색 결과가 없습니다.'
                : '등록된 크롤링 사이트가 없습니다.'}
            </Box>
          ) : (
            <Box overflowX="auto">
              <Table.Root
                variant="outline"
                style={{
                  tableLayout: 'fixed',
                  width: '100%',
                  minWidth: '600px',
                }}
                size={{ base: 'sm', md: 'md' }}
              >
                <Table.Header>
                  <Table.Row>
                    <Table.ColumnHeader
                      w={{ base: '8%', md: '5%' }}
                      textAlign="center"
                    ></Table.ColumnHeader>
                    <Table.ColumnHeader w={{ base: '20%', md: '17%' }}>
                      사이트 이름
                    </Table.ColumnHeader>
                    <Table.ColumnHeader w={{ base: '30%', md: '25%' }}>
                      사이트 주소
                    </Table.ColumnHeader>
                    <Table.ColumnHeader w={{ base: '27%', md: '38%' }}>
                      크롤링 대상 URL
                    </Table.ColumnHeader>
                    <Table.ColumnHeader
                      w={{ base: '15%', md: '15%' }}
                      textAlign="center"
                    >
                      수동 크롤링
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
                      <Table.Cell
                        onClick={(e) => e.stopPropagation()}
                        textAlign="center"
                      >
                        <Checkbox.Root
                          checked={selectedSiteIds.includes(site.id)}
                          onCheckedChange={(details) => {
                            if (details.checked) {
                              setSelectedSiteIds([...selectedSiteIds, site.id]);
                            } else {
                              setSelectedSiteIds(
                                selectedSiteIds.filter((id) => id !== site.id)
                              );
                            }
                            setSelectedAll(false);
                          }}
                          variant="outline"
                          size={{ base: 'sm', md: 'md' }}
                          onClick={(e) => e.stopPropagation()}
                        >
                          <Checkbox.HiddenInput />
                          <Checkbox.Control />
                        </Checkbox.Root>
                      </Table.Cell>
                      <Table.Cell>
                        <Text
                          fontWeight="medium"
                          fontSize={{ base: 'xs', md: 'sm' }}
                        >
                          {site.site_name}
                        </Text>
                      </Table.Cell>
                      <Table.Cell>
                        <ChakraLink
                          href={site.site_url}
                          target="_blank"
                          rel="noopener noreferrer"
                          color="blue.600"
                          fontSize={{ base: 'xs', md: 'sm' }}
                          _hover={{ textDecoration: 'underline' }}
                          wordBreak="break-all"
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
                                fontSize={{ base: 'xs', md: 'sm' }}
                                px="2"
                                py="1"
                              >
                                {subUrl.name}
                              </Badge>
                            ))}
                          </HStack>
                        ) : (
                          <Text
                            color="gray.400"
                            fontSize={{ base: 'xs', md: 'sm' }}
                          >
                            -
                          </Text>
                        )}
                      </Table.Cell>
                      <Table.Cell
                        textAlign="center"
                        onClick={(e) => e.stopPropagation()}
                      >
                        <IconButton
                          aria-label="수동 크롤링 실행"
                          size="sm"
                          variant="ghost"
                          colorPalette="green"
                          onClick={() => handleManualCrawl(site.id)}
                          disabled={crawlingSiteIds.has(site.id)}
                        >
                          {crawlingSiteIds.has(site.id) ? (
                            <Spinner size="sm" />
                          ) : (
                            <Icon as={LuPlay} />
                          )}
                        </IconButton>
                      </Table.Cell>
                    </Table.Row>
                  ))}
                </Table.Body>
              </Table.Root>
            </Box>
          )}
        </Card.Root>

        {/* Pagination */}
        {sites.length > 0 && (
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
                onPageChange={(page) => {
                  setCurrentPage(page);
                }}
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
                          <Table.ColumnHeader
                            w="50px"
                            textAlign="center"
                            px="3"
                            py="2"
                          ></Table.ColumnHeader>
                          <Table.ColumnHeader px="3" py="2">
                            이름
                          </Table.ColumnHeader>
                          <Table.ColumnHeader px="3" py="2">
                            URL
                          </Table.ColumnHeader>
                          <Table.ColumnHeader
                            w="120px"
                            textAlign="center"
                            px="3"
                            py="2"
                          >
                            크롤링 규칙
                          </Table.ColumnHeader>
                          <Table.ColumnHeader
                            w="80px"
                            textAlign="center"
                            px="3"
                            py="2"
                          >
                            상태
                          </Table.ColumnHeader>
                        </Table.Row>
                      </Table.Header>
                      <Table.Body>
                        {detailSubUrls.map((subUrl, index) => (
                          <React.Fragment key={index}>
                            <Table.Row>
                              <Table.Cell
                                textAlign="center"
                                py="2"
                                px="3"
                                onClick={(e) => e.stopPropagation()}
                              >
                                <Checkbox.Root
                                  checked={selectedSubUrlIndices.includes(
                                    index
                                  )}
                                  onCheckedChange={(details) => {
                                    if (details.checked) {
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
                                  onClick={(e) => e.stopPropagation()}
                                >
                                  <Checkbox.HiddenInput />
                                  <Checkbox.Control />
                                </Checkbox.Root>
                              </Table.Cell>
                              <Table.Cell py="2" px="3">
                                <Input
                                  value={subUrl.name}
                                  onChange={(e) =>
                                    handleSubUrlNameChange(
                                      index,
                                      e.target.value
                                    )
                                  }
                                  fontSize="sm"
                                  size="sm"
                                  variant="outline"
                                  border="1px solid"
                                  borderColor="transparent"
                                  w="full"
                                  px="2"
                                  _focus={{
                                    bg: 'blue.50',
                                    borderColor: 'blue.300',
                                    borderRadius: 'md',
                                  }}
                                  _hover={{
                                    bg: 'gray.50',
                                    borderColor: 'gray.300',
                                  }}
                                />
                              </Table.Cell>
                              <Table.Cell py="2" px="3">
                                <Input
                                  value={subUrl.url}
                                  onChange={(e) =>
                                    handleSubUrlUrlChange(index, e.target.value)
                                  }
                                  fontSize="sm"
                                  size="sm"
                                  variant="outline"
                                  border="1px solid"
                                  borderColor="transparent"
                                  w="full"
                                  px="2"
                                  _focus={{
                                    bg: 'blue.50',
                                    borderColor: 'blue.300',
                                    borderRadius: 'md',
                                  }}
                                  _hover={{
                                    bg: 'gray.50',
                                    borderColor: 'gray.300',
                                  }}
                                />
                              </Table.Cell>
                              <Table.Cell
                                textAlign="center"
                                py="2"
                                px="3"
                                onClick={(e) => e.stopPropagation()}
                              >
                                <IconButton
                                  type="button"
                                  variant="ghost"
                                  size="sm"
                                  onClick={(e) => {
                                    e.stopPropagation();
                                    handleToggleRuleExpanded(index, true);
                                  }}
                                  aria-label="크롤링 규칙 토글"
                                  colorPalette="gray"
                                >
                                  <Icon
                                    as={
                                      expandedDetailRuleIndices.has(index)
                                        ? LuChevronUp
                                        : LuChevronDown
                                    }
                                  />
                                </IconButton>
                              </Table.Cell>
                              <Table.Cell
                                textAlign="center"
                                py="2"
                                px="3"
                                onClick={(e) => e.stopPropagation()}
                              >
                                <IconButton
                                  type="button"
                                  variant="ghost"
                                  size="sm"
                                  onClick={(e) => {
                                    e.stopPropagation();
                                    handleToggleSubUrlActive(index);
                                  }}
                                  aria-label={
                                    subUrl.isActive ? '비활성화' : '활성화'
                                  }
                                  colorPalette={
                                    subUrl.isActive ? 'green' : 'gray'
                                  }
                                  color={
                                    subUrl.isActive ? undefined : 'gray.300'
                                  }
                                  _hover={{
                                    color: subUrl.isActive
                                      ? undefined
                                      : 'gray.400',
                                  }}
                                >
                                  <Icon as={LuPower} />
                                </IconButton>
                              </Table.Cell>
                            </Table.Row>
                            {expandedDetailRuleIndices.has(index) && (
                              <Table.Row>
                                <Table.Cell colSpan={5} py="4" px="3">
                                  <VStack align="stretch" gap="2">
                                    <Text fontSize="sm" fontWeight="medium">
                                      크롤링 규칙 JSON
                                    </Text>
                                    <Textarea
                                      value={
                                        subUrl.crawl_rule_json_string ??
                                        (subUrl.crawl_rule_json
                                          ? JSON.stringify(
                                              subUrl.crawl_rule_json,
                                              null,
                                              2
                                            )
                                          : '')
                                      }
                                      onChange={(e) =>
                                        handleRuleJsonChange(
                                          index,
                                          e.target.value,
                                          true
                                        )
                                      }
                                      placeholder='{"key": "value"}'
                                      fontSize="sm"
                                      fontFamily="mono"
                                      minH="200px"
                                      resize="vertical"
                                    />
                                  </VStack>
                                </Table.Cell>
                              </Table.Row>
                            )}
                          </React.Fragment>
                        ))}
                      </Table.Body>
                    </Table.Root>
                  </Box>
                </>
              )}

              {/* 새 항목 추가 */}
              <Box mt="3">
                <BaseButton
                  type="button"
                  variant="outline"
                  size="md"
                  onClick={handleAddNewSubUrl}
                  w="full"
                  _hover={{ borderColor: 'brand.500' }}
                  _focus={{
                    outline: 'none',
                    boxShadow: 'none',
                    borderColor: 'brand.500',
                  }}
                  _focusVisible={{
                    outline: 'none',
                    boxShadow: 'none',
                    borderColor: 'brand.500',
                  }}
                >
                  <LuPlus />
                  추가
                </BaseButton>
              </Box>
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
          title={
            editingSite
              ? editingSite.site_name
              : formData.site_name || '사이트 추가'
          }
          size="xl"
          footer={
            <Flex justify="center" w="full" pt="2">
              <BaseButton
                type="button"
                onClick={() => {
                  const form = document.getElementById(
                    'site-form'
                  ) as HTMLFormElement;
                  if (form) {
                    form.requestSubmit();
                  }
                }}
                colorPalette="brand"
                variant="primary"
                w="full"
                maxW="200px"
              >
                {editingSite ? '수정하기' : '추가하기'}
              </BaseButton>
            </Flex>
          }
        >
          <form onSubmit={handleSubmit} id="site-form">
            <VStack gap="4" align="stretch">
              {/* 사이트 이름 */}
              <Box w="full">
                <HStack gap="2" align="center" mb="1.5">
                  <Text fontSize="sm" fontWeight="medium" minW="80px">
                    사이트 이름:
                  </Text>
                  <Input
                    required
                    value={formData.site_name}
                    onChange={(e) => {
                      setFormData({ ...formData, site_name: e.target.value });
                    }}
                    placeholder="예: 서울시청"
                    fontSize="sm"
                    flex="1"
                  />
                </HStack>
              </Box>

              {/* 지역 선택 */}
              <Box w="full">
                <Text fontSize="sm" fontWeight="medium" mb="1.5">
                  지역{' '}
                  <Text as="span" color="red.500">
                    *
                  </Text>
                </Text>
                <Dropdown
                  options={REGION_OPTIONS}
                  value={[formData.region_name]}
                  onValueChange={(details) =>
                    setFormData({
                      ...formData,
                      region_name: details.value[0] || '서울특별시',
                    })
                  }
                  fullWidth
                  size="sm"
                />
              </Box>

              {/* 사이트 URL */}
              <Box w="full">
                <Text fontSize="sm" fontWeight="medium" mb="1.5">
                  사이트 URL
                </Text>
                <Input
                  type="url"
                  required
                  value={formData.site_url}
                  onChange={(e) =>
                    setFormData({ ...formData, site_url: e.target.value })
                  }
                  placeholder="https://example.com"
                  fontSize="sm"
                />
              </Box>

              {/* 크롤링 대상 URL */}
              <Box w="full">
                <Text fontSize="sm" fontWeight="medium" mb="2">
                  크롤링 대상 URL
                </Text>

                {subUrls.length === 0 ? (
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
                    {/* <Flex justify="space-between" align="center" mb="3" py="1">
                    <Checkbox.Root
                      checked={selectedAllSubUrls}
                      onCheckedChange={(details) => {
                        setSelectedAllSubUrls(!!details.checked);
                        if (details.checked) {
                          setSelectedSubUrlIndices(
                            subUrls.map((_, index) => index)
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
                          // 선택된 항목 삭제
                          const filtered = subUrls.filter(
                            (_, index) =>
                              !selectedSubUrlIndices.includes(index) &&
                              !selectedAllSubUrls
                          );
                          setSubUrls(filtered);
                          setSelectedSubUrlIndices([]);
                          setSelectedAllSubUrls(false);
                        }
                      }}
                    >
                      삭제
                    </Text>
                  </Flex> */}

                    <Box
                      border="1px"
                      borderColor="gray.200"
                      borderRadius="md"
                      overflow="hidden"
                    >
                      <Table.Root variant="outline" size="sm">
                        <Table.Header bg="gray.50">
                          <Table.Row>
                            <Table.ColumnHeader px="3" py="2">
                              이름
                            </Table.ColumnHeader>
                            <Table.ColumnHeader px="3" py="2">
                              URL
                            </Table.ColumnHeader>
                            <Table.ColumnHeader
                              w="120px"
                              textAlign="center"
                              px="3"
                              py="2"
                            >
                              크롤링 규칙
                            </Table.ColumnHeader>
                            <Table.ColumnHeader
                              w="80px"
                              textAlign="center"
                              px="3"
                              py="2"
                            >
                              삭제
                            </Table.ColumnHeader>
                          </Table.Row>
                        </Table.Header>
                        <Table.Body>
                          {subUrls.map((subUrl, index) => (
                            <React.Fragment key={index}>
                              <Table.Row>
                                <Table.Cell py="2" px="3">
                                  <Input
                                    value={subUrl.name}
                                    onChange={(e) =>
                                      handleSubUrlChange(
                                        index,
                                        'name',
                                        e.target.value
                                      )
                                    }
                                    fontSize="sm"
                                    size="sm"
                                    variant="outline"
                                    border="1px solid"
                                    borderColor="transparent"
                                    w="full"
                                    px="2"
                                    placeholder="페이지 이름 또는 설명"
                                    _focus={{
                                      bg: 'blue.50',
                                      borderColor: 'blue.300',
                                      borderRadius: 'md',
                                    }}
                                    _hover={{
                                      bg: 'gray.50',
                                      borderColor: 'gray.300',
                                    }}
                                  />
                                </Table.Cell>
                                <Table.Cell py="2" px="3">
                                  <Input
                                    type="url"
                                    value={subUrl.url}
                                    onChange={(e) =>
                                      handleSubUrlChange(
                                        index,
                                        'url',
                                        e.target.value
                                      )
                                    }
                                    fontSize="sm"
                                    size="sm"
                                    variant="outline"
                                    border="1px solid"
                                    borderColor="transparent"
                                    w="full"
                                    px="2"
                                    placeholder="https://example.com/page"
                                    _focus={{
                                      bg: 'blue.50',
                                      borderColor: 'blue.300',
                                      borderRadius: 'md',
                                    }}
                                    _hover={{
                                      bg: 'gray.50',
                                      borderColor: 'gray.300',
                                    }}
                                  />
                                </Table.Cell>
                                <Table.Cell
                                  textAlign="center"
                                  py="2"
                                  px="3"
                                  onClick={(e) => e.stopPropagation()}
                                >
                                  <IconButton
                                    type="button"
                                    variant="ghost"
                                    size="sm"
                                    onClick={(e) => {
                                      e.stopPropagation();
                                      handleToggleRuleExpanded(index, false);
                                    }}
                                    aria-label="크롤링 규칙 토글"
                                    colorPalette="gray"
                                  >
                                    <Icon
                                      as={
                                        expandedRuleIndices.has(index)
                                          ? LuChevronUp
                                          : LuChevronDown
                                      }
                                    />
                                  </IconButton>
                                </Table.Cell>
                                <Table.Cell textAlign="center">
                                  <IconButton
                                    type="button"
                                    variant="ghost"
                                    size="sm"
                                    onClick={() => handleRemoveSubUrl(index)}
                                    aria-label="삭제"
                                    colorPalette="red"
                                    _hover={{ borderColor: 'brand.500' }}
                                    _focus={{
                                      outline: 'none',
                                      boxShadow: 'none',
                                      borderColor: 'brand.500',
                                    }}
                                    _focusVisible={{
                                      outline: 'none',
                                      boxShadow: 'none',
                                      borderColor: 'brand.500',
                                    }}
                                  >
                                    <LuX />
                                  </IconButton>
                                </Table.Cell>
                              </Table.Row>
                              {expandedRuleIndices.has(index) && (
                                <Table.Row>
                                  <Table.Cell colSpan={4} py="4" px="3">
                                    <VStack align="stretch" gap="2">
                                      <Text fontSize="sm" fontWeight="medium">
                                        크롤링 규칙 JSON
                                      </Text>
                                      <Textarea
                                        value={
                                          subUrl.crawl_rule_json_string ??
                                          (subUrl.crawl_rule_json
                                            ? JSON.stringify(
                                                subUrl.crawl_rule_json,
                                                null,
                                                2
                                              )
                                            : '')
                                        }
                                        onChange={(e) =>
                                          handleRuleJsonChange(
                                            index,
                                            e.target.value,
                                            false
                                          )
                                        }
                                        placeholder='{"key": "value"}'
                                        fontSize="sm"
                                        fontFamily="mono"
                                        minH="200px"
                                        resize="vertical"
                                      />
                                    </VStack>
                                  </Table.Cell>
                                </Table.Row>
                              )}
                            </React.Fragment>
                          ))}
                        </Table.Body>
                      </Table.Root>
                    </Box>
                  </>
                )}

                {/* 새 항목 추가 */}
                <Box mt="3">
                  <BaseButton
                    type="button"
                    variant="outline"
                    size="md"
                    onClick={handleAddSubUrl}
                    w="full"
                    _hover={{ borderColor: 'brand.500' }}
                    _focus={{
                      outline: 'none',
                      boxShadow: 'none',
                      borderColor: 'brand.500',
                    }}
                    _focusVisible={{
                      outline: 'none',
                      boxShadow: 'none',
                      borderColor: 'brand.500',
                    }}
                  >
                    <LuPlus />
                    추가
                  </BaseButton>
                </Box>
              </Box>
            </VStack>
          </form>
        </Modal>
      </Container>
    </Box>
  );
};

export default CrawlingPage;

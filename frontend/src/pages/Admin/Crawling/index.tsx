import { useState, useEffect } from "react";
import {
  Box,
  Container,
  VStack,
  Text,
  Card,
  Table,
  Spinner,
  Flex,
  IconButton,
  Input,
  InputGroup,
  RadioGroup,
  Button,
} from "@chakra-ui/react";
import BaseButton from "../../../components/common/basebutton/BaseButton";
import TextInput from "../../../components/common/input/TextInput";
import { LuPlus, LuPower, LuX, LuSearch } from "react-icons/lu";
import {
  FiChevronLeft,
  FiChevronRight,
  FiChevronsLeft,
  FiChevronsRight,
} from "react-icons/fi";

interface SubUrl {
  name: string;
  url: string;
  is_active?: boolean;
}

interface CrawlSite {
  id: string;
  site_name: string;
  site_url: string;
  sub_urls: SubUrl[] | null;
  is_active: boolean;
}

const CrawlingPage = () => {
  const [sites, setSites] = useState<CrawlSite[]>([]);
  const [loading, setLoading] = useState(true);
  const [showModal, setShowModal] = useState(false);
  const [selectedSite, setSelectedSite] = useState<CrawlSite | null>(null);
  const [searchQuery, setSearchQuery] = useState("");
  const [selectedSiteId, setSelectedSiteId] = useState<string>("");
  const [currentPage, setCurrentPage] = useState(1);
  const [siteUrl, setSiteUrl] = useState("");
  const [subUrls, setSubUrls] = useState<SubUrl[]>([]);
  const [newSubUrlName, setNewSubUrlName] = useState("");
  const [newSubUrlAddress, setNewSubUrlAddress] = useState("");
  const itemsPerPage = 10;
  const totalSites = 189;

  useEffect(() => {
    loadSites();
  }, []);

  const loadSites = async () => {
    try {
      // Mock 데이터 (이미지에 맞춘 데이터)
      const mockSites: CrawlSite[] = [
        {
          id: "1",
          site_name: "진주시청",
          site_url: "https://www.jinju.go.kr/main.web",
          sub_urls: [
            {
              name: "진주축제",
              url: "https://www.jinju.go.kr/00130/00139/06912.web",
              is_active: true,
            },
          ],
          is_active: true,
        },
        {
          id: "2",
          site_name: "서울시청",
          site_url: "https://www.seoul.go.kr/main/index.jsp",
          sub_urls: [
            {
              name: "행사 및 축제",
              url: "https://www.seoul.go.kr/events",
              is_active: true,
            },
          ],
          is_active: true,
        },
        {
          id: "3",
          site_name: "부산시청",
          site_url: "https://www.busan.go.kr/main",
          sub_urls: [
            {
              name: "공지사항",
              url: "https://www.busan.go.kr/notice",
              is_active: true,
            },
            {
              name: "보도자료",
              url: "https://www.busan.go.kr/news",
              is_active: true,
            },
          ],
          is_active: true,
        },
        ...Array.from({ length: 20 }, (_, i) => ({
          id: `${i + 4}`,
          site_name: `진주시청`,
          site_url: "https://www.jinju.go.kr/main.web",
          sub_urls: [
            {
              name: "진주축제",
              url: "https://www.jinju.go.kr/00130/00139/06912.web",
              is_active: true,
            },
          ],
          is_active: true,
        })),
      ];

      setSites(mockSites);
    } catch (error) {
      console.error("크롤링 사이트 로드 실패:", error);
    } finally {
      setLoading(false);
    }
  };

  const handleSiteClick = (site: CrawlSite) => {
    setSelectedSite(site);
    setSiteUrl(site.site_url);
    setSubUrls(site.sub_urls || []);
    setShowModal(true);
  };

  const handleCloseModal = () => {
    setShowModal(false);
    setSelectedSite(null);
    setSiteUrl("");
    setSubUrls([]);
    setNewSubUrlName("");
    setNewSubUrlAddress("");
  };

  const handleConfirm = () => {
    if (selectedSite) {
      setSites(
        sites.map((site) =>
          site.id === selectedSite.id
            ? {
                ...site,
                site_url: siteUrl,
                sub_urls: subUrls,
              }
            : site
        )
      );
    }
    handleCloseModal();
  };

  const handleEditSubUrl = (index: number) => {
    // 수정 로직 (실제로는 편집 모드로 전환)
    console.log("Edit sub URL:", subUrls[index]);
  };

  const handleToggleSubUrlActive = (index: number) => {
    setSubUrls(
      subUrls.map((subUrl, idx) =>
        idx === index ? { ...subUrl, is_active: !subUrl.is_active } : subUrl
      )
    );
  };

  const handleAddNewSubUrl = () => {
    if (newSubUrlName && newSubUrlAddress) {
      setSubUrls([
        ...subUrls,
        { name: newSubUrlName, url: newSubUrlAddress, is_active: true },
      ]);
      setNewSubUrlName("");
      setNewSubUrlAddress("");
    }
  };

  const filteredSites = sites.filter((site) =>
    site.site_name.toLowerCase().includes(searchQuery.toLowerCase())
  );

  const totalPages = Math.ceil(filteredSites.length / itemsPerPage);
  const startIndex = (currentPage - 1) * itemsPerPage;
  const endIndex = startIndex + itemsPerPage;
  const currentSites = filteredSites.slice(startIndex, endIndex);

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
    <Box minH="100vh" bg="gray.50">
      <Container maxW="7xl" px="4" py="8">
        {/* 헤더 */}
        <VStack align="stretch" gap="6" mb="6">
          <Text fontSize="2xl" fontWeight="bold" color="gray.800">
            총 {totalSites}개의 사이트를 크롤링하고 있습니다
          </Text>

          {/* 검색 및 추가 버튼 */}
          <Flex justify="space-between" align="center" gap="4">
            <InputGroup
              maxW="400px"
              startElement={<LuSearch color="gray.400" />}
            >
              <Input
                placeholder="사이트 검색"
                value={searchQuery}
                onChange={(e) => {
                  setSearchQuery(e.target.value);
                  setCurrentPage(1);
                }}
                borderRadius="md"
                bg="white"
              />
            </InputGroup>

            <BaseButton
              onClick={() => {
                setSelectedSite(null);
                setSiteUrl("");
                setSubUrls([]);
                setShowModal(true);
              }}
              color="black"
              w="auto"
              size="md"
            >
              <LuPlus />
              사이트 추가
            </BaseButton>
          </Flex>
        </VStack>

        {/* 테이블 */}
        <Card.Root variant="elevated" bg="white">
          <Table.Root variant="outline">
            <Table.Header>
              <Table.Row>
                <Table.ColumnHeader w="50px"></Table.ColumnHeader>
                <Table.ColumnHeader>사이트 이름</Table.ColumnHeader>
                <Table.ColumnHeader>사이트 주소</Table.ColumnHeader>
                <Table.ColumnHeader>크롤링 대상 URL</Table.ColumnHeader>
                <Table.ColumnHeader w="80px">상태</Table.ColumnHeader>
              </Table.Row>
            </Table.Header>
            <Table.Body>
              {currentSites.map((site) => (
                <Table.Row
                  key={site.id}
                  _hover={{ bg: "gray.50", cursor: "pointer" }}
                  onClick={() => handleSiteClick(site)}
                >
                  <Table.Cell>
                    <RadioGroup.Root
                      value={selectedSiteId || ""}
                      onValueChange={(e) => setSelectedSiteId(e.value || "")}
                    >
                      <RadioGroup.Item value={site.id} />
                    </RadioGroup.Root>
                  </Table.Cell>
                  <Table.Cell>
                    <Text fontWeight="medium">{site.site_name}</Text>
                  </Table.Cell>
                  <Table.Cell>
                    <Text fontSize="sm" color="gray.600">
                      {site.site_url}
                    </Text>
                  </Table.Cell>
                  <Table.Cell>
                    {site.sub_urls && site.sub_urls.length > 0 ? (
                      <Text fontSize="sm" color="gray.600">
                        {site.sub_urls.map((sub) => sub.name).join(", ")}
                      </Text>
                    ) : (
                      <Text fontSize="sm" color="gray.400">
                        -
                      </Text>
                    )}
                  </Table.Cell>
                  <Table.Cell>
                    <IconButton
                      variant="ghost"
                      colorPalette={site.is_active ? "green" : "gray"}
                      size="sm"
                      onClick={(e) => {
                        e.stopPropagation();
                        setSites(
                          sites.map((s) =>
                            s.id === site.id
                              ? { ...s, is_active: !s.is_active }
                              : s
                          )
                        );
                      }}
                    >
                      <LuPower />
                    </IconButton>
                  </Table.Cell>
                </Table.Row>
              ))}
            </Table.Body>
          </Table.Root>
        </Card.Root>

        {/* 페이지네이션 */}
        <Flex justify="center" align="center" gap="2" mt="6">
          <IconButton
            aria-label="첫 페이지"
            onClick={() => setCurrentPage(1)}
            disabled={currentPage === 1}
            variant="outline"
            size="sm"
          >
            <FiChevronsLeft />
          </IconButton>
          <IconButton
            aria-label="이전 페이지"
            onClick={() => setCurrentPage((prev) => Math.max(1, prev - 1))}
            disabled={currentPage === 1}
            variant="outline"
            size="sm"
          >
            <FiChevronLeft />
          </IconButton>
          {Array.from({ length: Math.min(5, totalPages) }, (_, i) => {
            let pageNum;
            if (totalPages <= 5) {
              pageNum = i + 1;
            } else if (currentPage <= 3) {
              pageNum = i + 1;
            } else if (currentPage >= totalPages - 2) {
              pageNum = totalPages - 4 + i;
            } else {
              pageNum = currentPage - 2 + i;
            }

            return (
              <Button
                key={pageNum}
                onClick={() => setCurrentPage(pageNum)}
                variant={currentPage === pageNum ? "solid" : "outline"}
                colorPalette={currentPage === pageNum ? "brand" : "gray"}
                size="sm"
                minW="40px"
              >
                {pageNum}
              </Button>
            );
          })}
          <IconButton
            aria-label="다음 페이지"
            onClick={() =>
              setCurrentPage((prev) => Math.min(totalPages, prev + 1))
            }
            disabled={currentPage === totalPages}
            variant="outline"
            size="sm"
          >
            <FiChevronRight />
          </IconButton>
          <IconButton
            aria-label="마지막 페이지"
            onClick={() => setCurrentPage(totalPages)}
            disabled={currentPage === totalPages}
            variant="outline"
            size="sm"
          >
            <FiChevronsRight />
          </IconButton>
        </Flex>
      </Container>

      {/* 모달 */}
      {showModal && (
        <Box
          position="fixed"
          inset="0"
          bg="blackAlpha.500"
          display="flex"
          alignItems="center"
          justifyContent="center"
          p="4"
          zIndex="50"
          onClick={handleCloseModal}
        >
          <Card.Root
            maxW="4xl"
            w="full"
            maxH="90vh"
            overflowY="auto"
            bg="white"
            onClick={(e) => e.stopPropagation()}
          >
            <Card.Header borderBottom="1px" borderColor="gray.200">
              <Flex justify="space-between" align="center">
                <Text fontSize="2xl" fontWeight="bold">
                  {selectedSite?.site_name || "새 사이트"}
                </Text>
                <IconButton
                  aria-label="닫기"
                  variant="ghost"
                  onClick={handleCloseModal}
                >
                  <LuX />
                </IconButton>
              </Flex>
            </Card.Header>

            <Card.Body>
              <VStack align="stretch" gap="6">
                {/* 사이트 URL */}
                <Box>
                  <Text fontSize="sm" fontWeight="medium" mb="2">
                    사이트 URL
                  </Text>
                  <TextInput
                    value={siteUrl}
                    onChange={(e) => setSiteUrl(e.target.value)}
                    placeholder="https://example.com"
                  />
                </Box>

                {/* 크롤링 대상 URL */}
                <Box>
                  <Text fontSize="sm" fontWeight="medium" mb="4">
                    크롤링 대상 URL
                  </Text>

                  {/* 기존 URL 테이블 */}
                  {subUrls.length > 0 && (
                    <Table.Root variant="outline" mb="4">
                      <Table.Header>
                        <Table.Row>
                          <Table.ColumnHeader>이름</Table.ColumnHeader>
                          <Table.ColumnHeader>URL</Table.ColumnHeader>
                          <Table.ColumnHeader w="100px">
                            작업
                          </Table.ColumnHeader>
                          <Table.ColumnHeader w="80px">상태</Table.ColumnHeader>
                        </Table.Row>
                      </Table.Header>
                      <Table.Body>
                        {subUrls.map((subUrl, index) => (
                          <Table.Row key={index}>
                            <Table.Cell>
                              <Text fontSize="sm">{subUrl.name}</Text>
                            </Table.Cell>
                            <Table.Cell>
                              <Text fontSize="sm" color="gray.600">
                                {subUrl.url}
                              </Text>
                            </Table.Cell>
                            <Table.Cell>
                              <Button
                                size="sm"
                                variant="outline"
                                onClick={() => handleEditSubUrl(index)}
                              >
                                수정
                              </Button>
                            </Table.Cell>
                            <Table.Cell>
                              <IconButton
                                variant="ghost"
                                colorPalette={
                                  subUrl.is_active ? "green" : "gray"
                                }
                                size="sm"
                                onClick={() => handleToggleSubUrlActive(index)}
                              >
                                <LuPower />
                              </IconButton>
                            </Table.Cell>
                          </Table.Row>
                        ))}
                      </Table.Body>
                    </Table.Root>
                  )}

                  {/* 새 URL 추가 */}
                  <VStack align="stretch" gap="2" mt="4">
                    <TextInput
                      value={newSubUrlName}
                      onChange={(e) => setNewSubUrlName(e.target.value)}
                      placeholder="이름 입력"
                      onKeyDown={(e) => {
                        if (e.key === "Enter") {
                          e.preventDefault();
                          handleAddNewSubUrl();
                        }
                      }}
                    />
                    <TextInput
                      value={newSubUrlAddress}
                      onChange={(e) => setNewSubUrlAddress(e.target.value)}
                      placeholder="주소 입력"
                      type="url"
                      onKeyDown={(e) => {
                        if (e.key === "Enter") {
                          e.preventDefault();
                          handleAddNewSubUrl();
                        }
                      }}
                    />
                    {(newSubUrlName || newSubUrlAddress) && (
                      <BaseButton
                        onClick={handleAddNewSubUrl}
                        color="gray"
                        size="sm"
                        w="auto"
                        alignSelf="flex-end"
                      >
                        <LuPlus />
                        추가
                      </BaseButton>
                    )}
                  </VStack>
                </Box>
              </VStack>

              <Flex justify="flex-end" mt="6">
                <BaseButton onClick={handleConfirm} color="black">
                  확인
                </BaseButton>
              </Flex>
            </Card.Body>
          </Card.Root>
        </Box>
      )}
    </Box>
  );
};

export default CrawlingPage;

import React, { useState, useEffect } from "react";
import { Link as ChakraLink } from "@chakra-ui/react";
import {
  Box,
  Container,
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
} from "@chakra-ui/react";
import BaseButton from "../../../components/common/basebutton/BaseButton";
import TextInput from "../../../components/common/input/TextInput";
import {
  LuPlus,
  LuPencil,
  LuTrash2,
  LuPower,
  LuPowerOff,
  LuX,
} from "react-icons/lu";

interface SubUrl {
  name: string;
  url: string;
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
  const [editingSite, setEditingSite] = useState<CrawlSite | null>(null);
  const [formData, setFormData] = useState({
    site_name: "",
    site_url: "",
    site_description: "",
  });
  const [subUrls, setSubUrls] = useState<SubUrl[]>([]);

  useEffect(() => {
    loadSites();
  }, []);

  const loadSites = async () => {
    try {
      // Mock 데이터로 대체 (실제 Supabase 대신)
      const mockSites: CrawlSite[] = [
        {
          id: "1",
          site_name: "부산시청",
          site_url: "https://www.busan.go.kr",
          site_description: "부산광역시 공식 홈페이지",
          sub_urls: [
            { name: "공지사항", url: "https://www.busan.go.kr/notice" },
            { name: "보도자료", url: "https://www.busan.go.kr/news" },
          ],
          crawl_policy: null,
          is_active: true,
          created_at: "2024-01-01T00:00:00Z",
          updated_at: "2024-01-01T00:00:00Z",
        },
        {
          id: "2",
          site_name: "서울시청",
          site_url: "https://www.seoul.go.kr",
          site_description: "서울특별시 공식 홈페이지",
          sub_urls: null,
          crawl_policy: null,
          is_active: false,
          created_at: "2024-01-02T00:00:00Z",
          updated_at: "2024-01-02T00:00:00Z",
        },
      ];

      setSites(mockSites);
    } catch (error) {
      console.error("크롤링 사이트 로드 실패:", error);
    } finally {
      setLoading(false);
    }
  };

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

      setFormData({ site_name: "", site_url: "", site_description: "" });
      setSubUrls([]);
      setShowAddModal(false);
      setEditingSite(null);
    } catch (error) {
      console.error("사이트 저장 실패:", error);
      alert("사이트 저장에 실패했습니다.");
    }
  };

  const handleEdit = (site: CrawlSite) => {
    setEditingSite(site);
    setFormData({
      site_name: site.site_name,
      site_url: site.site_url,
      site_description: site.site_description || "",
    });
    setSubUrls(site.sub_urls || []);
    setShowAddModal(true);
  };

  const handleDelete = async (id: string) => {
    if (!confirm("정말 삭제하시겠습니까?")) return;

    try {
      setSites(sites.filter((site) => site.id !== id));
    } catch (error) {
      console.error("사이트 삭제 실패:", error);
      alert("사이트 삭제에 실패했습니다.");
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
      console.error("상태 변경 실패:", error);
      alert("상태 변경에 실패했습니다.");
    }
  };

  const handleCloseModal = () => {
    setShowAddModal(false);
    setEditingSite(null);
    setFormData({ site_name: "", site_url: "", site_description: "" });
    setSubUrls([]);
  };

  const handleAddSubUrl = () => {
    setSubUrls([...subUrls, { name: "", url: "" }]);
  };

  const handleRemoveSubUrl = (index: number) => {
    setSubUrls(subUrls.filter((_, i) => i !== index));
  };

  const handleSubUrlChange = (
    index: number,
    field: "name" | "url",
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
    <Box minH="100vh" bg="gray.50">
      {/* Main Content */}
      <Container maxW="7xl" px="4" py="8">
        <Flex justify="space-between" align="center" mb="6">
          <Text color="gray.600">총 {sites.length}개의 크롤링 사이트</Text>
          <BaseButton
            onClick={() => setShowAddModal(true)}
            color="black"
            w="auto"
            size="md"
          >
            <LuPlus />
            사이트 추가
          </BaseButton>
        </Flex>

        <Card.Root variant="elevated">
          {sites.length === 0 ? (
            <Box textAlign="center" py="12" color="gray.500">
              등록된 크롤링 사이트가 없습니다.
            </Box>
          ) : (
            <Table.Root variant="outline">
              <Table.Header>
                <Table.Row>
                  <Table.ColumnHeader minW="150px">
                    사이트 이름
                  </Table.ColumnHeader>
                  <Table.ColumnHeader minW="200px">
                    사이트 주소
                  </Table.ColumnHeader>
                  <Table.ColumnHeader minW="150px">
                    사이트 설명
                  </Table.ColumnHeader>
                  <Table.ColumnHeader minW="150px">하위 URL</Table.ColumnHeader>
                  <Table.ColumnHeader minW="80px">상태</Table.ColumnHeader>
                  <Table.ColumnHeader minW="100px">등록일</Table.ColumnHeader>
                  <Table.ColumnHeader textAlign="right" minW="100px">
                    작업
                  </Table.ColumnHeader>
                </Table.Row>
              </Table.Header>
              <Table.Body>
                {sites.map((site) => (
                  <Table.Row key={site.id} _hover={{ bg: "gray.50" }}>
                    <Table.Cell>
                      <Text fontWeight="bold">{site.site_name}</Text>
                    </Table.Cell>
                    <Table.Cell>
                      <ChakraLink
                        href={site.site_url}
                        target="_blank"
                        rel="noopener noreferrer"
                        color="blue.600"
                        _hover={{ textDecoration: "underline" }}
                      >
                        {site.site_url}
                      </ChakraLink>
                    </Table.Cell>
                    <Table.Cell>
                      <Text
                        maxW="150px"
                        overflow="hidden"
                        textOverflow="ellipsis"
                        whiteSpace="nowrap"
                        title={site.site_description || "-"}
                      >
                        {site.site_description || "-"}
                      </Text>
                    </Table.Cell>
                    <Table.Cell>
                      {site.sub_urls && site.sub_urls.length > 0 ? (
                        <HStack gap="1" flexWrap="wrap">
                          {site.sub_urls.slice(0, 3).map((subUrl, idx) => (
                            <ChakraLink
                              key={idx}
                              href={subUrl.url}
                              target="_blank"
                              rel="noopener noreferrer"
                              fontSize="xs"
                              bg="gray.100"
                              color="gray.600"
                              px="2"
                              py="1"
                              rounded="md"
                              _hover={{ bg: "blue.100", color: "blue.600" }}
                              title={subUrl.url}
                            >
                              {subUrl.name}
                            </ChakraLink>
                          ))}
                          {site.sub_urls.length > 3 && (
                            <Badge variant="subtle" fontSize="xs">
                              +{site.sub_urls.length - 3}
                            </Badge>
                          )}
                        </HStack>
                      ) : (
                        <Text color="gray.400">-</Text>
                      )}
                    </Table.Cell>
                    <Table.Cell>
                      <IconButton
                        onClick={() => handleToggleActive(site)}
                        variant="ghost"
                        colorPalette={site.is_active ? "green" : "gray"}
                        title={site.is_active ? "활성화" : "비활성화"}
                      >
                        {site.is_active ? <LuPower /> : <LuPowerOff />}
                      </IconButton>
                    </Table.Cell>
                    <Table.Cell>
                      <Text fontSize="sm" color="gray.500">
                        {new Date(site.created_at).toLocaleDateString("ko-KR")}
                      </Text>
                    </Table.Cell>
                    <Table.Cell>
                      <HStack gap="2" justify="flex-end">
                        <IconButton
                          onClick={() => handleEdit(site)}
                          variant="ghost"
                          colorPalette="blue"
                          title="수정"
                        >
                          <LuPencil />
                        </IconButton>
                        <IconButton
                          onClick={() => handleDelete(site.id)}
                          variant="ghost"
                          colorPalette="red"
                          title="삭제"
                        >
                          <LuTrash2 />
                        </IconButton>
                      </HStack>
                    </Table.Cell>
                  </Table.Row>
                ))}
              </Table.Body>
            </Table.Root>
          )}
        </Card.Root>
      </Container>

      {/* Modal */}
      {showAddModal && (
        <Box
          position="fixed"
          inset="0"
          bg="blackAlpha.500"
          display="flex"
          alignItems="center"
          justifyContent="center"
          p="4"
          zIndex="50"
        >
          <Card.Root maxW="2xl" w="full" maxH="90vh" overflowY="auto">
            <Card.Header borderBottom="1px" borderColor="gray.200">
              <Text fontSize="2xl" fontWeight="bold">
                {editingSite ? "사이트 수정" : "사이트 추가"}
              </Text>
            </Card.Header>

            <Card.Body>
              <form onSubmit={handleSubmit}>
                <VStack gap="4">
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
                                  handleSubUrlChange(
                                    index,
                                    "name",
                                    e.target.value
                                  )
                                }
                                placeholder="페이지 이름 또는 설명"
                                size="sm"
                              />
                              <TextInput
                                type="url"
                                value={subUrl.url}
                                onChange={(e) =>
                                  handleSubUrlChange(
                                    index,
                                    "url",
                                    e.target.value
                                  )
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

                <HStack gap="3" mt="6">
                  <BaseButton type="submit" flex="1" color="black">
                    {editingSite ? "수정하기" : "추가하기"}
                  </BaseButton>
                  <BaseButton
                    type="button"
                    onClick={handleCloseModal}
                    flex="1"
                    color="gray"
                  >
                    취소
                  </BaseButton>
                </HStack>
              </form>
            </Card.Body>
          </Card.Root>
        </Box>
      )}
    </Box>
  );
};

export default CrawlingPage;

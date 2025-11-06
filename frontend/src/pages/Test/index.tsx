import { useState, useEffect } from 'react';
import {
  Box,
  Container,
  Heading,
  VStack,
  Text,
  Card,
  HStack,
  Badge,
  Spinner,
  Dialog,
  Portal,
  CloseButton,
  Link,
} from '@chakra-ui/react';

interface ContentItem {
  title: string;
  date: string;
  url: string;
  office: string;
  attachments: Array<{
    filename: string;
    file_url: string;
    local_path: string | null;
    s3_key: string | null;
  }>;
  summary: string | null;
  content: string | null;
  extraction_status: string;
}

const HtmlRenderer = () => {
  const [contents, setContents] = useState<ContentItem[]>([]);
  const [loading, setLoading] = useState(true);
  const [selectedItem, setSelectedItem] = useState<ContentItem | null>(null);
  const [isModalOpen, setIsModalOpen] = useState(false);

  useEffect(() => {
    loadContents();
  }, []);

  const loadContents = async () => {
    try {
      setLoading(true);
      // JSON 파일을 public 폴더에서 로드하거나 직접 경로로 로드
      const response = await fetch(
        '/data/extracted_contents_with_content.json'
      );
      if (!response.ok) {
        // public 폴더에 없으면 직접 경로 시도
        const altResponse = await fetch(
          'http://localhost:8000/data/extracted_contents_with_content.json'
        );
        if (!altResponse.ok) {
          throw new Error('데이터를 불러올 수 없습니다.');
        }
        const data = await altResponse.json();
        setContents(data);
      } else {
        const data = await response.json();
        setContents(data);
      }
    } catch (error) {
      console.error('데이터 로드 실패:', error);
    } finally {
      setLoading(false);
    }
  };

  // JSON 이스케이프 시퀀스를 실제 문자로 변환
  const processHtmlString = (str: string | null): string => {
    if (!str) return '';

    // JSON 문자열에서 따옴표 제거 (있으면)
    let processed = str.trim();
    if (processed.startsWith('"') && processed.endsWith('"')) {
      processed = processed.slice(1, -1);
    }

    // 이스케이프 시퀀스 처리
    processed = processed.replace(/\\n/g, '\n');
    processed = processed.replace(/\\r\\n/g, '\n');
    processed = processed.replace(/\\r/g, '\n');
    processed = processed.replace(/\\"/g, '"');
    processed = processed.replace(/\\'/g, "'");
    processed = processed.replace(/\\\\/g, '\\');

    return processed;
  };

  const handleItemClick = (item: ContentItem) => {
    setSelectedItem(item);
    setIsModalOpen(true);
  };

  const handleCloseModal = () => {
    setIsModalOpen(false);
    setSelectedItem(null);
  };

  return (
    <Container maxW="1200px" py={8}>
      <VStack gap={6} align="stretch">
        <Heading size="lg">📰 크롤링 콘텐츠 뷰어</Heading>

        {loading ? (
          <Box textAlign="center" py={10}>
            <Spinner size="xl" />
            <Text mt={4} color="fg.muted">
              데이터를 불러오는 중...
            </Text>
          </Box>
        ) : (
          <>
            <Text color="fg.muted">
              총 {contents.length}개의 콘텐츠 | HTML 포함:{' '}
              {contents.filter((c) => c.content).length}개
            </Text>

            <VStack gap={4} align="stretch">
              {contents.map((item, index) => (
                <Card.Root
                  key={index}
                  cursor="pointer"
                  _hover={{ shadow: 'md' }}
                  onClick={() => handleItemClick(item)}
                >
                  <Card.Body>
                    <HStack justify="space-between" align="start" mb={2}>
                      <Box flex={1}>
                        <Heading size="md" mb={2}>
                          {item.title}
                        </Heading>
                        <HStack gap={3} mb={2}>
                          <Badge colorPalette="green">{item.office}</Badge>
                          <Text fontSize="sm" color="fg.muted">
                            {item.date}
                          </Text>
                        </HStack>
                        <Box
                          fontSize="sm"
                          color="fg.muted"
                          lineHeight="1.6"
                          overflow="hidden"
                          textOverflow="ellipsis"
                          display="-webkit-box"
                          css={{
                            WebkitLineClamp: 2,
                            WebkitBoxOrient: 'vertical',
                          }}
                        >
                          {item.summary?.substring(0, 150)}
                          {item.summary && item.summary.length > 150
                            ? '...'
                            : ''}
                        </Box>
                        {item.attachments && item.attachments.length > 0 && (
                          <Text fontSize="xs" color="fg.subtle" mt={2}>
                            📎 첨부파일 {item.attachments.length}개
                          </Text>
                        )}
                      </Box>
                    </HStack>
                  </Card.Body>
                </Card.Root>
              ))}
            </VStack>
          </>
        )}

        {/* Dialog for content rendering */}
        <Dialog.Root
          open={isModalOpen}
          onOpenChange={(e) => {
            if (!e.open) handleCloseModal();
          }}
          size="xl"
        >
          <Portal>
            <Dialog.Backdrop />
            <Dialog.Positioner>
              <Dialog.Content maxW="900px" maxH="90vh">
                <Dialog.Header>
                  <VStack align="stretch" gap={2}>
                    <Heading size="lg">{selectedItem?.title}</Heading>
                    <HStack gap={3}>
                      <Badge colorPalette="green">{selectedItem?.office}</Badge>
                      <Text fontSize="sm" color="fg.muted">
                        {selectedItem?.date}
                      </Text>
                      {selectedItem?.url && (
                        <Link
                          href={selectedItem.url}
                          target="_blank"
                          rel="noopener noreferrer"
                          fontSize="sm"
                          color="blue.500"
                          textDecoration="underline"
                        >
                          🔗 원문 보기
                        </Link>
                      )}
                    </HStack>
                  </VStack>
                </Dialog.Header>
                <Dialog.CloseTrigger asChild>
                  <CloseButton size="sm" />
                </Dialog.CloseTrigger>
                <Dialog.Body>
                  <Box
                    p={6}
                    borderWidth="1px"
                    borderColor="border.subtle"
                    borderRadius="md"
                    bg="bg.panel"
                    maxH="70vh"
                    overflowY="auto"
                  >
                    {selectedItem?.content ? (
                      <Box
                        dangerouslySetInnerHTML={{
                          __html: processHtmlString(selectedItem.content),
                        }}
                        lineHeight="1.8"
                        color="fg"
                        css={{
                          '& img': {
                            maxWidth: '100%',
                            height: 'auto',
                            margin: '10px 0',
                          },
                          '& table': {
                            width: '100%',
                            borderCollapse: 'collapse',
                            margin: '15px 0',
                          },
                          '& table td, & table th': {
                            border: '1px solid',
                            borderColor: 'border.subtle',
                            padding: '8px',
                          },
                          '& table th': {
                            bg: 'bg.muted',
                            fontWeight: 'bold',
                          },
                        }}
                      />
                    ) : selectedItem?.summary ? (
                      <Text
                        as="pre"
                        whiteSpace="pre-wrap"
                        fontFamily="inherit"
                        lineHeight="1.8"
                      >
                        {selectedItem.summary}
                      </Text>
                    ) : (
                      <Text color="fg.muted" textAlign="center" py={10}>
                        내용이 없습니다.
                      </Text>
                    )}
                  </Box>
                </Dialog.Body>
              </Dialog.Content>
            </Dialog.Positioner>
          </Portal>
        </Dialog.Root>
      </VStack>
    </Container>
  );
};

export default HtmlRenderer;

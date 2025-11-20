import {
  Box,
  Card,
  HStack,
  Heading,
  Icon,
  Image,
  Link,
  Separator,
  Text,
  VStack,
} from '@chakra-ui/react';
import { ExternalLink } from 'lucide-react';
import { processHtmlString, isHtmlContent } from '@/utils/htmlUtils';
import BookmarkButton from './BookmarkButton';

export interface DetailCardProps {
  // 기본 정보
  title: string;
  content: string;
  date: string;
  dateLabel?: string;
  views?: number;

  // 출처 정보
  source?: {
    id?: number;
    name: string;
    url: string;
    regionCode?: string;
  };

  // 미디어
  image?: {
    src: string;
    alt: string;
  };
  thumbnailUrl?: string;
  children?: React.ReactNode; // 커스텀 이미지 영역 (예: ImageCarousel)

  // 분류 및 상태
  category?: string;
  status?: string;

  // 북마크
  announcementId?: number; // 북마크용 공지사항 ID
  isBookmarked?: boolean; // 북마크 상태 (상세조회 API에서 받아온 값)
}

const DetailCard = ({
  title,
  content,
  date,
  dateLabel = "기간",
  views,
  source,
  image,
  thumbnailUrl,
  children,
  announcementId,
  isBookmarked,
}: DetailCardProps) => {
  return (
    <Card.Root variant="subtle" border="none" boxShadow="none" bg="transparent">
      <Card.Body p={{ base: 4, md: 8 }}>
        {/* 제목과 북마크 */}
        <HStack pb={4}>
          {announcementId && (
            <BookmarkButton
              announcementId={announcementId}
              initialIsBookmarked={isBookmarked}
            />
          )}
          <Heading
            as="h1"
            fontSize={{ base: 'xl', md: '2xl' }}
            fontWeight="bold"
            color="gray.900"
            lineHeight="1.4"
            flex={1}
          >
            {title}
          </Heading>
        </HStack>
        <VStack align="stretch" gap={0}>
          {/* 구분선 (상단) */}
          <Separator borderColor="gray.500" />
          {/* 메타 정보 테이블 (한 행) */}
          <HStack
            py={3}
            borderBottom="1px solid"
            borderColor="gray.300"
            justify="space-between"
            fontSize="sm"
            flexWrap="wrap"
            gap={0}
          >
            {/* 왼쪽 그룹: 작성일/기간 + 출처 */}
            <HStack gap={{ base: 4, md: 8 }} flexWrap="wrap">
              {/* 작성일/기간 */}
              <HStack gap="65px">
                <Text color="gray.400" fontWeight="medium" minW="fit-content">
                  {dateLabel}
                </Text>
                <Text color="gray.600">{date}</Text>
              </HStack>

              {/* 출처 */}
              {source && (
                <HStack gap="65px">
                  <Text color="gray.400" fontWeight="medium" minW="fit-content">
                    출처
                  </Text>
                  <Link
                    href={source.url}
                    target="_blank"
                    rel="noopener noreferrer"
                    color="gray.600"
                    _hover={{
                      textDecoration: 'underline',
                      color: 'brand.500',
                    }}
                  >
                    <HStack gap={1}>
                      <Text>{source.name}</Text>
                      <Icon as={ExternalLink} boxSize={3} />
                    </HStack>
                  </Link>
                </HStack>
              )}
            </HStack>

            {/* 오른쪽: 조회수 */}
            {views && (
              <HStack gap="65px">
                <Text color="gray.400" fontWeight="medium" minW="fit-content">
                  조회수
                </Text>
                <Text color="gray.600">{views.toLocaleString()}회</Text>
              </HStack>
            )}
          </HStack>

          {/* 구분선 (하단) - 제거하거나 유지 */}
          {/* <Separator borderColor="gray.300" /> */}

          {/* 본문 내용 */}
          <Box py={4}>
            {isHtmlContent(content) ? (
              <Box
                dangerouslySetInnerHTML={{
                  __html: processHtmlString(content),
                }}
                lineHeight="1.8"
                color="gray.700"
                fontSize="md"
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
                    borderColor: 'gray.300',
                    padding: '8px',
                  },
                  '& table th': {
                    backgroundColor: 'gray.100',
                    fontWeight: 'bold',
                  },
                }}
              />
            ) : (
              <Text
                whiteSpace="pre-line"
                lineHeight="1.8"
                color="gray.700"
                fontSize="md"
              >
                {content}
              </Text>
            )}
          </Box>

          {/* 커스텀 children (예: ImageCarousel) 또는 기본 이미지 */}
          {children ? (
            <Box>{children}</Box>
          ) : (
            (image || thumbnailUrl) && (
              <Box>
                <Image
                  src={image?.src || thumbnailUrl}
                  alt={image?.alt || title}
                  borderRadius="md"
                  w="full"
                  h="auto"
                  objectFit="cover"
                />
              </Box>
            )
          )}

          {/* 하단 구분선 */}
          {/* <Separator borderColor="gray.200" /> */}
        </VStack>
      </Card.Body>
    </Card.Root>
  );
};

export default DetailCard;

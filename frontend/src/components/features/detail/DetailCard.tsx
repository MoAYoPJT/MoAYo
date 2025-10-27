import {
  Box,
  Button,
  Card,
  HStack,
  Heading,
  Icon,
  Image,
  Link,
  Separator,
  Tag,
  Text,
  VStack,
} from "@chakra-ui/react";
import { Calendar, Eye, ExternalLink } from "lucide-react";

export interface DetailCardProps {
  // 기본 정보
  title: string;
  content: string;
  date: string;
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

  // 분류 및 상태
  category?: string;
  status?: string;

  // 콜백 함수
  onViewAllPosts?: () => void;
}

const DetailCard = ({
  title,
  content,
  date,
  views,
  source,
  image,
  thumbnailUrl,
  category,
  status,
  onViewAllPosts,
}: DetailCardProps) => {
  return (
    <Card.Root>
      <Card.Body p={8}>
        <VStack gap={6} align="stretch">
          {/* 카테고리, 상태, 메타데이터 */}
          <HStack justify="space-between" align="center">
            <HStack gap={2}>
              {category && (
                <Tag.Root colorPalette="green" size="sm">
                  <Tag.Label>{category}</Tag.Label>
                </Tag.Root>
              )}
              {status && (
                <Tag.Root colorPalette="blue" size="sm">
                  <Tag.Label>{status}</Tag.Label>
                </Tag.Root>
              )}
            </HStack>

            <HStack gap={4} color="gray.600" fontSize="sm">
              {views && (
                <HStack gap={1}>
                  <Icon as={Eye} boxSize={4} />
                  <Text>{views.toLocaleString()}</Text>
                </HStack>
              )}
              <HStack gap={1}>
                <Icon as={Calendar} boxSize={4} />
                <Text>{date}</Text>
              </HStack>
            </HStack>
          </HStack>

          {/* 제목 */}
          <Heading as="h1" textStyle="heading-lg" color="gray.900">
            {title}
          </Heading>

          {/* 출처 */}
          {source && (
            <HStack gap={2} justify="flex-end">
              <Text fontSize="sm" color="gray.600">
                작성자:
              </Text>
              <Link
                href={source.url}
                target="_blank"
                rel="noopener noreferrer"
                color="blue.500"
                fontSize="sm"
                _hover={{ textDecoration: "underline" }}
              >
                <HStack gap={1}>
                  <Text>{source.name}</Text>
                  <Icon as={ExternalLink} boxSize={3} />
                </HStack>
              </Link>
            </HStack>
          )}

          <Separator />

          {/* 이미지 */}
          {(image || thumbnailUrl) && (
            <Box>
              <Image
                src={image?.src || thumbnailUrl}
                alt={image?.alt || title}
                borderRadius="lg"
                w="full"
                h="auto"
                objectFit="cover"
              />
            </Box>
          )}

          {/* 내용 */}
          <Box>
            <Text
              whiteSpace="pre-line"
              lineHeight="1.8"
              color="gray.700"
              fontSize="md"
            >
              {content}
            </Text>
          </Box>

          <Separator />

          {/* 액션 버튼들 */}
          <HStack gap={4} justify="center">
            {onViewAllPosts && (
              <Button
                variant="outline"
                colorPalette="blue"
                onClick={onViewAllPosts}
                flex={1}
                maxW="200px"
              >
                전체 게시글 보기
              </Button>
            )}
            {source && (
              <Button
                variant="outline"
                colorPalette="brand"
                onClick={() => window.open(source.url, "_blank")}
                flex={1}
                maxW="200px"
              >
                원본 공지글 보러가기
              </Button>
            )}
          </HStack>
        </VStack>
      </Card.Body>
    </Card.Root>
  );
};

export default DetailCard;

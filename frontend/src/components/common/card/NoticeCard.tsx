import { forwardRef } from "react";
import { Card, Text, Tag, HStack, VStack, Image, Box } from "@chakra-ui/react";

export interface NoticeCardProps {
  /** 제목 */
  title: string;
  /** 본문 내용 */
  content?: string;
  /** 작성일 */
  date: string;
  /** 출처 */
  source?: string;
  /** 썸네일 이미지 URL */
  thumbnailUrl?: string;
  /** 클릭 핸들러 */
  onClick?: () => void;
  /** Card 컴포넌트의 추가 props */
  className?: string;
  style?: React.CSSProperties;
}

const NoticeCard = forwardRef<HTMLDivElement, NoticeCardProps>(
  ({ title, content, date, source, thumbnailUrl, onClick, className, style }, ref) => {
    return (
      <Card.Root
        ref={ref}
        variant="subtle"
        size="md"
        bg="white"
        borderRadius="xl"
        width="100%"
        maxH="200px"
        overflow="hidden"
        cursor={onClick ? "pointer" : "default"}
        transition="all 0.2s ease"
        _hover={
          onClick
            ? {
                boxShadow: "lg",
                transform: "translateY(-2px)",
              }
            : {}
        }
        onClick={onClick}
        className={className}
        style={style}
      >
        <Card.Body gap={4} h="full">
          <HStack align="stretch" gap={4} w="full" h="full">
            {/* 텍스트 영역 */}
            <VStack align="stretch" gap={3} flex={1} minW={0} justify="space-between">
              {/* 제목과 출처 */}
              <HStack align="center" gap={5} wrap="wrap">
                <Card.Title
                  as="h2"
                  fontSize="lg"
                  fontWeight="bold"
                  color="black"
                  lineHeight="shorter"
                >
                  {title}
                </Card.Title>
                {source && (
                  <Tag.Root
                    size="sm"
                    bg="#FF6600"
                    color="white"
                    borderRadius="full"
                    border="none"
                    flexShrink={0}
                    px="20px"
                    h="30px"
                  >
                    {source}
                  </Tag.Root>
                )}
              </HStack>

              {/* 날짜 */}
              <Text fontSize="sm" color="gray.500" fontWeight="medium">
                {date}
              </Text>

              {/* 내용 */}
              {content && (
                <Card.Description
                  fontSize="md"
                  color="gray.600"
                  lineHeight="relaxed"
                  css={{
                    display: "-webkit-box",
                    WebkitLineClamp: 3,
                    WebkitBoxOrient: "vertical",
                    overflow: "hidden",
                    textOverflow: "ellipsis",
                    "@media (max-width: 768px)": {
                      WebkitLineClamp: 2,
                    },
                  }}
                >
                  {content}
                </Card.Description>
              )}
            </VStack>

            {/* 썸네일 이미지 */}
            {thumbnailUrl && (
              <Box
                flexShrink={0}
                w="120px"
                h="full"
                borderRadius="md"
                overflow="hidden"
                bg="gray.100"
              >
                <Image
                  src={thumbnailUrl}
                  alt={title}
                  w="full"
                  h="full"
                  objectFit="cover"
                />
              </Box>
            )}
          </HStack>
        </Card.Body>
      </Card.Root>
    );
  }
);

NoticeCard.displayName = "NoticeCard";

export default NoticeCard;

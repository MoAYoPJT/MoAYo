import { forwardRef } from 'react';
import {
  Card,
  Text,
  Tag,
  HStack,
  VStack,
  Image,
  Box,
  Separator,
} from '@chakra-ui/react';
import { formatRegionSource } from '@/utils/regionUtils';

export interface AnnouncementCardProps {
  title: string;
  content?: string;
  date: string;
  source?: string;
  thumbnailUrl?: string;
  onClick?: () => void;
  className?: string;
  style?: React.CSSProperties;
  showSeparator?: boolean;
}

const AnnouncementCard = forwardRef<HTMLDivElement, AnnouncementCardProps>(
  (
    {
      title,
      content,
      date,
      source,
      thumbnailUrl,
      onClick,
      className,
      style,
      showSeparator = true,
    },
    ref
  ) => {
    const displaySource = source ? formatRegionSource(source) : undefined;

    return (
      <>
        <Card.Root
          ref={ref}
          variant="subtle"
          size="md"
          bg="white"
          borderRadius="xl"
          width="100%"
          maxH="200px"
          overflow="hidden"
          transition="all 0.2s ease"
          onClick={onClick}
          className={className}
          style={style}
          padding="0"
          _hover={onClick ? { cursor: 'pointer' } : {}}
        >
          <Card.Body gap={4} h="full" px={0} py={4}>
            <HStack align="stretch" gap={4} w="full" h="full">
              <VStack align="stretch" gap={3} flex={1} minW={0}>
                <HStack align="center" gap={5} wrap="wrap">
                  <Card.Title
                    as="h2"
                    fontSize="lg"
                    fontWeight="bold"
                    color="black"
                    lineHeight="shorter"
                    css={{
                      display: '-webkit-box',
                      WebkitLineClamp: 1,
                      WebkitBoxOrient: 'vertical',
                      overflow: 'hidden',
                      textOverflow: 'ellipsis',
                    }}
                  >
                    {title}
                  </Card.Title>
                  {displaySource && (
                    <Tag.Root
                      size="sm"
                      bg="gray.100"
                      color="gray.700"
                      borderRadius="full"
                      border="none"
                      flexShrink={0}
                      px="20px"
                      h="30px"
                      boxShadow="none"
                    >
                      {displaySource}
                    </Tag.Root>
                  )}
                </HStack>

                <Text fontSize="sm" color="gray.500" fontWeight="medium">
                  {date}
                </Text>

                {content && (
                  <Card.Description
                    fontSize="md"
                    color="gray.600"
                    lineHeight="relaxed"
                    css={{
                      display: '-webkit-box',
                      WebkitLineClamp: 2,
                      WebkitBoxOrient: 'vertical',
                      overflow: 'hidden',
                      textOverflow: 'ellipsis',
                    }}
                  >
                    {content}
                  </Card.Description>
                )}
              </VStack>

              {thumbnailUrl && (
                <Box
                  flexShrink={0}
                  w="120px"
                  h="120px"
                  borderRadius="md"
                  overflow="hidden"
                  bg="gray.100"
                  display="flex"
                  alignItems="center"
                  justifyContent="center"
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
        {showSeparator && <Separator borderColor="gray.200" />}
      </>
    );
  }
);

AnnouncementCard.displayName = 'AnnouncementCard';

export default AnnouncementCard;

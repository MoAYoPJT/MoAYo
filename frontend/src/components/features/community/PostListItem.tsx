import {
  Avatar,
  Flex,
  HStack,
  Image,
  Text,
  VStack,
  chakra,
} from '@chakra-ui/react';
import { Link as RouterLink } from 'react-router-dom';
import { memo, forwardRef, type ComponentProps } from 'react';
import { formatRelativeTime } from '@/utils/dateUtils';
import {
  PostCommentStat,
  PostLikeStat,
} from '@/components/features/community/PostReactionStat';

export type PostListItemProps = {
  profileImageUrl?: string | null;
  nickname: string;
  title: string;
  body: string;
  createdAt: Date | string | number;
  likeCount: number;
  commentCount: number;
  thumbnailUrl?: string | null;
  topicName?: string;
  onClick?: () => void;
  onLikeClick?: () => void;
  onCommentClick?: () => void;
  isLiked?: boolean;
  isLikeDisabled?: boolean;
  isCommentDisabled?: boolean;
  className?: string;
  announcementId?: number | null;
  announcementTitle?: string | null;
  announcementContent?: string | null;
  onAnnouncementClick?: (announcementId: number) => void;
  paddingX?: string | number;
  paddingY?: string | number;
};

const THUMBNAIL_SIZE = 104;
const AnnouncementLink = chakra(RouterLink);
type CardButtonProps = ComponentProps<typeof chakra.button>;
const CardButton = forwardRef<HTMLButtonElement, CardButtonProps>(
  ({ children, ...rest }, ref) => (
    <chakra.button
      ref={ref}
      outline="none"
      boxShadow="none"
      _hover={{ outline: 'none', boxShadow: 'none' }}
      _active={{ outline: 'none', boxShadow: 'none' }}
      _focus={{ outline: 'none', boxShadow: 'none' }}
      _focusVisible={{ outline: 'none', boxShadow: 'none' }}
      _focusWithin={{ outline: 'none', boxShadow: 'none' }}
      {...rest}
    >
      {children}
    </chakra.button>
  )
);
CardButton.displayName = 'CardButton';

type CardArticleProps = ComponentProps<typeof chakra.article>;
const CardArticle = forwardRef<HTMLElement, CardArticleProps>(
  ({ children, ...rest }, ref) => (
    <chakra.article
      ref={ref}
      outline="none"
      boxShadow="none"
      _hover={{ outline: 'none', boxShadow: 'none' }}
      _focusWithin={{ outline: 'none', boxShadow: 'none' }}
      {...rest}
    >
      {children}
    </chakra.article>
  )
);
CardArticle.displayName = 'CardArticle';

const PostListItemComponent = ({
  profileImageUrl,
  nickname,
  title,
  body,
  createdAt,
  likeCount,
  commentCount,
  thumbnailUrl,
  onClick,
  onLikeClick,
  onCommentClick,
  isLiked = false,
  isLikeDisabled = false,
  isCommentDisabled = false,
  className,
  announcementId,
  announcementTitle,
  announcementContent,
  onAnnouncementClick,
  paddingX = '5',
  paddingY = '5',
  topicName,
}: PostListItemProps) => {
  const hasThumbnail = Boolean(thumbnailUrl);
  const hasAnnouncement =
    announcementId !== null &&
    announcementId !== undefined &&
    Boolean(announcementTitle);
  let relativeTime = '';

  try {
    relativeTime = formatRelativeTime(createdAt);
  } catch (error) {
    if (import.meta.env?.MODE !== 'production' && error instanceof Error) {
      console.warn('[PostListItem] Invalid createdAt value provided:', error);
    }
  }

  const sharedCardProps = {
    w: 'full',
    textAlign: 'left' as const,
    bg: 'white',
    rounded: 'lg',
    px: paddingX,
    py: paddingY,
    display: 'block',
    transitionProperty: 'box-shadow, transform',
    transitionDuration: '0.2s',
    className,
  };

  const cardContent = (
    <VStack align="stretch" gap="3" flex="1">
      <Flex gap="3" align="flex-start">
        <Avatar.Root size="md" bg="gray.100" flexShrink={0}>
          <Avatar.Image src={profileImageUrl ?? undefined} alt={nickname} />
          <Avatar.Fallback name={nickname} />
        </Avatar.Root>
        <VStack align="stretch" gap="3" flex="1">
          <Flex align="center" justify="space-between" w="full" mt={2}>
            <Text fontWeight="semibold" color="gray.800">
              {nickname}
            </Text>
            {relativeTime ? (
              <Text fontSize="sm" color="gray.500">
                {relativeTime}
              </Text>
            ) : null}
          </Flex>

          <Flex align="flex-start" gap="4">
            <VStack align="stretch" gap="2" flex="1">
              <HStack align="center" gap="2">
                <Text fontSize="lg" fontWeight="bold" color="gray.800">
                  {title}
                </Text>
                {topicName ? (
                  <Text
                    fontSize="xs"
                    fontWeight="bold"
                    color="brand.500"
                    bg="brand.50"
                    borderRadius="full"
                    px={3}
                    py={1}
                    flexShrink={0}
                  >
                    {topicName}
                  </Text>
                ) : null}
              </HStack>
              <Text fontSize="sm" color="gray.600" lineClamp={3}>
                {body}
              </Text>
            </VStack>
            {hasThumbnail ? (
              <Image
                src={thumbnailUrl ?? undefined}
                alt={title}
                w={`${THUMBNAIL_SIZE}px`}
                h={`${THUMBNAIL_SIZE}px`}
                objectFit="cover"
                rounded="md"
              />
            ) : null}
          </Flex>

          {hasAnnouncement ? (
            onAnnouncementClick ? (
              <chakra.button
                type="button"
                onClick={() => onAnnouncementClick(announcementId)}
                bg="white"
                borderRadius="lg"
                borderWidth="1px"
                borderColor="gray.200"
                textAlign="left"
                px="4"
                py="3"
                _hover={{ bg: 'gray.50' }}
                transition="background-color 0.2s ease"
              >
                <VStack align="stretch" gap="1">
                  <Text fontSize="sm" fontWeight="semibold" color="gray.800">
                    {announcementTitle}
                  </Text>
                  {announcementContent ? (
                    <Text fontSize="xs" color="gray.600" lineClamp={2}>
                      {announcementContent}
                    </Text>
                  ) : null}
                </VStack>
              </chakra.button>
            ) : (
              <AnnouncementLink
                to={`/notice/${announcementId}`}
                bg="white"
                borderRadius="lg"
                borderWidth="1px"
                borderColor="gray.200"
                textAlign="left"
                px="4"
                py="3"
                _hover={{ bg: 'gray.50' }}
                transition="background-color 0.2s ease"
                display="block"
              >
                <VStack align="stretch" gap="1">
                  <Text fontSize="sm" fontWeight="semibold" color="gray.800">
                    {announcementTitle}
                  </Text>
                  {announcementContent ? (
                    <Text fontSize="xs" color="gray.600" lineClamp={2}>
                      {announcementContent}
                    </Text>
                  ) : null}
                </VStack>
              </AnnouncementLink>
            )
          ) : null}

          <HStack gap="3" mt="1">
            <PostLikeStat
              count={likeCount}
              isActive={isLiked}
              onClick={onLikeClick}
              isDisabled={isLikeDisabled}
            />
            <PostCommentStat
              count={commentCount}
              onClick={onCommentClick}
              isDisabled={isCommentDisabled}
            />
          </HStack>
        </VStack>
      </Flex>
    </VStack>
  );

  if (onClick) {
    return (
      <CardButton
        {...sharedCardProps}
        type="button"
        onClick={onClick}
        cursor="pointer"
      >
        {cardContent}
      </CardButton>
    );
  }

  return (
    <CardArticle {...sharedCardProps} cursor="default">
      {cardContent}
    </CardArticle>
  );
};

const PostListItem = memo(PostListItemComponent);

PostListItem.displayName = 'PostListItem';

export default PostListItem;

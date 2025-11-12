import {
  Avatar,
  Flex,
  HStack,
  Image,
  Text,
  VStack,
  chakra,
} from '@chakra-ui/react';
import { memo } from 'react';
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
  onClick?: () => void;
  onLikeClick?: () => void;
  onCommentClick?: () => void;
  isLiked?: boolean;
  isLikeDisabled?: boolean;
  isCommentDisabled?: boolean;
  className?: string;
};

const THUMBNAIL_SIZE = 104;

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
}: PostListItemProps) => {
  const hasThumbnail = Boolean(thumbnailUrl);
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
    p: '5',
    display: 'block',
    transitionProperty: 'box-shadow, transform',
    transitionDuration: '0.2s',
    className,
  };

  const cardContent = (
    <VStack align="stretch" gap="3" flex="1">
      <HStack gap="3" align="center">
        <Avatar.Root size="md" bg="gray.100">
          <Avatar.Image src={profileImageUrl ?? undefined} alt={nickname} />
          <Avatar.Fallback name={nickname} />
        </Avatar.Root>
        <Flex direction="column" flex="1" gap="1">
          <Flex align="center" justify="space-between" w="full">
            <Text fontWeight="semibold" color="gray.800">
              {nickname}
            </Text>
            {relativeTime ? (
              <Text fontSize="sm" color="gray.500">
                {relativeTime}
              </Text>
            ) : null}
          </Flex>
        </Flex>
      </HStack>

      <Flex align="flex-start" gap="4">
        <VStack align="stretch" gap="2" flex="1">
          <Text fontSize="lg" fontWeight="bold" color="gray.800">
            {title}
          </Text>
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
  );

  if (onClick) {
    return (
      <chakra.button
        {...sharedCardProps}
        type="button"
        onClick={onClick}
        cursor="pointer"
      >
        {cardContent}
      </chakra.button>
    );
  }

  return (
    <chakra.article {...sharedCardProps} cursor="default">
      {cardContent}
    </chakra.article>
  );
};

const PostListItem = memo(PostListItemComponent);

PostListItem.displayName = 'PostListItem';

export default PostListItem;

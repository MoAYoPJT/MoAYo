import {
  Avatar,
  Flex,
  HStack,
  Image,
  Text,
  VStack,
  chakra,
} from '@chakra-ui/react';
import { memo, forwardRef, type ComponentProps } from 'react';
import { formatRelativeTime } from '@/utils/dateUtils';
import {
  PostCommentStat,
  PostLikeStat,
} from '@/components/features/community/PostReactionStat';
import AnnouncementEmbed from './AnnouncementEmbed';
import carrot1 from '@/assets/imgs/carrot/carrot1.webp';
import carrot2 from '@/assets/imgs/carrot/carrot2.webp';
import carrot3 from '@/assets/imgs/carrot/carrot3.webp';
import carrot4 from '@/assets/imgs/carrot/carrot4.webp';
import carrot5 from '@/assets/imgs/carrot/carrot5.webp';
import carrot6 from '@/assets/imgs/carrot/carrot6.webp';

export type PostListItemProps = {
  profileImageUrl?: string | null;
  nickname: string;
  reliabilityScore?: number;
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
  announcementSummary?: string | null;
  onAnnouncementClick?: (announcementId: number) => void;
  paddingX?: string | number;
  paddingY?: string | number;
};

const THUMBNAIL_SIZE = 104;
type CardDivProps = ComponentProps<typeof chakra.div>;
const CardDiv = forwardRef<HTMLDivElement, CardDivProps>(
  ({ children, ...rest }, ref) => (
    <chakra.div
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
    </chakra.div>
  )
);
CardDiv.displayName = 'CardDiv';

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
  reliabilityScore,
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
  announcementSummary,
  onAnnouncementClick,
  paddingX = '5',
  paddingY = '5',
  topicName,
}: PostListItemProps) => {
  const carrotImageSrc =
    typeof reliabilityScore === 'number'
      ? reliabilityScore >= 96
        ? carrot6
        : reliabilityScore >= 81
        ? carrot5
        : reliabilityScore >= 61
        ? carrot4
        : reliabilityScore >= 41
        ? carrot3
        : reliabilityScore >= 21
        ? carrot2
        : carrot1
      : undefined;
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
            <HStack align="top" gap="0">
              <Text fontWeight="semibold" color="gray.800">
                {nickname}
              </Text>
              {carrotImageSrc ? (
                <Image
                  src={carrotImageSrc}
                  alt="신선도 뱃지"
                  boxSize="24px"
                  objectFit="contain"
                />
              ) : null}
            </HStack>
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

          {hasAnnouncement && (
            <AnnouncementEmbed
              announcementId={announcementId}
              announcementTitle={announcementTitle || ''}
              announcementSummary={announcementSummary ?? undefined}
              onClick={onAnnouncementClick}
              disableLink={true}
            />
          )}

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
      <CardDiv
        {...sharedCardProps}
        onClick={onClick}
        cursor="pointer"
        role="button"
        tabIndex={0}
        onKeyDown={(e) => {
          if (e.key === 'Enter' || e.key === ' ') {
            e.preventDefault();
            onClick();
          }
        }}
      >
        {cardContent}
      </CardDiv>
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

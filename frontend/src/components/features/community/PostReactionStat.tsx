import { Icon, Text, chakra } from '@chakra-ui/react';
import { memo } from 'react';
import type { IconType } from 'react-icons';
import { FaHeart } from 'react-icons/fa';
import { FaCommentDots } from 'react-icons/fa';

export type PostReactionStatProps = {
  icon: IconType;
  count: number;
  label: string;
  isActive?: boolean;
  onClick?: () => void;
  isDisabled?: boolean;
  className?: string;
  activeIconColor?: string;
  inactiveIconColor?: string;
};

const PostReactionStatComponent = ({
  icon,
  count,
  label,
  isActive = false,
  onClick,
  isDisabled = false,
  className,
  activeIconColor = 'brand.solid',
  inactiveIconColor = 'gray.300',
}: PostReactionStatProps) => {
  const isInteractive = Boolean(onClick) && !isDisabled;
  const iconColor = isActive ? activeIconColor : inactiveIconColor;

  const Wrapper = isInteractive ? chakra.button : chakra.div;

  return (
    <Wrapper
      type={isInteractive ? 'button' : undefined}
      onClick={
        isInteractive
          ? (e: React.MouseEvent) => {
              e.stopPropagation();
              onClick?.();
            }
          : undefined
      }
      display="inline-flex"
      alignItems="center"
      columnGap="1.5"
      border="none"
      background="transparent"
      color="gray.600"
      cursor={isInteractive ? 'pointer' : 'default'}
      aria-label={label}
      aria-pressed={isInteractive ? isActive : undefined}
      aria-disabled={isDisabled}
      opacity={isDisabled ? 0.6 : 1}
      className={className}
      padding={0}
      margin={0}
      minW="auto"
    >
      <Icon as={icon} boxSize="4" color={iconColor} aria-hidden />
      <Text fontSize="sm" fontWeight="medium" lineHeight="1">
        {count.toLocaleString()}
      </Text>
    </Wrapper>
  );
};

const PostReactionStat = memo(PostReactionStatComponent);

PostReactionStat.displayName = 'PostReactionStat';

export default PostReactionStat;

type SpecializedReactionProps = Omit<
  PostReactionStatProps,
  'icon' | 'label'
> & {
  label?: string;
};

export const PostLikeStat = ({
  label = '좋아요',
  isActive,
  ...rest
}: SpecializedReactionProps) => (
  <PostReactionStat
    icon={FaHeart}
    label={label}
    isActive={isActive}
    activeIconColor="brand.solid"
    inactiveIconColor="gray.300"
    {...rest}
  />
);

export const PostCommentStat = ({
  label = '댓글',
  ...rest
}: SpecializedReactionProps) => (
  <PostReactionStat
    icon={FaCommentDots}
    label={label}
    activeIconColor="gray.300"
    inactiveIconColor="gray.300"
    {...rest}
  />
);

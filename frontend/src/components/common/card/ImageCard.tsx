import { forwardRef } from 'react';
import { Card, Text, Image, Skeleton } from '@chakra-ui/react';
import type { ImageProps } from '@chakra-ui/react';
import defaultFestivalImage from '@/assets/imgs/default-festival.webp';

export interface ImageCardProps {
  /** 상단 라벨 (예: 날짜, 카테고리 등) */
  label?: string | React.ReactNode;
  /** 메인 제목 */
  title: string | React.ReactNode;
  /** 본문 내용 */
  content?: string | React.ReactNode;
  /** 이미지 URL */
  imageUrl?: string;
  /** 이미지 alt 텍스트 */
  imageAlt?: string;
  /** 이미지 관련 추가 props */
  imageProps?: Omit<ImageProps, 'src' | 'alt'>;
  /** 클릭 핸들러 */
  onClick?: () => void;
  /** Card 컴포넌트의 추가 props */
  className?: string;
  style?: React.CSSProperties;
}

const ImageCard = forwardRef<HTMLDivElement, ImageCardProps>(
  (
    {
      label,
      title,
      content,
      imageUrl,
      imageAlt = '',
      imageProps,
      onClick,
      className,
      style,
    },
    ref
  ) => {
    const resolvedImageUrl = imageUrl?.trim() ? imageUrl : defaultFestivalImage;
    const isSkeleton = !imageUrl || imageUrl === '';

    return (
      <Card.Root
        ref={ref}
        variant="subtle"
        size="md"
        bg="gray.100"
        borderRadius="xl"
        overflow="hidden"
        cursor={onClick ? 'pointer' : 'default'}
        transition="all 0.2s ease"
        _hover={
          onClick
            ? {
                boxShadow: 'lg',
                transform: 'translateY(-2px)',
              }
            : {}
        }
        onClick={onClick}
        className={className}
        style={style}
      >
        {/* 텍스트 섹션 */}
        <Card.Body gap={3}>
          {label && (
            <Text fontSize="sm" color="gray.500" fontWeight="medium" mb={3}>
              {label}
            </Text>
          )}

          <Card.Title
            as="h2"
            fontSize="lg"
            fontWeight="bold"
            color="black"
            lineHeight="shorter"
            css={{
              whiteSpace: typeof title === 'string' ? 'nowrap' : 'normal',
              overflow: typeof title === 'string' ? 'hidden' : 'visible',
              textOverflow: typeof title === 'string' ? 'ellipsis' : 'clip',
            }}
          >
            {title}
          </Card.Title>

          {content && (
            <Card.Description
              fontSize="md"
              color="gray.600"
              lineHeight="relaxed"
              css={{
                display: typeof content === 'string' ? '-webkit-box' : 'block',
                WebkitLineClamp: typeof content === 'string' ? 2 : 'none',
                WebkitBoxOrient: typeof content === 'string' ? 'vertical' : 'initial',
                overflow: typeof content === 'string' ? 'hidden' : 'visible',
                textOverflow: typeof content === 'string' ? 'ellipsis' : 'clip',
                minHeight: typeof content === 'string' ? '3.25rem' : 'auto',
              }}
            >
              {content}
            </Card.Description>
          )}
        </Card.Body>

        {/* 이미지 섹션 */}
        {isSkeleton ? (
          <Skeleton
            height={{ base: '260px', md: '300px' }}
            width="100%"
            flexShrink={0}
          />
        ) : (
          <Image
            src={resolvedImageUrl}
            alt={imageAlt}
            width="100%"
            height={{ base: '260px', md: '300px' }}
            objectFit="cover"
            onError={(event) => {
              event.currentTarget.src = defaultFestivalImage;
            }}
            {...imageProps}
          />
        )}
      </Card.Root>
    );
  }
);

ImageCard.displayName = 'ImageCard';

export default ImageCard;

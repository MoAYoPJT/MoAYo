import { forwardRef } from 'react';
import { Card, Text, Link, Skeleton } from '@chakra-ui/react';

export interface ListCardProps {
  /** 상단 라벨 (예: 날짜, 카테고리 등) */
  label?: string | React.ReactNode;
  /** 메인 제목 */
  title: string | React.ReactNode;
  /** 본문 내용 */
  content?: string | React.ReactNode;
  /** 클릭 핸들러 */
  onClick?: () => void;
  /** Card 컴포넌트의 추가 props */
  className?: string;
  style?: React.CSSProperties;
}

const ListCard = forwardRef<HTMLDivElement, ListCardProps>(
  ({ label, title, content, onClick, className, style }, ref) => {
    return (
      <Card.Root
        ref={ref}
        variant="subtle"
        size="md"
        bg="white"
        borderRadius="xl"
        width="100%"
        overflow="hidden"
        transition="all 0.2s ease"
        _hover={{
          ...(onClick && {
            boxShadow: 'lg',
            transform: 'translateY(-2px)',
          }),
        }}
        onClick={onClick}
        className={className}
        style={{ cursor: 'pointer', ...style }} // style에 병합
      >
        <Card.Body gap={4}>
          {/* 라벨 */}
          {label && (
            <Text fontSize="sm" color="gray.500" fontWeight="medium" mb={3}>
              {label}
            </Text>
          )}

          {/* 제목 */}
          <Card.Title
            as="h2"
            fontSize="lg"
            fontWeight="bold"
            color="black"
            lineHeight="shorter"
            mb={3}
          >
            {title}
          </Card.Title>

          {/* 내용 */}
          {content && (
            <Card.Description
              fontSize="md"
              color="gray.600"
              lineHeight="relaxed"
              css={{
                display: typeof content === 'string' ? '-webkit-box' : 'block',
                WebkitLineClamp: typeof content === 'string' ? 3 : 'none',
                WebkitBoxOrient:
                  typeof content === 'string' ? 'vertical' : 'initial',
                overflow: typeof content === 'string' ? 'hidden' : 'visible',
                textOverflow: typeof content === 'string' ? 'ellipsis' : 'clip',
              }}
            >
              {content}
            </Card.Description>
          )}
        </Card.Body>

        {/* 더보기 */}
        <Card.Footer justifyContent="flex-start" pt={0}>
          {typeof title === 'string' && typeof content === 'string' ? (
            <Link
              fontSize="sm"
              color="gray.500"
              fontWeight="medium"
              textDecoration="none"
              _hover={{ color: 'gray.700', textDecoration: 'none' }}
            >
              더보기
            </Link>
          ) : (
            <Skeleton height="14px" width="25%" />
          )}
        </Card.Footer>
      </Card.Root>
    );
  }
);

ListCard.displayName = 'ListCard';

export default ListCard;

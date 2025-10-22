import { Container, VStack } from "@chakra-ui/react";
import BackButton from "@/components/common/backbutton/BackButton";
import DetailCard from "@/components/features/detail/DetailCard";

export interface DetailPageProps {
  // 기본 정보
  id: number;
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
  onBack?: () => void;
  onViewAllPosts?: () => void;
}

const DetailPage = ({
  title,
  content,
  date,
  views,
  source,
  image,
  thumbnailUrl,
  category,
  status,
  onBack,
  onViewAllPosts,
}: DetailPageProps) => {
  return (
    <Container maxW="4xl" py={8}>
      <VStack gap={6} align="stretch">
        <BackButton onBack={onBack} />
        <DetailCard
          title={title}
          content={content}
          date={date}
          views={views}
          source={source}
          image={image}
          thumbnailUrl={thumbnailUrl}
          category={category}
          status={status}
          onViewAllPosts={onViewAllPosts}
        />
      </VStack>
    </Container>
  );
};

export default DetailPage;

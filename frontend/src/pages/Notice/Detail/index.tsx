import { useParams, useNavigate } from "react-router-dom";
import { Button, Container, HStack, VStack } from "@chakra-ui/react";
import BackButton from "@/components/common/backbutton/BackButton";
import DetailCard from "@/components/features/detail/DetailCard";
import mockData from "@/mocks/main.json";
import { getSourceNameFromUrl } from "@/utils/sourceUtils";

export interface NoticeDetailPageProps {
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

const NoticeDetailPage = () => {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();

  // Mock 데이터에서 해당 ID의 공지사항 찾기
  const notice = mockData.notices.find((item) => item.id === Number(id));

  // ID가 없거나 데이터를 찾지 못한 경우 첫 번째 공지사항을 기본값으로 사용
  const displayNotice = notice || mockData.notices[0];

  const handleBack = () => {
    navigate(-1);
  };

  const handleViewAllPosts = () => {
    navigate("/notice");
  };

  // DetailPageProps 형식에 맞게 데이터 구성
  const detailProps: NoticeDetailPageProps = {
    id: displayNotice.id,
    title: displayNotice.title,
    content: displayNotice.content_text,
    date: new Date(displayNotice.posted_at).toLocaleDateString("ko-KR"),
    views: displayNotice.view_count,
    source: {
      name: getSourceNameFromUrl(displayNotice.origin_url),
      url: displayNotice.origin_url,
    },
    thumbnailUrl: displayNotice.thumbnail_url,
    category: displayNotice.announcement_type,
    onBack: handleBack,
    onViewAllPosts: handleViewAllPosts,
  };

  return (
    <Container maxW="4xl" py={8}>
      <VStack gap={6} align="stretch">
        <BackButton onBack={detailProps.onBack} />
        <DetailCard
          title={detailProps.title}
          content={detailProps.content}
          date={detailProps.date}
          views={detailProps.views}
          source={detailProps.source}
          image={detailProps.image}
          thumbnailUrl={detailProps.thumbnailUrl}
          category={detailProps.category}
          status={detailProps.status}
        />
        {(detailProps.onViewAllPosts || detailProps.source) && (
          <HStack gap={3} justify="center">
            {detailProps.onViewAllPosts && (
              <Button
                variant="outline"
                size="sm"
                onClick={detailProps.onViewAllPosts}
              >
                전체 게시글 보기
              </Button>
            )}
            {detailProps.source && (
              <Button
                variant="outline"
                size="sm"
                onClick={() =>
                  window.open(detailProps.source?.url ?? "", "_blank")
                }
              >
                원본 공지글 보러가기
              </Button>
            )}
          </HStack>
        )}
      </VStack>
    </Container>
  );
};

export default NoticeDetailPage;

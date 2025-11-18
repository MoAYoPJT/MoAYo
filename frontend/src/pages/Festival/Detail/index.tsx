import { useParams, useNavigate } from 'react-router-dom';
import { useState, useEffect } from 'react';
import {
  Container,
  HStack,
  VStack,
  Heading,
  Text,
  Box,
  Breadcrumb,
  Separator,
} from '@chakra-ui/react';
import DetailCard from '@/components/features/detail/DetailCard';
import ImageCarousel from '@/components/features/detail/ImageCarousel';
import BaseButton from '@/components/common/basebutton/BaseButton';
import { getAnnouncementDetailMock, type MainItem } from '@/mocks/api';
import { getAnnouncementDetail } from '@/api/announcements';
import { getSourceNameFromUrl } from '@/utils/sourceUtils';
import { isCancelledFestival } from '@/utils/dateUtils';

export interface FestivalDetailPageProps {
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
  images?: string[];

  // 분류 상태
  category?: string;
  status?: string;

  // 콜백 함수
  onBack?: () => void;
  onViewAllPosts?: () => void;
}

const FestivalDetailPage = () => {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();
  const [festivalData, setFestivalData] = useState<MainItem | null>(null);
  const [isLoading, setIsLoading] = useState(true);

  const useMockAPI = import.meta.env.VITE_USE_MOCK_API === 'true';

  useEffect(() => {
    const fetchFestivalDetail = async () => {
      if (!id) return;

      try {
        setIsLoading(true);

        if (useMockAPI) {
          const data = await getAnnouncementDetailMock(Number(id));
          setFestivalData(data);
        } else {
          const data = await getAnnouncementDetail(Number(id));
          // 백엔드 API 응답을 MainItem 형태로 변환
          if (data) {
            setFestivalData({
              id: Number(id),
              title: data.title || '',
              content_text: data.content_text || '',
              location: data.location || '',
              origin_url: data.origin_url,
              posted_at: data.posted_at || '',
              announcement_type: data.announcement_type as
                | 'NOTICE'
                | 'FESTIVAL',
              view_count: data.view_count || 0,
              start_at: data.start_at,
              end_at: data.end_at,
              thumbnail_url: data.thumbnail_url || '',
              images: data.images,
              is_bookmarked: data.is_bookmarked,
            });
          }
        }
      } catch (error) {
        console.error('축제 상세 로드 실패:', error);
        setFestivalData(null);
      } finally {
        setIsLoading(false);
      }
    };

    fetchFestivalDetail();
  }, [id, useMockAPI]);

  if (!festivalData && !isLoading) {
    return (
      <Container maxW="4xl" py={8}>
        <Box textAlign="center" py={12}>
          <Heading textStyle="heading-xl" mb={3}>
            축제를 찾을 수 없습니다
          </Heading>
          <Text textStyle="body-md" color="gray.600" mb={4}>
            요청하신 축제가 존재하지 않습니다.
          </Text>
          <BaseButton w="auto" onClick={() => navigate('/festival')}>
            목록으로 돌아가기
          </BaseButton>
        </Box>
      </Container>
    );
  }

  const handleBack = () => {
    navigate(-1);
  };

  const handleViewAllPosts = () => {
    navigate('/festival');
  };

  if (!festivalData) {
    return null;
  }

  // 축제 기간 포맷팅 함수
  const formatDate = (isoDate: string | null): string => {
    if (!isoDate) return '';
    const date = new Date(isoDate);
    const y = date.getFullYear();
    const m = String(date.getMonth() + 1).padStart(2, '0');
    const d = String(date.getDate()).padStart(2, '0');
    return `${y}.${m}.${d}`;
  };

  const formatFestivalPeriod = (
    startAt: string | null | undefined,
    endAt: string | null | undefined
  ): string => {
    if (!startAt || !endAt) {
      return '-';
    }
    
    // 취소된 축제 확인
    if (isCancelledFestival(startAt)) {
      return '-';
    }
    
    const startDate = formatDate(startAt);
    const endDate = formatDate(endAt);
    return `${startDate} ~ ${endDate}`;
  };

  // 축제 기간 표시 (null이면 "-" 표시)
  const displayDate = formatFestivalPeriod(
    festivalData.start_at,
    festivalData.end_at
  );

  const detailProps: FestivalDetailPageProps = {
    id: festivalData.id,
    title: festivalData.title,
    content: festivalData.content_text,
    date: displayDate,
    views: festivalData.view_count,
    source: {
      name: getSourceNameFromUrl(festivalData.origin_url),
      url: festivalData.origin_url,
    },
    thumbnailUrl: festivalData.thumbnail_url,
    category: festivalData.announcement_type,
    onBack: handleBack,
    onViewAllPosts: handleViewAllPosts,
    images: festivalData.images,
  };

  const sourceUrl = detailProps.source?.url;

  return (
    <Container maxW="4xl" pt={10} pb={28}>
      <VStack gap={0} align="stretch">
        {/* Breadcrumb */}
        <Box px={{ base: 4, md: 8 }}>
          <Breadcrumb.Root>
            <Breadcrumb.List>
              <Breadcrumb.Item>
                <Breadcrumb.Link
                  href="/"
                  color="gray.500"
                  _hover={{ color: 'brand.500' }}
                  onClick={(e) => {
                    e.preventDefault();
                    navigate('/');
                  }}
                >
                  홈
                </Breadcrumb.Link>
              </Breadcrumb.Item>
              <Breadcrumb.Separator color="gray.700">
                {'>'}
              </Breadcrumb.Separator>
              <Breadcrumb.Item>
                <Breadcrumb.Link
                  href="/festival"
                  color="gray.500"
                  _hover={{ color: 'brand.500' }}
                  onClick={(e) => {
                    e.preventDefault();
                    navigate('/festival');
                  }}
                >
                  행사 및 축제
                </Breadcrumb.Link>
              </Breadcrumb.Item>
            </Breadcrumb.List>
          </Breadcrumb.Root>
        </Box>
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
          announcementId={festivalData.id}
          isBookmarked={festivalData.is_bookmarked}
        >
          {detailProps.images && detailProps.images.length > 0 && (
            <ImageCarousel
              images={detailProps.images}
              alt={detailProps.title}
            />
          )}
        </DetailCard>

        {/* 하단 구분선 - 첨부파일이 없을 때만 표시 */}
        {(!festivalData.attachments ||
          festivalData.attachments.length === 0) && (
          <Separator borderColor="gray.300" />
        )}

        {(detailProps.onViewAllPosts || sourceUrl) && (
          <HStack gap={10} justify="center" mt={6}>
            {sourceUrl && (
              <BaseButton
                variant="outline"
                colorPalette="gray"
                size="md"
                w="auto"
                px="44px"
                color="gray.600"
                _hover={{
                  color: 'brand.500',
                  borderColor: 'brand.500',
                  bg: 'transparent',
                }}
                onClick={() => window.open(sourceUrl, '_blank')}
              >
                원본 보러가기
              </BaseButton>
            )}
            {detailProps.onViewAllPosts && (
              <BaseButton
                variant="outline"
                colorPalette="gray"
                size="md"
                w="auto"
                px="44px"
                color="gray.600"
                _hover={{
                  color: 'brand.500',
                  borderColor: 'brand.500',
                  bg: 'transparent',
                }}
                onClick={detailProps.onViewAllPosts}
              >
                전체 행사 보기
              </BaseButton>
            )}
          </HStack>
        )}
      </VStack>
    </Container>
  );
};

export default FestivalDetailPage;

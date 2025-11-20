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
import AttachmentList from '@/components/features/detail/AttachmentList';
import BaseButton from '@/components/common/basebutton/BaseButton';
import { getAnnouncementDetailMock, type MainItem } from '@/mocks/api';
import { getAnnouncementDetail } from '@/api/announcements';
import { getSourceNameFromUrl } from '@/utils/sourceUtils';
import { formatFestivalPeriod, formatDate } from '@/utils/dateUtils';

export interface NoticeDetailPageProps {
  // 기본 정보
  id: number;
  title: string;
  content: string;
  date: string;
  dateLabel?: string;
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

const NoticeDetailPage = () => {
  const { id } = useParams<{ id: string }>();
  const navigate = useNavigate();
  const [noticeData, setNoticeData] = useState<MainItem | null>(null);
  const [isLoading, setIsLoading] = useState(true);

  const useMockAPI = import.meta.env.VITE_USE_MOCK_API === 'true';

  useEffect(() => {
    const fetchNoticeDetail = async () => {
      if (!id) return;

      try {
        setIsLoading(true);

        if (useMockAPI) {
          const data = await getAnnouncementDetailMock(Number(id));
          setNoticeData(data);
        } else {
          const data = await getAnnouncementDetail(Number(id));
          // 백엔드 API 응답을 MainItem 형태로 변환
          if (data) {
            setNoticeData({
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
              attachments: data.attachments,
              is_bookmarked: data.is_bookmarked,
            });
          }
        }
      } catch (error) {
        console.error('공지사항 상세 로드 실패:', error);
        setNoticeData(null);
      } finally {
        setIsLoading(false);
      }
    };

    fetchNoticeDetail();
  }, [id, useMockAPI]);

  if (!noticeData && !isLoading) {
    return (
      <Container maxW="4xl" py={8}>
        <Box textAlign="center" py={12}>
          <Heading textStyle="heading-xl" mb={3}>
            공지사항을 찾을 수 없습니다
          </Heading>
          <Text textStyle="body-md" color="gray.600" mb={4}>
            요청하신 공지사항이 존재하지 않습니다.
          </Text>
          <BaseButton w="auto" onClick={() => navigate('/notice')}>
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
    navigate('/notice');
  };

  if (!noticeData) {
    return null;
  }

  // 축제 공지사항이면 기간으로, 일반 공지사항이면 작성일로 표시
  const isFestival = noticeData.announcement_type === 'FESTIVAL';
  const dateLabel = isFestival ? '기간' : '작성일';
  const dateValue = isFestival
    ? formatFestivalPeriod(
        noticeData.start_at || null,
        noticeData.end_at || null,
        noticeData.posted_at
      )
    : formatDate(noticeData.posted_at);

  const detailProps: NoticeDetailPageProps = {
    id: noticeData.id,
    title: noticeData.title,
    content: noticeData.content_text,
    date: dateValue,
    dateLabel: dateLabel,
    views: noticeData.view_count,
    source: {
      name: getSourceNameFromUrl(noticeData.origin_url),
      url: noticeData.origin_url,
    },
    thumbnailUrl: noticeData.thumbnail_url,
    category: noticeData.announcement_type,
    onBack: handleBack,
    onViewAllPosts: handleViewAllPosts,
    images: noticeData.images,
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
                  href="/notice"
                  color="gray.500"
                  _hover={{ color: 'brand.500' }}
                  onClick={(e) => {
                    e.preventDefault();
                    navigate('/notice');
                  }}
                >
                  공지사항
                </Breadcrumb.Link>
              </Breadcrumb.Item>
            </Breadcrumb.List>
          </Breadcrumb.Root>
        </Box>

        <DetailCard
          title={detailProps.title}
          content={detailProps.content}
          date={detailProps.date}
          dateLabel={detailProps.dateLabel}
          views={detailProps.views}
          source={detailProps.source}
          image={detailProps.image}
          thumbnailUrl={detailProps.thumbnailUrl}
          category={detailProps.category}
          status={detailProps.status}
          announcementId={noticeData.id}
          isBookmarked={noticeData.is_bookmarked}
        >
          {detailProps.images && detailProps.images.length > 0 && (
            <ImageCarousel
              images={detailProps.images}
              alt={detailProps.title}
            />
          )}
          {noticeData.attachments && noticeData.attachments.length > 0 && (
            <AttachmentList attachments={noticeData.attachments} />
          )}
        </DetailCard>

        {/* 하단 구분선 - 첨부파일이 없을 때만 표시 */}
        {(!noticeData.attachments || noticeData.attachments.length === 0) && (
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
                전체 공지 보기
              </BaseButton>
            )}
          </HStack>
        )}
      </VStack>
    </Container>
  );
};

export default NoticeDetailPage;

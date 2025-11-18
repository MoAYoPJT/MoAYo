/* eslint-disable @typescript-eslint/no-unused-vars */
// 주석 처리된 원래 배너 코드에서 Tag, Image, Autoplay를 사용 (되돌릴 때 필요)

import {
  Box,
  Text,
  IconButton,
  Flex,
  Stack,
  Container,
} from '@chakra-ui/react';
import { FiChevronLeft, FiChevronRight } from 'react-icons/fi';
import { Swiper, SwiperSlide } from 'swiper/react';
import { Navigation, Pagination, Autoplay } from 'swiper/modules';
import 'swiper/css';
import 'swiper/css/pagination';
import type { Swiper as SwiperType } from 'swiper';
import SectionHeader from '@/components/common/section/SectionHeader';
import ListCard from '@/components/common/card/ListCard';
import ImageCard from '@/components/common/card/ImageCard';
import MoreButton from '@/components/common/button/morebutton/MoreButton';
import BannerFullBackground from '@/components/common/section/BannerFullBackground';
import { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import {
  getMainAnnouncements,
  type AnnouncementItem,
} from '@/api/announcements';
import { getMainData, type MainItem } from '@/mocks/api';
import { useRegionStore } from '@/stores/regionStore';

const heroSlides = [
  {
    id: 'festival-now',
    label: '지역 행사',
    title:
      '지금 열리는 축제?\n우리 지역에서 지금 열리고 있는 축제를 찾아보세요.',
    description:
      '다가오는 축제 소식을 한눈에 확인하고, 관심 있는 행사에는 바로 참가해 보세요.',
    imageUrl:
      'https://images.unsplash.com/photo-1516450360452-9312f5e86fc7?w=1200&h=600&fit=crop',
    imageAlt: '불꽃놀이',
  },
  {
    id: 'local-news',
    label: '지역 소식',
    title: '지역의 최신 소식을\n가장 빠르게 받아보세요.',
    description:
      '공공 공지부터 생활 정보까지 우리 동네에 필요한 소식을 지금 확인할 수 있어요.',
    imageUrl:
      'https://images.unsplash.com/photo-1486406146926-c627a92ad1ab?w=1200&h=600&fit=crop',
    imageAlt: '도시 전경',
  },
  {
    id: 'community',
    label: '우리 동네',
    title: '동네 주민과 함께 만드는\n따뜻한 지역 커뮤니티',
    description:
      '자주 찾는 서비스와 맞춤 소식을 모아 지역 생활에 필요한 정보를 한 번에 받아보세요.',
    imageUrl:
      'https://images.unsplash.com/photo-1521737711867-e3b97375f902?w=1200&h=600&fit=crop',
    imageAlt: '이웃과 함께하는 커뮤니티',
  },
];

const MainPage = () => {
  const navigate = useNavigate();
  const [swiper, setSwiper] = useState<SwiperType | null>(null);
  const [isBeginning, setIsBeginning] = useState(true);
  const [isEnd, setIsEnd] = useState<boolean>(false);

  const [festivalSwiper, setFestivalSwiper] = useState<SwiperType | null>(null);
  const [isFestivalBeginning, setIsFestivalBeginning] = useState<boolean>(true);
  const [isFestivalEnd, setIsFestivalEnd] = useState<boolean>(false);

  const [noticeData, setNoticeData] = useState<(MainItem | AnnouncementItem)[]>(
    []
  );
  const [festivalData, setFestivalData] = useState<
    (MainItem | AnnouncementItem)[]
  >([]);

  const useMockAPI = import.meta.env.VITE_USE_MOCK_API === 'true';

  // 지역 전역 상태 구독
  const region = useRegionStore((s) => s.region);

  const hasContentText = (
    item: MainItem | AnnouncementItem
  ): item is MainItem => {
    return (item as MainItem).content_text !== undefined;
  };

  useEffect(() => {
    const fetchData = async () => {
      try {
        if (useMockAPI) {
          const data = await getMainData();
          setNoticeData(data.notices);
          setFestivalData(data.festivals);
        } else {
          // region 파라미터 전달
          const data = await getMainAnnouncements(region);
          setNoticeData(data.notices);
          setFestivalData(data.festivals);
        }
      } catch (error) {
        console.error('메인 데이터 로드 실패:', error);
        setNoticeData([]);
        setFestivalData([]);
      }
    };

    fetchData();
  }, [useMockAPI, region]);

  const formatDate = (isoDate: string): string => {
    const date = new Date(isoDate);
    const year = date.getFullYear();
    const month = String(date.getMonth() + 1).padStart(2, '0');
    const day = String(date.getDate()).padStart(2, '0');
    return `${year}.${month}.${day}`;
  };

  // 축제 기간 포맷팅 함수
  const formatFestivalPeriod = (item: MainItem | AnnouncementItem): string => {
    // start_at과 end_at이 있는지 확인
    const announcementItem = item as AnnouncementItem;
    if (announcementItem.start_at && announcementItem.end_at) {
      const startDate = formatDate(announcementItem.start_at);
      const endDate = formatDate(announcementItem.end_at);
      return `${startDate} ~ ${endDate}`;
    }
    // 기간 정보가 없으면 posted_at 사용
    return formatDate(item.posted_at);
  };

  const handleSwiperInit = (swiperInstance: SwiperType) => {
    setSwiper(swiperInstance);
    setIsBeginning(swiperInstance.isBeginning);
    setIsEnd(swiperInstance.isEnd);
  };

  const handleSlideChange = (swiperInstance: SwiperType) => {
    setIsBeginning(swiperInstance.isBeginning);
    setIsEnd(swiperInstance.isEnd);
  };

  const handlePrev = () => {
    if (swiper && !isBeginning) {
      swiper.slidePrev();
    }
  };

  const handleNext = () => {
    if (swiper && !isEnd) {
      swiper.slideNext();
    }
  };

  const handleFestivalSwiperInit = (swiperInstance: SwiperType) => {
    setFestivalSwiper(swiperInstance);
    setIsFestivalBeginning(swiperInstance.isBeginning);
    setIsFestivalEnd(swiperInstance.isEnd);
  };

  const handleFestivalSlideChange = (swiperInstance: SwiperType) => {
    setIsFestivalBeginning(swiperInstance.isBeginning);
    setIsFestivalEnd(swiperInstance.isEnd);
  };

  const handleFestivalPrev = () => {
    if (festivalSwiper && !isFestivalBeginning) {
      festivalSwiper.slidePrev();
    }
  };

  const handleFestivalNext = () => {
    if (festivalSwiper && !isFestivalEnd) {
      festivalSwiper.slideNext();
    }
  };

  return (
    <Box pt={0} pb={{ base: 10, md: 12 }}>
      {/* 배너 영역 - BannerFullBackground 컴포넌트를 Swiper로 감싼 캐러셀 */}
      <Box mb={{ base: 12, md: 16 }} mx="-pageX" overflowX="hidden">
        <Box position="relative">
          <Swiper
            modules={[Pagination, Autoplay]}
            slidesPerView={1}
            pagination={{ clickable: true }}
            autoplay={{ delay: 8000, disableOnInteraction: false }}
            spaceBetween={0}
            className="main-banner-swiper"
          >
            {heroSlides.map((slide) => (
              <SwiperSlide key={slide.id}>
                <BannerFullBackground
                  title={slide.label}
                  highlight={<Text whiteSpace="pre-line">{slide.title}</Text>}
                  description={slide.description}
                  videoSrc={
                    slide.id === 'festival-now'
                      ? '/festival2.mp4'
                      : slide.id === 'local-news'
                      ? '/city.mp4'
                      : slide.id === 'community'
                      ? '/community2.mp4'
                      : undefined
                  }
                  imageSrc={
                    slide.id !== 'festival-now' &&
                    slide.id !== 'local-news' &&
                    slide.id !== 'community'
                      ? slide.imageUrl
                      : undefined
                  }
                  overlayOpacity={0.5}
                  minHeight={{ base: '340px', md: '400px' }}
                  contentPx={{ base: 6, md: 16 }}
                />
              </SwiperSlide>
            ))}
          </Swiper>
        </Box>
      </Box>

      {/* ========== 원래 히어로 캐러셀 코드 (주석 처리) ========== */}
      {/* 
        원래 코드: Swiper를 사용한 자동 슬라이드 배너
        - 3개의 슬라이드가 자동으로 순환하며 표시됨
        - 각 슬라이드는 지역 행사, 지역 소식, 우리 동네 주제로 구성
        - 회색 배경(#E9ECF2)에 텍스트와 이미지를 나란히 배치
        - 모바일에서는 세로 배치, 데스크톱에서는 가로 배치
        
        사용 방법:
        1. 아래 주석을 해제
        2. 위의 BannerFullBackground 컴포넌트를 주석 처리
      */}
      {/* 
      <Box mb={{ base: 12, md: 16 }} mx="-pageX">
        <Swiper
          modules={[Pagination, Autoplay]}
          slidesPerView={1}
          pagination={{ clickable: true }}
          autoplay={{ delay: 5000, disableOnInteraction: false }}
          spaceBetween={24}
          style={{ paddingBottom: '32px' }}
        >
          {heroSlides.map((slide) => (
            <SwiperSlide key={slide.id}>
              <Flex
                direction={{ base: 'column', md: 'row' }}
                align="center"
                justify="space-between"
                bg="#E9ECF2"
                borderRadius="24px"
                px={{ base: 6, md: 16 }}
                py={{ base: 10, md: 14 }}
                gap={{ base: 10, md: 12 }}
                minHeight={{ base: '340px', md: '380px' }}
              >
                <Stack
                  gap={{ base: 4, md: 6 }}
                  maxW={{ base: 'full', md: '420px' }}
                >
                  <Tag.Root
                    size="lg"
                    colorPalette="gray"
                    variant="solid"
                    bg="whiteAlpha.900"
                    color="gray.700"
                    borderRadius="full"
                    w="fit-content"
                    fontWeight="semibold"
                  >
                    {slide.label}
                  </Tag.Root>
                  <Heading
                    textStyle="heading-xl"
                    fontSize={{ base: '2xl', md: '3xl' }}
                    whiteSpace="pre-line"
                    color="gray.800"
                  >
                    {slide.title}
                  </Heading>
                  <Text color="gray.600" fontSize={{ base: 'md', md: 'lg' }}>
                    {slide.description}
                  </Text>
                </Stack>
                <Box
                  flex="1"
                  display="flex"
                  justifyContent="center"
                  alignItems="center"
                  maxW={{ base: 'full', md: '420px' }}
                  w="full"
                  h={{ base: '220px', md: '260px' }}
                  overflow="hidden"
                >
                  <Image
                    src={slide.imageUrl}
                    alt={slide.imageAlt}
                    objectFit="cover"
                    width="100%"
                    height="100%"
                    borderRadius="xl"
                  />
                </Box>
              </Flex>
            </SwiperSlide>
          ))}
        </Swiper>
      </Box>
      */}

      {/* 나머지 콘텐츠 - 최대 너비 적용 */}
      <Box maxW="8xl" mx="auto" px={{ base: 4, md: 6 }}>
        <Stack gap={{ base: 12, md: 16 }}>
          <Box>
            <Flex
              justify="space-between"
              align="flex-start"
              pt={2}
              pb={4}
              minHeight="124px"
            >
              <Box>
                <SectionHeader
                  title="주요 공지사항"
                  sub="지역 최신 공지사항을 한눈에 확인해 보세요."
                />
              </Box>
              <MoreButton mt={1} onClick={() => navigate('/notice')} />
            </Flex>
            <Box width="100%" position="relative">
              <Swiper
                modules={[Navigation, Pagination]}
                spaceBetween={16}
                slidesPerView={3.2}
                slidesPerGroup={1}
                pagination={{ clickable: true }}
                onSwiper={handleSwiperInit}
                onSlideChange={handleSlideChange}
                breakpoints={{
                  0: { slidesPerView: 1, slidesPerGroup: 1, spaceBetween: 10 },
                  768: {
                    slidesPerView: 2,
                    slidesPerGroup: 1,
                    spaceBetween: 12,
                  },
                  1024: {
                    slidesPerView: 3,
                    slidesPerGroup: 1,
                    spaceBetween: 16,
                  },
                }}
                style={{
                  padding: '16px',
                  backgroundColor: '#f7fafc',
                  borderRadius: '12px',
                }}
              >
                {noticeData.map((notice) => (
                  <SwiperSlide key={notice.id}>
                    <ListCard
                      title={notice.title}
                      content={
                        hasContentText(notice)
                          ? notice.content_text
                          : notice.summary
                      }
                      label={formatDate(notice.posted_at)}
                      onClick={() => navigate(`/notice/${notice.id}`)}
                    />
                  </SwiperSlide>
                ))}
              </Swiper>

              {!isBeginning && (
                <IconButton
                  className="swiper-button-prev-custom"
                  aria-label="이전"
                  position="absolute"
                  left="-12px"
                  top="50%"
                  transform="translateY(-50%)"
                  bg="white"
                  boxShadow="md"
                  borderRadius="full"
                  size="sm"
                  color="brand.500"
                  _hover={{ bg: 'gray.50' }}
                  zIndex={10}
                  onClick={handlePrev}
                  cursor="pointer"
                >
                  <FiChevronLeft />
                </IconButton>
              )}
              {!isEnd && (
                <IconButton
                  className="swiper-button-next-custom"
                  aria-label="다음"
                  position="absolute"
                  right="-12px"
                  top="50%"
                  transform="translateY(-50%)"
                  bg="white"
                  boxShadow="md"
                  borderRadius="full"
                  size="sm"
                  color="brand.500"
                  _hover={{ bg: 'gray.50' }}
                  zIndex={10}
                  onClick={handleNext}
                  cursor="pointer"
                >
                  <FiChevronRight />
                </IconButton>
              )}
            </Box>
          </Box>

          <Box>
            <Flex
              justify="space-between"
              align="flex-start"
              pt={2}
              pb={4}
              minHeight="124px"
            >
              <Box>
                <SectionHeader
                  title="축제 소식"
                  sub="다양한 축제 정보를 사진과 함께 만나보세요."
                />
              </Box>
              <MoreButton mt={1} onClick={() => navigate('/festival')} />
            </Flex>

            <Box width="100%" position="relative">
              <Swiper
                modules={[Navigation, Pagination]}
                spaceBetween={16}
                slidesPerView={3.2}
                slidesPerGroup={1}
                pagination={{ clickable: true }}
                onSwiper={handleFestivalSwiperInit}
                onSlideChange={handleFestivalSlideChange}
                breakpoints={{
                  0: { slidesPerView: 1, slidesPerGroup: 1, spaceBetween: 10 },
                  768: {
                    slidesPerView: 3,
                    slidesPerGroup: 1,
                    spaceBetween: 12,
                  },
                  1024: {
                    slidesPerView: 3,
                    slidesPerGroup: 1,
                    spaceBetween: 16,
                  },
                }}
                style={{
                  padding: '16px',
                  backgroundColor: '#f7fafc',
                  borderRadius: '12px',
                }}
              >
                {festivalData.map((festival) => (
                  <SwiperSlide key={festival.id}>
                    <ImageCard
                      title={festival.title}
                      content={
                        hasContentText(festival)
                          ? festival.content_text
                          : festival.summary
                      }
                      label={formatFestivalPeriod(festival)}
                      imageUrl={festival.thumbnail_url || ''}
                      imageAlt={festival.title}
                      onClick={() => navigate(`/festival/${festival.id}`)}
                    />
                  </SwiperSlide>
                ))}
              </Swiper>

              {!isFestivalBeginning && (
                <IconButton
                  className="swiper-button-prev-custom"
                  aria-label="이전"
                  position="absolute"
                  left="-12px"
                  top="50%"
                  transform="translateY(-50%)"
                  bg="white"
                  boxShadow="md"
                  borderRadius="full"
                  size="sm"
                  color="brand.500"
                  _hover={{ bg: 'gray.50' }}
                  zIndex={10}
                  onClick={handleFestivalPrev}
                  cursor="pointer"
                >
                  <FiChevronLeft />
                </IconButton>
              )}
              {!isFestivalEnd && (
                <IconButton
                  className="swiper-button-next-custom"
                  aria-label="다음"
                  position="absolute"
                  right="-12px"
                  top="50%"
                  transform="translateY(-50%)"
                  bg="white"
                  boxShadow="md"
                  borderRadius="full"
                  size="sm"
                  color="brand.500"
                  _hover={{ bg: 'gray.50' }}
                  zIndex={10}
                  onClick={handleFestivalNext}
                  cursor="pointer"
                >
                  <FiChevronRight />
                </IconButton>
              )}
            </Box>
          </Box>
        </Stack>
      </Box>
    </Box>
  );
};

export default MainPage;

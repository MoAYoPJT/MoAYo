/* eslint-disable @typescript-eslint/no-unused-vars */
// 주석 처리된 원래 배너 코드에서 Tag, Image, Autoplay를 사용 (되돌릴 때 필요)


import { Box, Text, IconButton, Flex, Stack, Skeleton, Image } from '@chakra-ui/react';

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
import mainBanner04 from '@/assets/imgs/banner/main-banner-04.png';
import mainBanner05 from '@/assets/imgs/banner/main-banner-05.png';
import mainBanner06 from '@/assets/imgs/banner/main-banner-06.png';
import festivalSectionBg from '@/assets/imgs/festival-section.png';
import {
  getMainAnnouncements,
  type AnnouncementItem,
} from '@/api/announcements';
import { getMainData, type MainItem } from '@/mocks/api';
import { useRegionStore } from '@/stores/regionStore';
import { formatDate, formatFestivalPeriod } from '@/utils/dateUtils';
import CommunitySection from '@/components/features/main/CommunitySection';
import KeywordSection from '@/components/features/main/KeywordSection';

const heroSlides = [
  {
    id: 'local-news',
    label: '지역 소식',
    title: '지역의 최신 소식을\n빠르게 받아보세요.',
    description:
      '공공 공지부터 생활 정보까지 우리 동네에 필요한 소식을 지금 확인할 수 있어요.',
    imageUrl:
      'https://images.unsplash.com/photo-1486406146926-c627a92ad1ab?w=1200&h=600&fit=crop',
    imageAlt: '도시 전경',
  },
  {
    id: 'festival-now',
    label: '지역 행사',
    title: '지금 열리는 축제를\n여기서 확인해보세요.',
    description:
      '다가오는 축제 소식을 한눈에 확인하고, 관심 있는 행사에는 바로 참가해 보세요.',
    imageUrl:
      'https://images.unsplash.com/photo-1516450360452-9312f5e86fc7?w=1200&h=600&fit=crop',
    imageAlt: '불꽃놀이',
  },
  {
    id: 'community',
    label: '커뮤니티',
    title: '동네 이웃과 함께\n정보를 공유하세요',
    description:
      '관심 있는 주제별 게시글을 확인하고 이웃들과 자유롭게 의견을 공유해보세요',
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
  const [festivalActiveIndex, setFestivalActiveIndex] = useState<number>(0);

  const [noticeData, setNoticeData] = useState<(MainItem | AnnouncementItem)[]>(
    []
  );
  const [festivalData, setFestivalData] = useState<
    (MainItem | AnnouncementItem)[]
  >([]);
  const [isLoading, setIsLoading] = useState(true);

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
      setIsLoading(true);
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
      } finally {
        setIsLoading(false);
      }
    };

    fetchData();
  }, [useMockAPI, region]);

  // 공지사항 데이터가 로드된 후 Swiper 상태 업데이트
  useEffect(() => {
    if (swiper && noticeData.length > 0) {
      setIsBeginning(swiper.isBeginning);
      setIsEnd(swiper.isEnd);
    }
  }, [noticeData, swiper]);

  // 축제 데이터가 로드된 후 Swiper 상태 업데이트
  useEffect(() => {
    if (festivalSwiper && festivalData.length > 0) {
      setIsFestivalBeginning(festivalSwiper.isBeginning);
      setIsFestivalEnd(festivalSwiper.isEnd);
    }
  }, [festivalData, festivalSwiper]);

  const handleSwiperInit = (swiperInstance: SwiperType) => {
    setSwiper(swiperInstance);
    setIsBeginning(swiperInstance.isBeginning);
    setIsEnd(swiperInstance.isEnd);
  };

  const handleSlideChange = (swiperInstance: SwiperType) => {
    setIsBeginning(swiperInstance.isBeginning);
    setIsEnd(swiperInstance.isEnd);
  };

  const handleReachEnd = (swiperInstance: SwiperType) => {
    setIsEnd(true);
  };

  const handleReachBeginning = (swiperInstance: SwiperType) => {
    setIsBeginning(true);
    setIsEnd(false);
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
    setFestivalActiveIndex(swiperInstance.activeIndex);
  };

  const handleFestivalSlideChange = (swiperInstance: SwiperType) => {
    setIsFestivalBeginning(swiperInstance.isBeginning);
    setIsFestivalEnd(swiperInstance.isEnd);
    setFestivalActiveIndex(swiperInstance.activeIndex);
  };

  const handleFestivalReachEnd = (swiperInstance: SwiperType) => {
    setIsFestivalEnd(true);
  };

  const handleFestivalReachBeginning = (swiperInstance: SwiperType) => {
    setIsFestivalBeginning(true);
    setIsFestivalEnd(false);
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
    <Box pt={0} pb={0}>
      {/* 배너 영역 - BannerFullBackground 컴포넌트를 Swiper로 감싼 캐러셀 */}
      <Box mb={{ base: 12, md: 16 }} mx="-pageX" overflowX="hidden">
        <Box position="relative">
          <Swiper
            modules={[Pagination, Autoplay]}
            slidesPerView={1}
            pagination={{ clickable: true }}
            autoplay={{ delay: 4000, disableOnInteraction: false }}
            spaceBetween={0}
            className="main-banner-swiper"
          >
            {heroSlides.map((slide) => (
              <SwiperSlide key={slide.id}>
                <BannerFullBackground
                  title={slide.label}
                  highlight={<Text whiteSpace="pre-line">{slide.title}</Text>}
                  description={slide.description}
                  imageSrc={
                    slide.id === 'festival-now'
                      ? mainBanner05
                      : slide.id === 'local-news'
                      ? mainBanner04
                      : slide.id === 'community'
                      ? mainBanner06
                      : slide.imageUrl
                  }
                  overlayOpacity={0}
                  minHeight={{ base: '420px', md: '500px' }}
                  contentPx={{ base: 20, md: 32 }}
                  textColor={
                    slide.id === 'local-news' || slide.id === 'community'
                      ? 'black'
                      : 'white'
                  }
                  labelColor={slide.id === 'festival-now' ? 'white' : 'black'}
                  onLinkClick={() => {
                    if (slide.id === 'local-news') {
                      navigate('/notice');
                    } else if (slide.id === 'festival-now') {
                      navigate('/festival');
                    } else if (slide.id === 'community') {
                      navigate('/community');
                    }
                  }}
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
              <Box
                style={{
                  padding: '16px',
                  backgroundColor: '#f7fafc',
                  borderRadius: '12px',
                }}
              >
              <Swiper
                modules={[Navigation, Pagination]}
                spaceBetween={16}
                slidesPerView={3.2}
                slidesPerGroup={1}
                pagination={{ clickable: true }}
                onSwiper={handleSwiperInit}
                onSlideChange={handleSlideChange}
                onReachEnd={handleReachEnd}
                onReachBeginning={handleReachBeginning}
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
                <Swiper
                  modules={[Navigation, Pagination]}
                  spaceBetween={16}
                  slidesPerView={3.2}
                  slidesPerGroup={1}
                  pagination={isLoading ? false : { clickable: true }}
                  onSwiper={handleSwiperInit}
                  onSlideChange={handleSlideChange}
                  breakpoints={{
                    0: {
                      slidesPerView: 1,
                      slidesPerGroup: 1,
                      spaceBetween: 10,
                    },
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
                    padding: 0,
                  }}
                >
                  {isLoading
                    ? [1, 2, 3].map((i) => (
                        <SwiperSlide key={i}>
                          <ListCard
                            title={
                              <>
                                <Skeleton height="24px" width="95%" mb={1} />
                                <Skeleton height="24px" width="85%" />
                              </>
                            }
                            content={
                              <>
                                <Skeleton height="20px" width="100%" mb={1} />
                                <Skeleton height="20px" width="100%" mb={1} />
                                <Skeleton height="20px" width="90%" />
                              </>
                            }
                            label={<Skeleton height="14px" width="30%" />}
                          />
                        </SwiperSlide>
                      ))
                    : noticeData.map((notice) => (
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
                {isLoading && (
                  <Box
                    display="flex"
                    justifyContent="center"
                    alignItems="center"
                    gap="8px"
                    mt="16px"
                  >
                    {[1, 2, 3, 4, 5, 6, 7, 8].map((i) => (
                      <Box
                        key={i}
                        width="8px"
                        height="8px"
                        borderRadius="full"
                        bg={i === 1 ? 'brand.500' : '#d3dce7'}
                      />
                    ))}
                  </Box>
                )}
              </Box>

              {!isLoading && !isBeginning && (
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
              {noticeData.length > 1 &&!isLoading && !isEnd && (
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
              <Box
                style={{
                  padding: '16px',
                  backgroundColor: '#f7fafc',
                  borderRadius: '12px',
                }}
              >
                <Swiper
                  modules={[Navigation, Pagination]}
                  spaceBetween={16}
                  slidesPerView={3.2}
                  slidesPerGroup={1}
                  pagination={isLoading ? false : { clickable: true }}
                  onSwiper={handleFestivalSwiperInit}
                  onSlideChange={handleFestivalSlideChange}
                  breakpoints={{
                    0: {
                      slidesPerView: 1,
                      slidesPerGroup: 1,
                      spaceBetween: 10,
                    },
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
                    padding: 0,
                  }}
                >
                  {isLoading
                    ? [1, 2, 3].map((i) => (
                        <SwiperSlide key={i}>
                          <ImageCard
                            title={<Skeleton height="24px" width="90%" />}
                            content={
                              <>
                                <Skeleton height="16px" width="100%" mb={1} />
                                <Skeleton height="16px" width="85%" />
                              </>
                            }
                            label={<Skeleton height="14px" width="30%" />}
                            imageUrl=""
                          />
                        </SwiperSlide>
                      ))
                    : festivalData.map((festival) => {
                        const announcementItem = festival as AnnouncementItem;
                        return (
                          <SwiperSlide key={festival.id}>
                            <ImageCard
                              title={festival.title}
                              content={
                                hasContentText(festival)
                                  ? festival.content_text
                                  : festival.summary
                              }
                              label={formatFestivalPeriod(
                                announcementItem.start_at,
                                announcementItem.end_at,
                                festival.posted_at
                              )}
                              imageUrl={festival.thumbnail_url || ''}
                              imageAlt={festival.title}
                              onClick={() =>
                                navigate(`/festival/${festival.id}`)
                              }
                            />
                          </SwiperSlide>
                        );
                      })}
                </Swiper>
                {isLoading && (
                  <Box
                    display="flex"
                    justifyContent="center"
                    alignItems="center"
                    gap="8px"
                    mt="16px"
                  >
                    {[1, 2, 3, 4, 5, 6, 7, 8].map((i) => (
                      <Box
                        key={i}
                        width="8px"
                        height="8px"
                        borderRadius="full"
                        bg={i === 1 ? 'brand.500' : '#d3dce7'}
                      />
                    ))}
                  </Box>
                )}
              </Box>

              {!isLoading && !isFestivalBeginning && (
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
              {!isLoading && !isFestivalEnd && (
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

      {/* 축제 소식 섹션 - 배경 이미지 전체 너비 */}
      <Box
        mx="-pageX"
        overflowX="hidden"
        overflowY="visible"
        mt={{ base: 12, md: 16 }}
        position="relative"
        minHeight={{ base: '850px', md: '950px' }}
      >
        {/* 배경 이미지 */}
        <Image
          src={festivalSectionBg}
          alt="festival section background"
          objectFit="cover"
          objectPosition="center"
          position="absolute"
          top={0}
          left={0}
          width="100%"
          height="100%"
          zIndex={0}
        />
        <Box
          maxW="8xl"
          mx="auto"
          px={{ base: 4, md: 6 }}
          py={4}
          position="relative"
          zIndex={1}
          overflow="visible"
        >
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
                color="white"
                subColor="gray.300"
              />
            </Box>
            <MoreButton
              mt={1}
              onClick={() => navigate('/festival')}
              color="white"
              iconBg="white"
              iconColor="black"
            />
          </Flex>

          <Box width="100%" position="relative" overflow="visible" py={4}>
            <Swiper
              modules={[Navigation, Pagination]}
              spaceBetween={16}
              slidesPerView={3.2}
              slidesPerGroup={1}
              pagination={{ clickable: true }}
              onSwiper={handleFestivalSwiperInit}
              onSlideChange={handleFestivalSlideChange}
              onReachEnd={handleFestivalReachEnd}
              onReachBeginning={handleFestivalReachBeginning}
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
                overflow: 'visible',
                paddingTop: '16px',
                paddingBottom: '16px',
              }}
            >
              {festivalData.map((festival) => {
                const announcementItem = festival as AnnouncementItem;
                return (
                  <SwiperSlide key={festival.id}>
                    <ImageCard
                      title={festival.title}
                      content={
                        hasContentText(festival)
                          ? festival.content_text
                          : festival.summary
                      }
                      label={formatFestivalPeriod(
                        announcementItem.start_at,
                        announcementItem.end_at,
                        festival.posted_at
                      )}
                      imageUrl={festival.thumbnail_url || ''}
                      imageAlt={festival.title}
                      onClick={() => navigate(`/festival/${festival.id}`)}
                    />
                  </SwiperSlide>
                );
              })}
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
            {festivalData.length > 1 && !isFestivalEnd && (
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
      </Box>

      {/* 커뮤니티 섹션 */}
      <CommunitySection />

      {/* 키워드 섹션 */}
      <KeywordSection />
    </Box>
  );
};

export default MainPage;

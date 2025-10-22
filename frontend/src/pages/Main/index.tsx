import { Box, Text, Heading, IconButton, Flex } from "@chakra-ui/react";
import { FiChevronLeft, FiChevronRight } from "react-icons/fi";
import { Swiper, SwiperSlide } from "swiper/react";
import { Navigation, Pagination } from "swiper/modules";
import "swiper/css";
// import "swiper/css/navigation";
import "swiper/css/pagination";
import type { Swiper as SwiperType } from "swiper";
import SectionHeader from "@/components/common/section/SectionHeader";
import ListCard from "@/components/common/card/ListCard";
import ImageCard from "@/components/common/card/ImageCard";
import MoreButton from "@/components/common/button/morebutton/MoreButton";
import { useState } from "react";
import { useNavigate } from "react-router-dom";

const MainPage = () => {
  const navigate = useNavigate();
  const [swiper, setSwiper] = useState<SwiperType | null>(null);
  const [isBeginning, setIsBeginning] = useState(true);
  const [isEnd, setIsEnd] = useState<boolean>(false);

  const [festivalSwiper, setFestivalSwiper] = useState<SwiperType | null>(null);
  const [isFestivalBeginning, setIsFestivalBeginning] = useState<boolean>(true);
  const [isFestivalEnd, setIsFestivalEnd] = useState<boolean>(false);

  // 샘플 데이터 (최대 6개)
  const noticeData = [
    {
      id: 1,
      title: "관심 지역 공지사항 1",
      content: "관심 지역의 중요한 공지사항입니다. 자세한 내용을 확인해보세요.",
      label: "2025.10.15",
    },
    {
      id: 2,
      title: "관심 지역 공지사항 2",
      content:
        "새로운 정책에 대한 안내입니다. 시민 여러분의 많은 관심 부탁드립니다.",
      label: "2025.10.14",
    },
    {
      id: 3,
      title: "관심 지역 공지사항 3",
      content: "행사 및 이벤트 관련 공지사항입니다. 참여해주시기 바랍니다.",
      label: "2025.10.13",
    },
    {
      id: 4,
      title: "관심 지역 공지사항 4",
      content: "시설 이용 관련 안내사항입니다. 이용 시 참고해주세요.",
      label: "2025.10.12",
    },
    {
      id: 5,
      title: "관심 지역 공지사항 5",
      content: "교통 관련 공지사항입니다. 교통편 이용 시 참고하시기 바랍니다.",
      label: "2025.10.11",
    },
    {
      id: 6,
      title: "관심 지역 공지사항 6",
      content: "환경 보호 관련 공지사항입니다. 함께 지구를 지켜주세요.",
      label: "2025.10.10",
    },
  ];

  // 축제 데이터
  const festivalData = [
    {
      id: 1,
      title: "봄꽃 축제",
      content: "아름다운 봄꽃과 함께하는 특별한 축제입니다.",
      label: "2025.04.15",
      imageUrl:
        "https://images.unsplash.com/photo-1490750967868-88aa4486c946?w=400&h=200&fit=crop",
      imageAlt: "봄꽃 축제 이미지",
    },
    {
      id: 2,
      title: "여름 음악 축제",
      content: "시원한 여름밤, 감동적인 음악과 함께하세요.",
      label: "2025.07.20",
      imageUrl:
        "https://images.unsplash.com/photo-1493225457124-a3eb161ffa5f?w=400&h=200&fit=crop",
      imageAlt: "여름 음악 축제 이미지",
    },
    {
      id: 3,
      title: "가을 단풍 축제",
      content: "아름다운 단풍과 함께하는 가을 축제입니다.",
      label: "2025.10.25",
      imageUrl:
        "https://images.unsplash.com/photo-1506905925346-21bda4d32df4?w=400&h=200&fit=crop",
      imageAlt: "가을 단풍 축제 이미지",
    },
    {
      id: 4,
      title: "겨울 빛 축제",
      content: "따뜻한 빛으로 가득한 겨울 축제입니다.",
      label: "2025.12.15",
      imageUrl:
        "https://images.unsplash.com/photo-1512389142860-9c449e58a543?w=400&h=200&fit=crop",
      imageAlt: "겨울 빛 축제 이미지",
    },
    {
      id: 5,
      title: "전통 문화 축제",
      content: "우리나라 전통 문화를 체험할 수 있는 축제입니다.",
      label: "2025.09.10",
      imageUrl:
        "https://images.unsplash.com/photo-1578662996442-48f60103fc96?w=400&h=200&fit=crop",
      imageAlt: "전통 문화 축제 이미지",
    },
    {
      id: 6,
      title: "음식 축제",
      content: "다양한 맛과 향이 가득한 음식 축제입니다.",
      label: "2025.08.05",
      imageUrl:
        "https://images.unsplash.com/photo-1555939594-58d7cb561ad1?w=400&h=200&fit=crop",
      imageAlt: "음식 축제 이미지",
    },
  ];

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

  // 축제 Swiper 핸들러들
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
    <Box px="pageX" py={8}>
      <Heading textStyle="heading-xl" mb={4}>
        메인 페이지 - 캐러셀 영역
      </Heading>
      <Text textStyle="body-md" mb={8}>
        메인 페이지입니다.
      </Text>
      <Box>
        <Flex
          justify="space-between"
          align="flex-start"
          pt={4}
          pb={4}
          minHeight="124px"
        >
          <Box>
            <SectionHeader
              title="관심 지역 공지사항"
              sub="관심 지역의 공지사항을 확인해보세요!"
            />
          </Box>
          <MoreButton mt={1} onClick={() => navigate("/notice")} />
        </Flex>
        <Box width="100%" position="relative">
          <Swiper
            modules={[Navigation, Pagination]}
            spaceBetween={16}
            slidesPerView={3.2}
            slidesPerGroup={1}
            pagination={{
              clickable: true,
            }}
            onSwiper={handleSwiperInit}
            onSlideChange={handleSlideChange}
            breakpoints={{
              0: {
                slidesPerView: 1,
                slidesPerGroup: 1,
                spaceBetween: 8,
              },
              640: {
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
              padding: "16px",
              backgroundColor: "#f7fafc",
              borderRadius: "8px",
            }}
          >
            {noticeData.map((notice) => (
              <SwiperSlide key={notice.id}>
                <ListCard
                  title={notice.title}
                  content={notice.content}
                  label={notice.label}
                />
              </SwiperSlide>
            ))}
          </Swiper>

          {/* 커스텀 네비게이션 버튼 */}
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
              _hover={{ bg: "gray.50" }}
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
              _hover={{ bg: "gray.50" }}
              zIndex={10}
              onClick={handleNext}
              cursor="pointer"
            >
              <FiChevronRight />
            </IconButton>
          )}
        </Box>
      </Box>

      {/* 축제소식 섹션 */}
      <Box mt={12}>
        <Flex
          justify="space-between"
          align="flex-start"
          pt={4}
          pb={4}
          minHeight="124px"
        >
          <Box>
            <SectionHeader
              title="축제소식"
              sub="다양한 축제 정보를 확인해보세요!"
            />
          </Box>
          <MoreButton mt={1} onClick={() => navigate("/festival")} />
        </Flex>

        <Box width="100%" position="relative">
          <Swiper
            modules={[Navigation, Pagination]}
            spaceBetween={16}
            slidesPerView={3.2}
            slidesPerGroup={1}
            pagination={{
              clickable: true,
            }}
            onSwiper={handleFestivalSwiperInit}
            onSlideChange={handleFestivalSlideChange}
            breakpoints={{
              0: {
                slidesPerView: 1,
                slidesPerGroup: 1,
                spaceBetween: 8,
              },
              640: {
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
              padding: "16px",
              backgroundColor: "#f7fafc",
              borderRadius: "8px",
            }}
          >
            {festivalData.map((festival) => (
              <SwiperSlide key={festival.id}>
                <ImageCard
                  title={festival.title}
                  content={festival.content}
                  label={festival.label}
                  imageUrl={festival.imageUrl}
                  imageAlt={festival.imageAlt}
                />
              </SwiperSlide>
            ))}
          </Swiper>

          {/* 축제 커스텀 네비게이션 버튼 */}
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
              _hover={{ bg: "gray.50" }}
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
              _hover={{ bg: "gray.50" }}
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
  );
};

export default MainPage;

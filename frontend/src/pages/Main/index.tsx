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
import { useState, useEffect } from "react";
import { useNavigate } from "react-router-dom";
import {
  getMainAnnouncements,
  type AnnouncementItem,
} from "@/api/announcements";
import { getMainData, type MainItem } from "@/mocks/api";

const MainPage = () => {
  const navigate = useNavigate();
  const [swiper, setSwiper] = useState<SwiperType | null>(null);
  const [isBeginning, setIsBeginning] = useState(true);
  const [isEnd, setIsEnd] = useState<boolean>(false);

  const [festivalSwiper, setFestivalSwiper] = useState<SwiperType | null>(null);
  const [isFestivalBeginning, setIsFestivalBeginning] = useState<boolean>(true);
  const [isFestivalEnd, setIsFestivalEnd] = useState<boolean>(false);

  // API로부터 가져온 데이터
  const [noticeData, setNoticeData] = useState<(MainItem | AnnouncementItem)[]>(
    []
  );
  const [festivalData, setFestivalData] = useState<
    (MainItem | AnnouncementItem)[]
  >([]);
  const [isLoading, setIsLoading] = useState(true);

  // Mock API 사용 여부 확인 (환경 변수)
  // VITE_USE_MOCK_API=false 이면 실제 API 사용
  const useMockAPI = import.meta.env.VITE_USE_MOCK_API === "true";

  // 데이터 로드
  useEffect(() => {
    const fetchData = async () => {
      try {
        setIsLoading(true);

        // 환경 변수에 따라 실제 API 또는 Mock API 사용
        if (useMockAPI) {
          console.log("Mock API 사용");
          const data = await getMainData();
          setNoticeData(data.notices);
          setFestivalData(data.festivals);
        } else {
          console.log("실제 API 호출: /api/announcements/main");
          const data = await getMainAnnouncements();
          setNoticeData(data.notices);
          setFestivalData(data.festivals);
          console.log("API 데이터 로드 성공:", {
            notices: data.notices.length,
            festivals: data.festivals.length,
          });
        }
      } catch (error) {
        console.error("메인 데이터 로드 실패:", error);
        // 에러 발생 시 빈 배열로 설정
        setNoticeData([]);
        setFestivalData([]);
      } finally {
        setIsLoading(false);
      }
    };

    fetchData();
  }, [useMockAPI]);

  // 날짜 포맷 변환 함수 (ISO 8601 -> YYYY.MM.DD)
  const formatDate = (isoDate: string): string => {
    const date = new Date(isoDate);
    const year = date.getFullYear();
    const month = String(date.getMonth() + 1).padStart(2, "0");
    const day = String(date.getDate()).padStart(2, "0");
    return `${year}.${month}.${day}`;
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

  // 로딩 중일 때 표시
  if (isLoading) {
    return (
      <Box px="pageX" py={8}>
        <Heading textStyle="heading-xl" mb={4}>
          메인 페이지 - 캐러셀 영역
        </Heading>
        <Text textStyle="body-md" mb={8}>
          데이터를 불러오는 중...
        </Text>
      </Box>
    );
  }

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
                  content={notice.content_text}
                  label={formatDate(notice.posted_at)}
                  onClick={() => navigate(`/notice/${notice.id}`)}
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
                  content={festival.content_text}
                  label={formatDate(festival.posted_at)}
                  imageUrl={festival.thumbnail_url || ""}
                  imageAlt={festival.title}
                  onClick={() => navigate(`/festival/${festival.id}`)}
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

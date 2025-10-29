import { Box, Image, IconButton } from "@chakra-ui/react";
import { FiChevronLeft, FiChevronRight } from "react-icons/fi";
import { Swiper, SwiperSlide } from "swiper/react";
import { Navigation, Thumbs } from "swiper/modules";
import type { Swiper as SwiperType } from "swiper";
import "swiper/css";
import "swiper/css/navigation";
import "swiper/css/thumbs";
import { useState } from "react";

export interface ImageCarouselProps {
  images: string[];
  alt?: string;
}

const ImageCarousel = ({ images, alt = "축제 이미지" }: ImageCarouselProps) => {
  const [mainSwiper, setMainSwiper] = useState<SwiperType | null>(null);
  const [thumbsSwiper, setThumbsSwiper] = useState<SwiperType | null>(null);
  const [isBeginning, setIsBeginning] = useState(true);
  const [isEnd, setIsEnd] = useState(false);

  const handleMainSwiperInit = (swiper: SwiperType) => {
    setMainSwiper(swiper);
    setIsBeginning(swiper.isBeginning);
    setIsEnd(swiper.isEnd);
  };

  const handleSlideChange = (swiper: SwiperType) => {
    setIsBeginning(swiper.isBeginning);
    setIsEnd(swiper.isEnd);
  };

  const handlePrev = () => {
    if (mainSwiper && !isBeginning) {
      mainSwiper.slidePrev();
    }
  };

  const handleNext = () => {
    if (mainSwiper && !isEnd) {
      mainSwiper.slideNext();
    }
  };

  if (!images || images.length === 0) {
    return null;
  }

  return (
    <Box width="100%">
      {/* 메인 이미지 캐러셀 */}
      <Box position="relative" mb={4}>
        <Swiper
          modules={[Navigation, Thumbs]}
          spaceBetween={16}
          slidesPerView={1.2}
          centeredSlides={true}
          navigation={false}
          thumbs={{
            swiper:
              thumbsSwiper && !thumbsSwiper.destroyed ? thumbsSwiper : null,
          }}
          onSwiper={handleMainSwiperInit}
          onSlideChange={handleSlideChange}
          breakpoints={{
            0: {
              slidesPerView: 1.1,
              spaceBetween: 12,
            },
            640: {
              slidesPerView: 1.2,
              spaceBetween: 16,
            },
            768: {
              slidesPerView: 1.3,
              spaceBetween: 20,
            },
          }}
          style={{
            borderRadius: "12px",
            overflow: "hidden",
            backgroundColor: "#27282C",
          }}
        >
          {images.map((image, index) => (
            <SwiperSlide key={index}>
              <Box
                width="100%"
                height="500px"
                display="flex"
                alignItems="center"
                justifyContent="center"
                bg="#27282C"
              >
                <Image
                  src={image}
                  alt={`${alt} ${index + 1}`}
                  maxWidth="100%"
                  maxHeight="100%"
                  objectFit="contain"
                />
              </Box>
            </SwiperSlide>
          ))}
        </Swiper>

        {/* 커스텀 네비게이션 버튼 */}
        {!isBeginning && (
          <IconButton
            aria-label="이전 이미지"
            position="absolute"
            left="16px"
            top="50%"
            transform="translateY(-50%)"
            bg="transparent"
            borderRadius="full"
            size="md"
            border="1px solid white"
            color="white"
            _hover={{ bg: "rgba(255, 255, 255, 0.1)" }}
            zIndex={10}
            onClick={handlePrev}
            cursor="pointer"
          >
            <FiChevronLeft size={24} color="white" />
          </IconButton>
        )}
        {!isEnd && (
          <IconButton
            aria-label="다음 이미지"
            position="absolute"
            right="16px"
            top="50%"
            transform="translateY(-50%)"
            bg="transparent"
            borderRadius="full"
            size="md"
            border="1px solid white"
            color="white"
            _hover={{ bg: "rgba(255, 255, 255, 0.1)" }}
            zIndex={10}
            onClick={handleNext}
            cursor="pointer"
          >
            <FiChevronRight size={24} color="white" />
          </IconButton>
        )}
      </Box>

      {/* 썸네일 캐러셀 */}
      {images.length > 1 && (
        <Box width="100%">
          <Swiper
            modules={[Thumbs]}
            spaceBetween={12}
            slidesPerView={4}
            watchSlidesProgress
            onSwiper={setThumbsSwiper}
            breakpoints={{
              0: {
                slidesPerView: 3,
                spaceBetween: 8,
              },
              640: {
                slidesPerView: 4,
                spaceBetween: 12,
              },
              768: {
                slidesPerView: 5,
                spaceBetween: 12,
              },
            }}
          >
            {images.map((image, index) => (
              <SwiperSlide key={index}>
                <Box
                  cursor="pointer"
                  borderRadius="md"
                  overflow="hidden"
                  border="2px solid"
                  borderColor="transparent"
                  transition="all 0.2s"
                  _hover={{
                    borderColor: "brand.500",
                  }}
                  css={{
                    "&.swiper-slide-thumb-active": {
                      borderColor: "var(--chakra-colors-brand-500)",
                    },
                  }}
                  height="80px"
                  width="100%"
                >
                  <Image
                    src={image}
                    alt={`썸네일 ${index + 1}`}
                    width="100%"
                    height="100%"
                    objectFit="cover"
                  />
                </Box>
              </SwiperSlide>
            ))}
          </Swiper>
        </Box>
      )}
    </Box>
  );
};

export default ImageCarousel;

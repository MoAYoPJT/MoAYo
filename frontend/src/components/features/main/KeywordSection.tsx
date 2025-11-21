import { Box, Text, VStack, Image } from '@chakra-ui/react';
import { useEffect, useRef, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import MoreButton from '@/components/common/button/morebutton/MoreButton';
import keywordSectionImg from '@/assets/imgs/keyword-section.webp';

const KEYWORDS = [
  '#행사/이벤트',
  '#교육/강좌',
  '#모집/채용',
  '#복지/지원금',
  '#안전/재난',
  '#행정/제도',
  '#교통/도로',
  '#건강/보건',
  '#환경/청소',
  '#주거/부동산',
  '#시설/공공서비스',
  '#출산/육아',
];

const KeywordSection = () => {
  const navigate = useNavigate();
  const sectionRef = useRef<HTMLDivElement>(null);
  const [isVisible, setIsVisible] = useState(false);

  // 무한 스크롤을 위해 키워드를 3번 복제 (무한 반복 효과)
  const duplicatedKeywords = [...KEYWORDS, ...KEYWORDS, ...KEYWORDS];

  useEffect(() => {
    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          setIsVisible(entry.isIntersecting);
        });
      },
      {
        threshold: 0.1,
        rootMargin: '0px 0px -100px 0px',
      }
    );

    const currentRef = sectionRef.current;
    if (currentRef) {
      observer.observe(currentRef);
    }

    return () => {
      if (currentRef) {
        observer.unobserve(currentRef);
      }
    };
  }, []);

  return (
    <Box
      bg="#000000"
      mx="-pageX"
      overflowX="hidden"
      pt={{ base: 0, md: 0 }}
      position="relative"
      ref={sectionRef}
    >
      {/* 키워드 무한 스크롤 영역 (배경) - 이미지 뒤에 위치 */}
      <Box
        position="absolute"
        top={0}
        bottom={0}
        left={0}
        right={0}
        overflow="hidden"
        zIndex={1}
        opacity={0.25}
      >
        {/* 첫 번째 줄: 왼쪽으로 무한 스크롤 */}
        <Box
          position="absolute"
          bottom={{ base: '180px', md: '280px', lg: '380px' }}
          left={0}
          right={0}
          overflow="hidden"
          w="100%"
        >
          <Box
            display="flex"
            gap={12}
            w="fit-content"
            className="keyword-scroll-left"
          >
            {duplicatedKeywords.map((keyword, index) => (
              <Text
                key={`row1-${index}`}
                fontSize={{ base: 'xl', md: '2xl', lg: '3xl' }}
                color="white"
                whiteSpace="nowrap"
                fontWeight="500"
              >
                {keyword}
              </Text>
            ))}
          </Box>
        </Box>

        {/* 두 번째 줄: 오른쪽으로 무한 스크롤 */}
        <Box
          position="absolute"
          bottom={{ base: '120px', md: '220px', lg: '320px' }}
          left={0}
          right={0}
          overflow="hidden"
          w="100%"
        >
          <Box
            display="flex"
            gap={12}
            w="fit-content"
            className="keyword-scroll-right"
          >
            {duplicatedKeywords.map((keyword, index) => (
              <Text
                key={`row2-${index}`}
                fontSize={{ base: 'xl', md: '2xl', lg: '3xl' }}
                color="white"
                whiteSpace="nowrap"
                fontWeight="500"
              >
                {keyword}
              </Text>
            ))}
          </Box>
        </Box>
      </Box>

      {/* 메인 콘텐츠 */}
      <Box
        maxW="8xl"
        mx="auto"
        px={{ base: 4, md: 6 }}
        position="relative"
        zIndex={3}
        pt={{ base: 36, md: 48 }}
        pb={{ base: '325px', md: '425px', lg: '525px' }}
      >
        <VStack
          align={{ base: 'center', md: 'flex-start' }}
          gap={4}
          maxW={{ base: 'full', md: '500px' }}
          textAlign={{ base: 'center', md: 'left' }}
          transform={isVisible ? 'translateY(0)' : 'translateY(50px)'}
          opacity={isVisible ? 1 : 0}
          transition="all 0.8s ease-out"
        >
          <Text
            fontSize={{ base: '2xl', md: '3xl', lg: '4xl' }}
            fontWeight="bold"
            color="white"
            lineHeight="1.3"
          >
            키워드 알림으로 놓치지 마세요
          </Text>
          <Text
            fontSize={{ base: 'md', md: 'lg' }}
            color="gray.300"
            lineHeight="relaxed"
            whiteSpace="pre-line"
          >
            키워드 등록 후 관련 소식이 올라올 때마다 메일로 바로 알려드려요.
            {'\n'}
            놓치기 쉬운 정보를 더 빠르고 편하게 받아볼 수 있습니다.
          </Text>
          <Box
            mt={6}
            transform={isVisible ? 'translateY(0)' : 'translateY(50px)'}
            opacity={isVisible ? 1 : 0}
            transition="all 0.8s ease-out 0.2s"
          >
            <MoreButton
              label="더 보기"
              onClick={() => navigate('/mypage/keyword')}
              iconBg="white"
              iconColor="black"
              color="white"
              pl={0}
              px={0}
            />
          </Box>
        </VStack>

        <Box
          position="absolute"
          right={{ base: '25%', md: '24px' }}
          transform={{ base: 'translateX(50%)', md: 'none' }}
          w={{ base: '500px', md: '600px', lg: '700px' }}
          h={{ base: '500px', md: '520px', lg: '600px' }}
          top={{ base: '100px', md: '120px', lg: '140px' }}
          zIndex={2}
          className="keyword-image-float"
          overflow="hidden"
        >
          <Image
            src={keywordSectionImg}
            alt="키워드 알림"
            w="100%"
            h="110%"
            objectFit="cover"
            objectPosition="center center"
            transform="translateY(-5%)"
          />
        </Box>
      </Box>
    </Box>
  );
};

export default KeywordSection;

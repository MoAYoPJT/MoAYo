import { Box, Text, VStack } from '@chakra-ui/react';
import { useEffect, useRef, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { useHotTopicsStream } from '@/hooks/useHotTopicsStream';
import MyTopicList from '@/components/features/community/MyTopicList';
import MoreButton from '@/components/common/button/morebutton/MoreButton';
import type { CommunityTopicResponse } from '@/api/communityTopics';

const CommunitySection = () => {
  const navigate = useNavigate();
  const sectionRef = useRef<HTMLDivElement>(null);
  const [isVisible, setIsVisible] = useState(false);

  // 핫 토픽 스트림 구독
  const { topics: streamedHotTopics } = useHotTopicsStream();

  // 핫 토픽을 CommunityTopicResponse 형태로 변환 (BEST 5만)
  const bestTopics: CommunityTopicResponse[] = streamedHotTopics
    .slice(0, 5)
    .map((topic) => ({
      id: topic.topic_id,
      name: topic.topic_name,
      interest_count: topic.post_count || 0,
    }));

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

    if (sectionRef.current) {
      observer.observe(sectionRef.current);
    }

    return () => {
      if (sectionRef.current) {
        observer.unobserve(sectionRef.current);
      }
    };
  }, []);

  return (
    <Box
      bg="#000000"
      mx="-pageX"
      overflowX="hidden"
      overflowY="visible"
      pt={{ base: 24, md: 32 }}
      pb={{ base: 8, md: 12 }}
      ref={sectionRef}
    >
      <Box maxW="8xl" mx="auto" px={{ base: 4, md: 6 }}>
        <VStack align="stretch" gap={{ base: 8, md: 10 }}>
          <VStack
            align="center"
            gap={3}
            textAlign="center"
            pt={{ base: 18, md: 24 }}
            transform={isVisible ? 'translateY(0)' : 'translateY(50px)'}
            opacity={isVisible ? 1 : 0}
            transition="all 0.8s ease-out"
          >
            <Text
              fontSize={{ base: '2xl', md: '3xl' }}
              fontWeight="bold"
              color="white"
            >
              살아있는 동네 소식, 내가 만드는 커뮤니티
            </Text>
            <Text
              fontSize={{ base: 'md', md: 'lg' }}
              color="gray.300"
              lineHeight="relaxed"
              whiteSpace="pre-line"
            >
              이웃들과 도움이 되는 정보를 함께 나눠보세요.
              {'\n'}
              편하게 이야기 나누며 우리 동네를 더 가까이 느낄 수 있습니다.
            </Text>
            <Box
              width={{ base: '50px', md: '70px' }}
              height="1px"
              bg="gray.400"
              mt={10}
            />
          </VStack>

          <Box
            textAlign="center"
            pb={{ base: 8, md: 12 }}
            transform={isVisible ? 'translateY(0)' : 'translateY(50px)'}
            opacity={isVisible ? 1 : 0}
            transition="all 0.8s ease-out 0.2s"
          >
            <Text
              fontSize={{ base: 'xl', md: '2xl' }}
              fontWeight="bold"
              color="white"
              mb={10}
            >
              현재 BEST 5
            </Text>
            {bestTopics.length > 0 ? (
              <MyTopicList
                topics={bestTopics}
                textColor="white"
                subTextColor="gray.300"
                justify="center"
              />
            ) : (
              <Text color="gray.400">인기 토픽을 불러오는 중...</Text>
            )}
          </Box>

          <Box
            display="flex"
            justifyContent="center"
            pt={{ base: 6, md: 8 }}
            transform={isVisible ? 'translateY(0)' : 'translateY(50px)'}
            opacity={isVisible ? 1 : 0}
            transition="all 0.8s ease-out 0.4s"
          >
            <MoreButton
              label="더 보기"
              onClick={() => navigate('/community')}
              iconBg="white"
              iconColor="black"
              color="white"
              px={0}
            />
          </Box>
        </VStack>
      </Box>
    </Box>
  );
};

export default CommunitySection;

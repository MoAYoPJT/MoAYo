import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import { Box, Text, VStack, Container, HStack, Image } from '@chakra-ui/react';
import BaseButton from '@/components/common/basebutton/BaseButton';

interface Topic {
  id: string;
  name: string;
  icon: string;
  postCount: number;
}

const topics: Topic[] = [
  {
    id: 'youth-job',
    name: '청년·취업',
    icon: '/images/topic_temp.png',
    postCount: 512,
  },
  {
    id: 'family',
    name: '가족·육아',
    icon: '/images/topic_temp.png',
    postCount: 1086,
  },
  {
    id: 'health',
    name: '건강',
    icon: '/images/topic_temp.png',
    postCount: 164,
  },
  {
    id: 'culture-festival',
    name: '문화·여가',
    icon: '/images/topic_temp.png',
    postCount: 512,
  },
  {
    id: 'housing',
    name: '주거·부동산',
    icon: '/images/topic_temp.png',
    postCount: 1086,
  },
  {
    id: 'traffic',
    name: '교통·주차',
    icon: '/images/topic_temp.png',
    postCount: 164,
  },
  {
    id: 'environment',
    name: '환경',
    icon: '/images/topic_temp.png',
    postCount: 164,
  },
  {
    id: 'small-business',
    name: '소상공인',
    icon: '/images/topic_temp.png',
    postCount: 164,
  },
  {
    id: 'volunteer',
    name: '봉사·나눔',
    icon: '/images/topic_temp.png',
    postCount: 512,
  },
  {
    id: 'general-info',
    name: '일상·소통',
    icon: '/images/topic_temp.png',
    postCount: 1086,
  },
  {
    id: 'pets',
    name: '반려동물',
    icon: '/images/topic_temp.png',
    postCount: 164,
  },
  {
    id: 'sports',
    name: '스포츠',
    icon: '/images/topic_temp.png',
    postCount: 512,
  },
];

const CommunityTopicsPage = () => {
  const navigate = useNavigate();
  const [selectedTopics, setSelectedTopics] = useState<Set<string>>(new Set());

  const handleTopicClick = (topicId: string) => {
    setSelectedTopics((prev) => {
      const newSet = new Set(prev);
      if (newSet.has(topicId)) {
        newSet.delete(topicId);
      } else {
        newSet.add(topicId);
      }
      return newSet;
    });
  };

  const handleCancel = () => {
    navigate(-1);
  };

  const handleComplete = () => {
    // TODO: 선택한 토픽 저장 로직
    console.log('Selected topics:', Array.from(selectedTopics));
    navigate('/community');
  };

  return (
    <Container maxW="6xl" pt={20} pb={28}>
      <VStack align="stretch" gap={10}>
        {/* 제목 */}
        <Box textAlign="center">
          <Text textStyle="heading-xl" mb={2}>
            관심있는 TOPIC을 골라주세요
          </Text>
        </Box>

        {/* 토픽 그리드 */}
        <Box
          display="grid"
          gridTemplateColumns={{
            base: 'repeat(3, 100px)',
            md: 'repeat(4, 100px)',
          }}
          justifyContent="center"
          columnGap="80px"
          rowGap="50px"
        >
          {topics.map((topic) => {
            const isSelected = selectedTopics.has(topic.id);
            return (
              <VStack
                key={topic.id}
                gap={2}
                cursor="pointer"
                onClick={() => handleTopicClick(topic.id)}
                transition="all 0.2s"
                _hover={{
                  transform: 'translateY(-2px)',
                }}
              >
                <Image
                  src={topic.icon}
                  alt={topic.name}
                  w="100px"
                  h="100px"
                  objectFit="cover"
                  rounded="full"
                  bg={isSelected ? 'orange.400' : 'gray.100'}
                  transition="all 0.2s"
                  filter={isSelected ? 'none' : 'opacity(0.3)'}
                  opacity={isSelected ? 1 : 0.7}
                  onError={(e) => {
                    e.currentTarget.style.display = 'none';
                  }}
                />
                <VStack gap={0}>
                  <Text
                    textStyle="body-md"
                    fontWeight="600"
                    color={isSelected ? 'gray.700' : 'gray.400'}
                  >
                    {topic.name}
                  </Text>
                  <Text
                    textStyle="body-sm"
                    color={isSelected ? 'gray.500' : 'gray.400'}
                  >
                    게시글 {topic.postCount.toLocaleString()}개
                  </Text>
                </VStack>
              </VStack>
            );
          })}
        </Box>

        {/* 하단 버튼 */}
        <HStack
          gap={4}
          mt={8}
          maxW={{
            base: 'calc(3 * 100px + 2 * 80px)',
            md: 'calc(4 * 100px + 3 * 80px)',
          }}
          mx="auto"
          w="100%"
        >
          <BaseButton
            variant="outline"
            colorPalette="gray"
            onClick={handleCancel}
            flex={1}
            bg="gray.200"
            color="gray.600"
            border="none"
            rounded="xl"
            h="50px"
            _hover={{
              bg: 'gray.300',
            }}
          >
            취소
          </BaseButton>
          <BaseButton
            variant="primary"
            colorPalette="brand"
            onClick={handleComplete}
            flex={1}
            bg="orange.500"
            color="white"
            border="none"
            rounded="xl"
            h="50px"
            _hover={{
              bg: 'orange.600',
            }}
          >
            선택완료
          </BaseButton>
        </HStack>
      </VStack>
    </Container>
  );
};

export default CommunityTopicsPage;

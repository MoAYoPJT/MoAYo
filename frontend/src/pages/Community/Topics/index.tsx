import { useEffect, useState } from 'react';
import { useNavigate } from 'react-router-dom';
import {
  Box,
  Text,
  VStack,
  Container,
  HStack,
  Image,
  Spinner,
  Center,
} from '@chakra-ui/react';
import BaseButton from '@/components/common/basebutton/BaseButton';
import { COMMUNITY_TOPICS, getTopicIconByName } from '@/constants/topics';
import {
  getAllCommunityTopics,
  getMyCommunityTopics,
  syncMyCommunityTopics,
  type CommunityTopicResponse,
} from '@/api/communityTopics';
import { toaster } from '@/components/ui/toaster';

const CommunityTopicsPage = () => {
  const navigate = useNavigate();
  const [topics, setTopics] = useState<CommunityTopicResponse[]>([]);
  const [selectedTopics, setSelectedTopics] = useState<Set<number>>(new Set());
  const [isLoading, setIsLoading] = useState(true);
  const [isSaving, setIsSaving] = useState(false);
  const [errorMessage, setErrorMessage] = useState<string | null>(null);

  useEffect(() => {
    const fetchTopics = async () => {
      try {
        setIsLoading(true);
        setErrorMessage(null);
        const [allTopics, myTopics] = await Promise.all([
          getAllCommunityTopics(),
          getMyCommunityTopics(),
        ]);
        setTopics(allTopics);
        setSelectedTopics(new Set(myTopics.map((topic) => topic.id)));
      } catch (error) {
        console.error('관심 토픽 로드 실패:', error);
        setErrorMessage(
          '토픽 정보를 불러오지 못했습니다. 잠시 후 다시 시도해주세요.'
        );
      } finally {
        setIsLoading(false);
      }
    };

    fetchTopics();
  }, []);

  const handleTopicClick = (topicId: number) => {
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

  const handleComplete = async () => {
    try {
      setIsSaving(true);
      const topicIds = Array.from(selectedTopics);
      await syncMyCommunityTopics(topicIds);
      toaster.create({
        type: 'success',
        title: '관심 토픽이 저장되었습니다.',
      });
      navigate('/community');
    } catch (error) {
      console.error('관심 토픽 저장 실패:', error);
      toaster.create({
        type: 'error',
        title: '관심 토픽 저장에 실패했습니다.',
        description: '다시 시도해주세요.',
      });
    } finally {
      setIsSaving(false);
    }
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
        {isLoading ? (
          <Center py={20}>
            <Spinner size="lg" color="orange.400" />
          </Center>
        ) : topics.length === 0 ? (
          <Center py={20}>
            <Text color="gray.500">
              표시할 토픽이 없습니다. 잠시 후 다시 시도해주세요.
            </Text>
          </Center>
        ) : (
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
              const topicMeta = COMMUNITY_TOPICS.find(
                (meta) => meta.name === topic.name
              );
              const iconSrc = getTopicIconByName(topic.name);
              const interestCount =
                topic.interest_count ?? topicMeta?.postCount ?? 0;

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
                  align="center"
                >
                  <Image
                    src={iconSrc}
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
                  <VStack gap={0} align="center" textAlign="center">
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
                      관심 {interestCount.toLocaleString()}명
                    </Text>
                  </VStack>
                </VStack>
              );
            })}
          </Box>
        )}

        {errorMessage && !isLoading && (
          <Center>
            <Text color="red.500" textStyle="body-sm">
              {errorMessage}
            </Text>
          </Center>
        )}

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
            disabled={isSaving}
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
            loading={isSaving}
            disabled={isSaving}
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

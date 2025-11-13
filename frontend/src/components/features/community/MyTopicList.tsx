import { Box, Text, VStack, Wrap, WrapItem, Image } from '@chakra-ui/react';
import type { CommunityTopicResponse } from '@/api/communityTopics';
import { getTopicIconByName } from '@/constants/topics';

interface MyTopicListProps {
  topics: CommunityTopicResponse[];
}

const MyTopicList = ({ topics }: MyTopicListProps) => {
  if (topics.length === 0) {
    return null;
  }

  return (
    <Box>
      <Wrap
        columnGap={{ base: '40px', md: '60px' }}
        rowGap={{ base: '36px', md: '48px' }}
        justify="flex-start"
      >
        {topics.map((topic) => (
          <WrapItem key={topic.id}>
            <VStack gap={2} minW="120px" align="center">
              <Image
                src={getTopicIconByName(topic.name)}
                alt={topic.name}
                w="96px"
                h="96px"
                objectFit="cover"
                rounded="full"
                bg="orange.400"
              />
              <VStack gap={0} align="center" textAlign="center">
                <Text textStyle="body-md" fontWeight="700" color="gray.700">
                  {topic.name}
                </Text>
                <Text textStyle="body-sm" color="gray.500">
                  관심 {topic.interest_count.toLocaleString()}명
                </Text>
              </VStack>
            </VStack>
          </WrapItem>
        ))}
      </Wrap>
    </Box>
  );
};

export default MyTopicList;

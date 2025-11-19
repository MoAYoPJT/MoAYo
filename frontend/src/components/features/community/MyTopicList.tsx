import { Box, Text, VStack, Wrap, WrapItem, Image } from '@chakra-ui/react';
import { Link } from 'react-router-dom';
import type { CommunityTopicResponse } from '@/api/communityTopics';
import { getTopicIconById, getTopicNameById } from '@/constants/topics';

interface MyTopicListProps {
  topics: CommunityTopicResponse[];
  textColor?: string;
  subTextColor?: string;
  justify?: 'flex-start' | 'center' | 'flex-end';
}

const MyTopicList = ({ topics, textColor = 'gray.700', subTextColor = 'gray.500', justify = 'flex-start' }: MyTopicListProps) => {
  if (topics.length === 0) {
    return null;
  }

  return (
    <Box>
      <Wrap
        columnGap={{ base: '40px', md: '60px' }}
        rowGap={{ base: '36px', md: '48px' }}
        justify={justify}
      >
        {topics.map((topic) => (
          <WrapItem key={topic.id}>
            <Link
              to={`/community/topics/${topic.id}`}
              style={{ textDecoration: 'none' }}
            >
              <VStack
                gap={2}
                minW="120px"
                align="center"
                cursor="pointer"
                transition="transform 0.2s ease"
                _hover={{ transform: 'translateY(-4px)' }}
              >
                <Image
                  src={getTopicIconById(topic.id)}
                  alt={topic.name}
                  w="96px"
                  h="96px"
                  objectFit="cover"
                  rounded="full"
                  bg="orange.400"
                />
                <VStack gap={0} align="center" textAlign="center">
                  <Text textStyle="body-md" fontWeight="700" color={textColor}>
                    {getTopicNameById(topic.name) ?? topic.name}
                  </Text>
                  <Text textStyle="body-sm" color={subTextColor}>
                    관심 {topic.interest_count.toLocaleString()}명
                  </Text>
                </VStack>
              </VStack>
            </Link>
          </WrapItem>
        ))}
      </Wrap>
    </Box>
  );
};

export default MyTopicList;

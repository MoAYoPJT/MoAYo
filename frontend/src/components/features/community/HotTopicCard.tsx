import { Box, Flex, Text, VStack, chakra } from '@chakra-ui/react';
import { Link as RouterLink } from 'react-router-dom';

export type HotTopicItem = {
  id: number | string;
  name: string;
  href?: string;
  rank?: number;
  postCount?: number;
};

export type HotTopicCardProps = {
  title?: string;
  topics: HotTopicItem[];
  onTopicClick?: (topic: HotTopicItem) => void;
  lastUpdatedLabel?: string | null;
};

const HotTopicButton = chakra('button');

const HotTopicCard = ({
  title = 'HOT TOPIC',
  topics,
  onTopicClick,
  lastUpdatedLabel,
}: HotTopicCardProps) => {
  return (
    <Box
      bg="white"
      borderWidth="1px"
      borderColor="gray.200"
      borderRadius="xl"
      p={{ base: '5', md: '6' }}
    >
      <Flex align="center" justify="space-between">
        <Text
          fontSize="md"
          fontWeight="extrabold"
          color="brand.solid"
          letterSpacing="wide"
        >
          {title}
        </Text>
        {lastUpdatedLabel ? (
          <Text fontSize="xs" color="gray.400">
            {lastUpdatedLabel}
          </Text>
        ) : null}
      </Flex>

      <VStack align="stretch" gap="3" mt="5">
        {topics.map((topic, index) => {
          const rankLabel =
            typeof topic.rank === 'number' ? topic.rank : index + 1;

          const content = (
            <Flex align="center" justify="space-between" w="full">
              <Flex align="center" gap="3">
                <Text fontSize="sm" color="gray.400" minW="20px">
                  {rankLabel}
                </Text>
                <Text fontSize="sm" color="gray.700" fontWeight="medium">
                  {topic.name}
                </Text>
              </Flex>
            </Flex>
          );

          if (onTopicClick) {
            return (
              <HotTopicButton
                key={topic.id}
                type="button"
                onClick={() => onTopicClick(topic)}
                textAlign="left"
                w="full"
                bg="transparent"
                _hover={{ bg: 'gray.50' }}
                _active={{ bg: 'gray.100' }}
                px="2"
                py="1"
                borderRadius="md"
              >
                {content}
              </HotTopicButton>
            );
          }

          if (topic.href) {
            return (
              <RouterLink
                key={topic.id}
                to={topic.href}
                style={{ textDecoration: 'none' }}
              >
                <Box
                  px="2"
                  py="1"
                  borderRadius="md"
                  _hover={{ bg: 'gray.50' }}
                  transition="background-color 0.2s ease"
                >
                  {content}
                </Box>
              </RouterLink>
            );
          }

          return (
            <Box key={topic.id} px="2" py="1" borderRadius="md">
              {content}
            </Box>
          );
        })}
      </VStack>
    </Box>
  );
};

export default HotTopicCard;

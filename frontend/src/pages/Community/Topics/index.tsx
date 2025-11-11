import { Box, Text, VStack } from '@chakra-ui/react';

const CommunityTopicsPage = () => {
  return (
    <Box px="pageX">
      <VStack align="stretch" gap={{ base: 8, md: 10 }}>
        <Box textAlign="center" py={12}>
          <Text textStyle="heading-xl" mb={3}>
            관심 토픽 선택
          </Text>
          <Text textStyle="body-md" color="gray.500">
            관심 있는 토픽을 선택해주세요.
          </Text>
        </Box>
      </VStack>
    </Box>
  );
};

export default CommunityTopicsPage;


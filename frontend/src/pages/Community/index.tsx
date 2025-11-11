import { Box, Text, VStack } from '@chakra-ui/react';

const CommunityListPage = () => {
  return (
    <Box px="pageX">
      <VStack align="stretch" gap={{ base: 8, md: 10 }}>
        <Box textAlign="center" py={12}>
          <Text textStyle="heading-xl" mb={3}>
            커뮤니티 게시글 목록
          </Text>
          <Text textStyle="body-md" color="gray.500">
            모든 게시글 목록 페이지입니다.
          </Text>
        </Box>
      </VStack>
    </Box>
  );
};

export default CommunityListPage;


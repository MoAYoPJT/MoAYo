import { Box, Flex, Text, Heading } from "@chakra-ui/react";
import MyPageSidebar from "@/components/features/mypage/MyPageSidebar";

const KeywordPage = () => {
  return (
    <Flex minH="100vh" bg="gray.50">
      {/* Sidebar */}
      <MyPageSidebar />

      {/* Main Content */}
      <Box flex={1} p={8}>
        <Box maxW="800px" mx="auto">
          <Heading textStyle="heading-xl" mb={4}>
            키워드 관리
          </Heading>
          <Text textStyle="body-md">키워드 관리 페이지입니다.</Text>
        </Box>
      </Box>
    </Flex>
  );
};

export default KeywordPage;

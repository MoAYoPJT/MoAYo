import { Box, Flex, Text, Heading, VStack, Icon } from "@chakra-ui/react";
import { LuConstruction } from "react-icons/lu";
import MyPageSidebar from "@/components/features/mypage/MyPageSidebar";

const KeywordPage = () => {
  return (
    <Flex minH="100vh" bg="gray.50">
      {/* Sidebar */}
      <MyPageSidebar />

      {/* Main Content */}
      <Box flex={1} p={8}>
        <Box maxW="800px" mx="auto">
          <Heading textStyle="heading-xl" mb={8}>
            키워드 관리
          </Heading>

          {/* 개발 중 메시지 */}
          <Box
            bg="white"
            borderRadius="xl"
            p={12}
            boxShadow="sm"
            border="1px solid"
            borderColor="gray.200"
          >
            <VStack gap={6} align="center" textAlign="center">
              <Box
                bg="orange.50"
                borderRadius="full"
                p={6}
                display="flex"
                alignItems="center"
                justifyContent="center"
              >
                <Icon
                  as={LuConstruction}
                  boxSize={16}
                  color="orange.500"
                />
              </Box>

              <VStack gap={3} align="center">
                <Heading
                  fontSize="2xl"
                  fontWeight="bold"
                  color="gray.800"
                >
                  개발 중인 기능입니다
                </Heading>
                <Text
                  fontSize="md"
                  color="gray.600"
                  maxW="400px"
                  lineHeight="tall"
                >
                  키워드 관리 기능은 현재 개발 중입니다.
                  <br />
                  곧 만나보실 수 있습니다.
                </Text>
              </VStack>

              <Box
                mt={4}
                px={4}
                py={2}
                bg="gray.50"
                borderRadius="md"
                border="1px solid"
                borderColor="gray.200"
              >
                <Text fontSize="sm" color="gray.500">
                  🚧 Coming Soon
                </Text>
              </Box>
            </VStack>
          </Box>
        </Box>
      </Box>
    </Flex>
  );
};

export default KeywordPage;

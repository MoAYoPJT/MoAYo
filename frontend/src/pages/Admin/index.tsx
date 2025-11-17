import { Box, Container, VStack, Text, Card, Grid } from "@chakra-ui/react";
import { LuFileText, LuGlobe, LuTrendingUp } from "react-icons/lu";

const AdminPage = () => {
  const adminStats = [
    {
      title: "총 사이트 수",
      value: "189",
      description: "크롤링 중인 사이트",
      icon: LuGlobe,
      color: "blue",
    },
    {
      title: "게시글 수",
      value: "1,234",
      description: "등록된 게시글",
      icon: LuFileText,
      color: "green",
    },
    {
      title: "이번 달 조회수",
      value: "45,678",
      description: "사용자 조회 통계",
      icon: LuTrendingUp,
      color: "purple",
    },
  ];

  return (
    <Box minH="100vh" bg="gray.50" p={{ base: '4', md: '6' }}>
      <Container maxW="7xl">
        <VStack gap="8" align="stretch">
          {/* 페이지 헤더 */}
          <Box>
            <Text fontSize="3xl" fontWeight="bold" color="gray.900" mb="2">
              관리자 대시보드
            </Text>
            <Text color="gray.600">서비스 현황을 한눈에 확인하세요</Text>
          </Box>

          {/* 통계 카드 */}
          <Grid
            templateColumns={{
              base: "1fr",
              md: "repeat(2, 1fr)",
              lg: "repeat(3, 1fr)",
            }}
            gap="6"
          >
            {adminStats.map((stat, index) => (
              <Card.Root
                key={index}
                variant="elevated"
                p="6"
                _hover={{ shadow: "lg" }}
                transition="all 0.2s"
              >
                <VStack gap="4" align="start">
                  <stat.icon
                    size="48px"
                    color={`var(--chakra-colors-${stat.color}-600)`}
                  />
                  <VStack gap="2" align="start">
                    <Text fontSize="sm" color="gray.600">
                      {stat.title}
                    </Text>
                    <Text fontSize="3xl" fontWeight="bold" color="gray.900">
                      {stat.value}
                    </Text>
                    <Text fontSize="sm" color="gray.500">
                      {stat.description}
                    </Text>
                  </VStack>
                </VStack>
              </Card.Root>
            ))}
          </Grid>
        </VStack>
      </Container>
    </Box>
  );
};

export default AdminPage;

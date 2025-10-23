import React from "react";
import { Link } from "react-router-dom";
import { Box, Container, VStack, Text, Card, Grid } from "@chakra-ui/react";
import { LuFileText, LuGlobe, LuTrendingUp } from "react-icons/lu";

const AdminPage = () => {
  const adminActions = [
    {
      title: "게시글 관리",
      description: "게시글을 추가, 수정, 삭제할 수 있습니다",
      href: "/admin/posts",
      icon: LuFileText,
      color: "blue",
    },
    {
      title: "크롤링 관리",
      description: "크롤링 대상 사이트를 관리합니다",
      href: "/admin/crawling",
      icon: LuGlobe,
      color: "green",
    },
    {
      title: "통계",
      description: "서비스 이용 통계를 확인합니다",
      href: "/admin/stats",
      icon: LuTrendingUp,
      color: "purple",
    },
  ];

  return (
    <Box minH="100vh" bg="gray.50">
      {/* Main Content */}
      <Container maxW="7xl" px="4" py="8">
        <Grid
          templateColumns={{
            base: "1fr",
            md: "repeat(2, 1fr)",
            lg: "repeat(3, 1fr)",
          }}
          gap="6"
        >
          {adminActions.map((action, index) => (
            <Card.Root
              key={index}
              variant="elevated"
              p="6"
              cursor="pointer"
              _hover={{ shadow: "lg" }}
              transition="all 0.2s"
            >
              <Link to={action.href}>
                <VStack gap="4" align="start">
                  <action.icon
                    size="48px"
                    color={`var(--chakra-colors-${action.color}-600)`}
                  />
                  <VStack gap="2" align="start">
                    <Text fontSize="xl" fontWeight="bold" color="gray.900">
                      {action.title}
                    </Text>
                    <Text color="gray.600">{action.description}</Text>
                  </VStack>
                </VStack>
              </Link>
            </Card.Root>
          ))}
        </Grid>
      </Container>
    </Box>
  );
};

export default AdminPage;

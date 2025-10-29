import { Box, Flex, Text, VStack, Icon } from "@chakra-ui/react";
import { Link, useLocation, useNavigate } from "react-router-dom";
import { FiSquare, FiFileText, FiBarChart, FiLogOut } from "react-icons/fi";

const AdminSidebar = () => {
  const location = useLocation();
  const navigate = useNavigate();

  const navItems = [
    { name: "크롤링 관리", path: "/admin/crawling", icon: FiSquare },
    { name: "게시글 관리", path: "/admin/posts", icon: FiFileText },
    { name: "통계", path: "/admin/stats", icon: FiBarChart },
  ];

  return (
    <Flex
      direction="column"
      w="250px"
      bg="gray.800"
      color="white"
      p="4"
      shadow="md"
    >
      {/* 로고/서비스 이름 */}
      <Flex align="center" mb="8" p="2">
        <Box bg="orange.500" w="8" h="8" mr="2" />
        <Text fontSize="2xl" fontWeight="bold">
          모아요
        </Text>
      </Flex>

      {/* 네비게이션 메뉴 */}
      <VStack align="stretch" gap="3" flex="1">
        {navItems.map((item) => (
          <Link to={item.path} key={item.path}>
            <Flex
              align="center"
              p="3"
              borderRadius="md"
              _hover={{ bg: "gray.700" }}
              bg={
                location.pathname.startsWith(item.path)
                  ? "orange.500"
                  : "transparent"
              }
            >
              <Icon as={item.icon} mr="3" />
              <Text fontWeight="medium">{item.name}</Text>
            </Flex>
          </Link>
        ))}
      </VStack>

      {/* 로그아웃 */}
      <Flex
        align="center"
        p="3"
        borderRadius="md"
        _hover={{ bg: "gray.700" }}
        cursor="pointer"
        onClick={() => {
          // 로그아웃 로직 (인증 없이 간단히 처리)
          navigate("/");
        }}
      >
        <Icon as={FiLogOut} mr="3" />
        <Text fontWeight="medium">로그아웃</Text>
      </Flex>
    </Flex>
  );
};

export default AdminSidebar;

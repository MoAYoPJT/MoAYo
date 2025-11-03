import { Flex, Text, VStack, Icon, Image } from "@chakra-ui/react";
import { Link, useLocation, useNavigate } from "react-router-dom";
import { FiLayout, FiSquare, FiFileText, FiLogOut } from "react-icons/fi";
import { logout as logoutAPI } from "@/api/logout";
import { useAuthStore } from "@/stores/authStore";

const AdminSidebar = () => {
  const location = useLocation();
  const navigate = useNavigate();
  const doLogout = useAuthStore((s) => s.logout);

  const handleLogout = async () => {
    try {
      await logoutAPI();
    } finally {
      doLogout();
      navigate("/login");
    }
  };

  const navItems = [
    { name: "대시보드", path: "/admin", icon: FiLayout },
    { name: "크롤링 관리", path: "/admin/crawling", icon: FiSquare },
    { name: "게시글 관리", path: "/admin/posts", icon: FiFileText },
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
        <Image
          src="/logo.svg"
          alt="모아요 로고"
          h="32px"
          objectFit="contain"
          mr="2"
        />
        <Text fontSize="2xl" fontWeight="bold" color="white">
          모아요
        </Text>
      </Flex>

      {/* 네비게이션 메뉴 */}
      <VStack align="stretch" gap="3" flex="1">
        {navItems.map((item) => {
          const isActive =
            item.path === "/admin"
              ? location.pathname === "/admin"
              : location.pathname.startsWith(item.path);
          return (
            <Link to={item.path} key={item.path}>
              <Flex
                align="center"
                p="3"
                borderRadius="md"
                _hover={{ bg: "brand.500" }}
                bg={isActive ? "brand.500" : "transparent"}
              >
                <Icon as={item.icon} mr="3" color="white" />
                <Text fontWeight="medium" color="white">
                  {item.name}
                </Text>
              </Flex>
            </Link>
          );
        })}
      </VStack>

      {/* 로그아웃 */}
      <Flex
        align="center"
        p="3"
        borderRadius="md"
        _hover={{ bg: "brand.500" }}
        cursor="pointer"
        onClick={handleLogout}
      >
        <Icon as={FiLogOut} mr="3" color="white" />
        <Text fontWeight="medium" color="white">
          로그아웃
        </Text>
      </Flex>
    </Flex>
  );
};

export default AdminSidebar;

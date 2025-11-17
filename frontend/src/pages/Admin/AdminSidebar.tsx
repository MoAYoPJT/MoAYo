import { Flex, Text, VStack, HStack, Icon, Image, Box, IconButton, Drawer } from '@chakra-ui/react';
import { Link, useLocation, useNavigate } from 'react-router-dom';
import {
  FiLayout,
  FiSquare,
  FiFileText,
  FiLogOut,
  FiList,
  FiMenu,
} from 'react-icons/fi';
import { useState } from 'react';
import { logout as logoutAPI } from '@/api/logout';
import { useAuthStore } from '@/stores/authStore';
import BaseButton from '@/components/common/basebutton/BaseButton';

const AdminSidebar = () => {
  const location = useLocation();
  const navigate = useNavigate();
  const doLogout = useAuthStore((s) => s.logout);
  const [isDrawerOpen, setIsDrawerOpen] = useState(false);

  const handleLogout = async () => {
    try {
      await logoutAPI();
    } finally {
      doLogout();
      navigate('/login');
    }
  };

  const navItems = [
    { name: '대시보드', path: '/admin', icon: FiLayout },
    { name: '크롤링 관리', path: '/admin/crawling', icon: FiSquare },
    { name: '크롤링 로그', path: '/admin/crawl-logs', icon: FiList },
    { name: '게시글 관리', path: '/admin/posts', icon: FiFileText },
  ];

  return (
    <>
      {/* 모바일: 상단 헤더 바 (햄버거 메뉴) */}
      <Box
        display={{ base: 'block', md: 'none' }}
        w="full"
        bg="gray.800"
        color="white"
        shadow="md"
        px="4"
        py="3"
      >
        <Flex justify="space-between" align="center">
          {/* 로고/서비스 이름 */}
          <Link to="/">
            <Flex
              align="center"
              cursor="pointer"
              transition="opacity 0.2s"
              _hover={{ opacity: 0.8 }}
            >
              <Image
                src="/logo.svg"
                alt="모아요 로고"
                h="24px"
                objectFit="contain"
                mr="1.5"
              />
              <Text fontSize="md" fontWeight="bold" color="white">
                모아요
              </Text>
            </Flex>
          </Link>

          {/* 햄버거 메뉴 버튼 */}
          <IconButton
            variant="ghost"
            aria-label="메뉴"
            color="white"
            bg="transparent"
            _hover={{ bg: 'gray.700' }}
            _active={{ bg: 'gray.600' }}
            onClick={() => setIsDrawerOpen(true)}
          >
            <Icon as={FiMenu} color="white" fontSize="20px" />
          </IconButton>

          {/* Drawer 메뉴 */}
          <Drawer.Root
            open={isDrawerOpen}
            onOpenChange={(details) => setIsDrawerOpen(details.open)}
            placement="end"
          >
            <Drawer.Backdrop />
            <Drawer.Positioner>
              <Drawer.Content 
                bg="gray.800" 
                color="white" 
                w="250px"
                position="fixed"
                right="0"
                top="0"
                bottom="0"
                left="auto"
              >
                <Drawer.Header borderBottom="1px solid" borderColor="gray.700">
                  <Text fontSize="xl" fontWeight="bold" color="white">
                    관리자 사이트
                  </Text>
                </Drawer.Header>
                <Drawer.Body p="4" display="flex" flexDirection="column" minH="0">
                  <VStack align="stretch" gap="3" flex="1">
                    {navItems.map((item) => {
                      const isActive =
                        item.path === '/admin'
                          ? location.pathname === '/admin'
                          : location.pathname.startsWith(item.path);
                      return (
                        <Link
                          to={item.path}
                          key={item.path}
                          onClick={() => setIsDrawerOpen(false)}
                        >
                          <Flex
                            align="center"
                            p="3"
                            borderRadius="md"
                            _hover={{ bg: 'brand.500' }}
                            bg={isActive ? 'brand.500' : 'transparent'}
                            cursor="pointer"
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
                    _hover={{ bg: 'brand.500' }}
                    cursor="pointer"
                    onClick={() => {
                      handleLogout();
                      setIsDrawerOpen(false);
                    }}
                    mt="auto"
                  >
                    <Icon as={FiLogOut} mr="3" color="white" />
                    <Text fontWeight="medium" color="white">
                      로그아웃
                    </Text>
                  </Flex>
                </Drawer.Body>
              </Drawer.Content>
            </Drawer.Positioner>
          </Drawer.Root>
        </Flex>
      </Box>

      {/* 데스크톱: 왼쪽 세로 사이드바 */}
      <Flex
        display={{ base: 'none', md: 'flex' }}
        direction="column"
        w="250px"
        bg="gray.800"
        color="white"
        p="4"
        shadow="md"
        minH="100vh"
      >
        {/* 로고/서비스 이름 */}
        <Link to="/">
          <Flex
            align="center"
            mb="8"
            p="2"
            borderRadius="md"
            _hover={{ bg: 'gray.700' }}
            cursor="pointer"
            transition="background 0.2s"
          >
            <Image
              src="/logo.svg"
              alt="모아요 로고"
              h="28px"
              objectFit="contain"
              mr="2"
            />
            <Text fontSize="xl" fontWeight="bold" color="white">
              모아요
            </Text>
          </Flex>
        </Link>

        {/* 네비게이션 메뉴 */}
        <VStack align="stretch" gap="3" flex="1">
          {navItems.map((item) => {
            const isActive =
              item.path === '/admin'
                ? location.pathname === '/admin'
                : location.pathname.startsWith(item.path);
            return (
              <Link to={item.path} key={item.path}>
                <Flex
                  align="center"
                  p="3"
                  borderRadius="md"
                  _hover={{ bg: 'brand.500' }}
                  bg={isActive ? 'brand.500' : 'transparent'}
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
          _hover={{ bg: 'brand.500' }}
          cursor="pointer"
          onClick={handleLogout}
        >
          <Icon as={FiLogOut} mr="3" color="white" />
          <Text fontWeight="medium" color="white">
            로그아웃
          </Text>
        </Flex>
      </Flex>
    </>
  );
};

export default AdminSidebar;

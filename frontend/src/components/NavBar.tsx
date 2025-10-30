import {
  Box,
  Flex,
  Text,
  HStack,
  useBreakpointValue,
  Drawer,
  IconButton,
} from "@chakra-ui/react";
import { Link, useNavigate, useLocation } from "react-router-dom";
import BaseButton from "./common/basebutton/BaseButton";
import { FiMapPin, FiMenu } from "react-icons/fi";
import { LuArrowLeft, LuLogOut } from "react-icons/lu";
import { useState } from "react";
import { useAuthStore } from "@/stores/authStore";
import ProfileMenu from "@/components/features/profile/ProfileMenu";
import { logout as logoutAPI } from "@/api/logout";

const NavBar = () => {
  const isMobile = useBreakpointValue({ base: true, md: false });
  const [isDrawerOpen, setIsDrawerOpen] = useState(false);
  const location = useLocation();
  const navigate = useNavigate();

  const user = useAuthStore((s) => s.user);
  const doLogout = useAuthStore((s) => s.logout);
  const username = user?.username || null;

  // 관리자 페이지에서는 NavBar를 숨김
  const isAdminPage = location.pathname.startsWith("/admin");

  const handleLogout = async () => {
    try {
      await logoutAPI();
    } finally {
      doLogout();
      navigate("/login");
    }
  };

  // 관리자 네비게이션
  if (isAdminPage) {
    return (
      <Box
        position="sticky"
        top="0"
        zIndex="1000"
        bg="gray.900"
        color="white"
        borderBottom="1px solid"
        borderColor="gray.700"
        px={{ base: "4", md: "6" }}
        py="4"
      >
        <Flex justify="space-between" align="center" maxW="1200px" mx="auto">
          {location.pathname === "/admin" ? (
            // 관리자 메인 페이지
            <>
              <Text
                fontSize={{ base: "lg", md: "xl" }}
                fontWeight="bold"
                color="white"
                cursor="pointer"
                _hover={{ color: "gray.300" }}
                transition="color 0.2s"
              >
                관리자 대시보드
              </Text>
              <BaseButton
                onClick={handleLogout}
                color="gray.300"
                fontWeight="medium"
                _hover={{ bg: "gray.800", color: "white" }}
                w="auto"
                bg="transparent"
                border="none"
                boxShadow="none"
                _active={{ bg: "gray.700" }}
                _disabled={{ opacity: 1 }}
              >
                <LuLogOut style={{ marginRight: "8px" }} />
                로그아웃
              </BaseButton>
            </>
          ) : (
            // 관리자 하위 페이지 (크롤링 등)
            <>
              <HStack gap="4">
                <Link to="/admin" style={{ textDecoration: "none" }}>
                  <LuArrowLeft size="20px" color="white" />
                </Link>
                <Text
                  fontSize={{ base: "lg", md: "xl" }}
                  fontWeight="bold"
                  color="white"
                >
                  {location.pathname === "/admin/crawling"
                    ? "크롤링 사이트 관리"
                    : "관리자 페이지"}
                </Text>
              </HStack>
              <BaseButton
                onClick={handleLogout}
                color="gray.300"
                fontWeight="medium"
                _hover={{ bg: "gray.800", color: "white" }}
                w="auto"
                bg="transparent"
                border="none"
                boxShadow="none"
                _active={{ bg: "gray.700" }}
                _disabled={{ opacity: 1 }}
              >
                <LuLogOut style={{ marginRight: "8px" }} />
                로그아웃
              </BaseButton>
            </>
          )}
        </Flex>
      </Box>
    );
  }

  return (
    <Box
      position="sticky"
      top="0"
      zIndex="1000"
      bg="white"
      borderBottom="1px solid"
      borderColor="gray.200"
      px="pageX"
      py="4"
    >
      <Flex justify="space-between" align="center">
        {/* 왼쪽 섹션 - 제목 */}
        <Link to="/" style={{ textDecoration: "none" }}>
          <Text
            fontSize={{ base: "lg", md: "xl" }}
            fontWeight="bold"
            color="gray.800"
            cursor="pointer"
            _hover={{ color: "brand.500" }}
            transition="color 0.2s"
          >
            모아요
          </Text>
        </Link>

        {/* 중앙 섹션 - 메뉴 + 검색창 */}
        {/* {!isMobile && (
          <HStack gap="8">
            <HStack gap="6">
              <BaseButton
                color="gray.700"
                fontWeight="medium"
                _hover={{ bg: "gray.50" }}
                size="sm"
                w="auto"
                bg="transparent"
                border="none"
                boxShadow="none"
                _active={{ bg: "gray.100" }}
                _disabled={{ opacity: 1 }}
              >
                <FiVolume2 style={{ marginRight: "8px" }} />
                공지사항
              </BaseButton>
              <BaseButton
                color="gray.700"
                fontWeight="medium"
                _hover={{ bg: "gray.50" }}
                size="sm"
                w="auto"
                bg="transparent"
                border="none"
                boxShadow="none"
                _active={{ bg: "gray.100" }}
                _disabled={{ opacity: 1 }}
              >
                <FiCalendar style={{ marginRight: "8px" }} />
                축제
              </BaseButton>
            </HStack>
            {showSearch && (
              <InputGroup
                maxW="300px"
                startElement={<FiSearch color="gray.400" />}
              >
                <Input
                  placeholder="검색"
                  borderRadius="full"
                  borderColor="gray.300"
                  _focus={{
                    borderColor: "brand.500",
                    boxShadow: "0 0 0 1px var(--chakra-colors-brand-500)",
                  }}
                />
              </InputGroup>
            )}
          </HStack>
        )} */}

        {/* 오른쪽 섹션 - 위치 + 로그인 */}
        <HStack gap="4">
          {/* 위치 버튼 */}
          <BaseButton
            bg="gray.100"
            color="gray.700"
            borderRadius="full"
            fontWeight="medium"
            _hover={{ bg: "gray.200" }}
            size={{ base: "sm", md: "md" }}
            w="auto"
            border="none"
            boxShadow="none"
            _active={{ bg: "gray.300" }}
            _disabled={{ opacity: 1 }}
          >
            <FiMapPin style={{ marginRight: "8px" }} />
            봉명동
          </BaseButton>

          {/* 모바일에서는 햄버거 메뉴, 데스크톱에서는 로그인/프로필 메뉴 */}
          {isMobile ? (
            <>
              <IconButton
                variant="ghost"
                aria-label="메뉴"
                onClick={() => setIsDrawerOpen(true)}
              >
                <FiMenu />
              </IconButton>

              <Drawer.Root
                open={isDrawerOpen}
                onOpenChange={(details) => setIsDrawerOpen(details.open)}
              >
                <Drawer.Backdrop />
                <Drawer.Positioner>
                  <Drawer.Content>
                    <Drawer.Header>
                      <Text fontSize="lg" fontWeight="bold">
                        메뉴
                      </Text>
                    </Drawer.Header>
                    <Drawer.Body>
                      <Flex direction="column" gap="4">
                        {username ? (
                          <>
                            <BaseButton
                              onClick={() => {
                                navigate("/mypage");
                                setIsDrawerOpen(false);
                              }}
                              w="full"
                              bg="transparent"
                              border="none"
                              boxShadow="none"
                              _hover={{ bg: "gray.50" }}
                              justifyContent="flex-start"
                            >
                              마이페이지
                            </BaseButton>
                            <BaseButton
                              onClick={() => {
                                handleLogout();
                                setIsDrawerOpen(false);
                              }}
                              color="red.500"
                              w="full"
                              bg="transparent"
                              border="none"
                              boxShadow="none"
                              _hover={{ bg: "gray.50" }}
                              justifyContent="flex-start"
                            >
                              로그아웃
                            </BaseButton>
                          </>
                        ) : (
                          <BaseButton
                            onClick={() => {
                              navigate("/login");
                              setIsDrawerOpen(false);
                            }}
                            color="gray.700"
                            fontWeight="medium"
                            _hover={{ bg: "gray.50" }}
                            w="full"
                            bg="transparent"
                            border="none"
                            boxShadow="none"
                            _active={{ bg: "gray.100" }}
                            _disabled={{ opacity: 1 }}
                            justifyContent="flex-start"
                          >
                            로그인/회원가입
                          </BaseButton>
                        )}
                      </Flex>
                    </Drawer.Body>
                  </Drawer.Content>
                </Drawer.Positioner>
              </Drawer.Root>
            </>
          ) : username ? (
            <ProfileMenu
              username={username}
              onClickMyPage={() => navigate("/mypage")}
              onClickBookmark={() => navigate("/mypage/bookmark")}
              onClickKeyword={() => navigate("/mypage/keyword")}
              onLogout={handleLogout}
            />
          ) : (
            <BaseButton
              onClick={() => navigate("/login")}
              color="gray.700"
              fontWeight="medium"
              _hover={{ bg: "gray.50" }}
              w="auto"
              bg="transparent"
              border="none"
              boxShadow="none"
              _active={{ bg: "gray.100" }}
              _disabled={{ opacity: 1 }}
            >
              로그인/회원가입
            </BaseButton>
          )}
        </HStack>
      </Flex>
    </Box>
  );
};

export default NavBar;

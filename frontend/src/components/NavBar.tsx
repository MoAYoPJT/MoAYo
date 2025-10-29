import {
  Box,
  Flex,
  Text,
  HStack,
  Image,
  useBreakpointValue,
  Drawer,
  IconButton,
} from "@chakra-ui/react";
import { Link } from "react-router-dom";
import BaseButton from "./common/basebutton/BaseButton";
import { FiMapPin, FiMenu } from "react-icons/fi";
import { LuArrowLeft, LuLogOut } from "react-icons/lu";
import { useState } from "react";
import { useLocation, useNavigate } from "react-router-dom";

const NavBar = () => {
  const isMobile = useBreakpointValue({ base: true, md: false });
  const [isDrawerOpen, setIsDrawerOpen] = useState(false);
  const location = useLocation();
  const navigate = useNavigate();

  // 관리자 페이지에서는 NavBar를 숨김
  const isAdminPage = location.pathname.startsWith("/admin");

  const handleLogout = () => {
    // 로그아웃 로직 (인증 없이 간단히 처리)
    navigate("/");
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
        {/* 왼쪽 섹션 - 로고 */}
        <Link to="/" style={{ textDecoration: "none" }}>
          <HStack
            gap="2"
            cursor="pointer"
            _hover={{ opacity: 0.8 }}
            transition="opacity 0.2s"
          >
            <Image
              src="/logo.svg"
              alt="모아요 로고"
              h={{ base: "32px", md: "40px" }}
              objectFit="contain"
            />
            <Text
              fontSize={{ base: "lg", md: "xl" }}
              fontWeight="bold"
              color="gray.800"
            >
              모아요
            </Text>
          </HStack>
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

          {/* 모바일에서는 햄버거 메뉴, 데스크톱에서는 로그인 버튼 */}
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
                        {/* <BaseButton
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
                          <FiVolume2 style={{ marginRight: "8px" }} />
                          공지사항
                        </BaseButton>
                        <BaseButton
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
                          <FiCalendar style={{ marginRight: "8px" }} />
                          축제
                        </BaseButton>
                        <BaseButton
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
                          <FiSearch style={{ marginRight: "8px" }} />
                          검색
                        </BaseButton> */}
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
                      </Flex>
                    </Drawer.Body>
                  </Drawer.Content>
                </Drawer.Positioner>
              </Drawer.Root>
            </>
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

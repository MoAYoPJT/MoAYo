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
import { useState } from "react";
import { useLocation, useNavigate } from "react-router-dom";

const NavBar = () => {
  const isMobile = useBreakpointValue({ base: true, md: false });
  const [isDrawerOpen, setIsDrawerOpen] = useState(false);
  const location = useLocation();
  const navigate = useNavigate();

  // 관리자 페이지에서는 NavBar를 완전히 숨김 (AdminLayout에서 처리)
  const isAdminPage = location.pathname.startsWith("/admin");

  if (isAdminPage) {
    return null; // 어드민 페이지에서는 NavBar를 렌더링하지 않음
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

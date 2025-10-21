import {
  Box,
  Flex,
  Text,
  HStack,
  useBreakpointValue,
  Drawer,
  IconButton,
  Link,
} from "@chakra-ui/react";
import BaseButton from "./common/basebutton/BaseButton";
import { FiMapPin, FiMenu } from "react-icons/fi";
import { useState } from "react";

const NavBar = () => {
  const isMobile = useBreakpointValue({ base: true, md: false });
  const [isDrawerOpen, setIsDrawerOpen] = useState(false);

  return (
    <Box
      position="sticky"
      top="0"
      zIndex="1000"
      bg="white"
      borderBottom="1px solid"
      borderColor="gray.200"
      px={{ base: "4", md: "6" }}
      py="4"
    >
      <Flex justify="space-between" align="center" maxW="1200px" mx="auto">
        {/* 왼쪽 섹션 - 우리 소식 제목 */}
        <Link href="/" _hover={{ textDecoration: "none" }}>
          <Text
            fontSize={{ base: "lg", md: "xl" }}
            fontWeight="bold"
            color="gray.800"
            cursor="pointer"
            _hover={{ color: "brand.500" }}
            transition="color 0.2s"
          >
            우리 소식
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

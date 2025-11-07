import { Flex, Container, Box, VStack, Text, Link } from "@chakra-ui/react";
import { useNavigate } from "react-router-dom";
import type { ReactNode } from "react";

interface SignupLayoutProps {
  children: ReactNode;
}

const SignupLayout = ({ children }: SignupLayoutProps) => {
  const navigate = useNavigate();

  return (
    <Flex minH="100vh" bg="gray.50" align="center" justify="center" p={4}>
      <Container maxW="md">
        <Box
          bg="white"
          borderRadius="xl"
          boxShadow="0 20px 25px -5px rgba(0, 0, 0, 0.1), 0 10px 10px -5px rgba(0, 0, 0, 0.04)"
          p={8}
          w="full"
        >
          <VStack gap={8} align="stretch">
            {children}

            {/* 로그인 링크 */}
            <Text textAlign="center" textStyle="body-sm" color="gray.600">
              이미 계정이 있으신가요?{" "}
              <Link
                onClick={() => navigate("/login")}
                color="brand.500"
                _hover={{ textDecoration: "underline" }}
                cursor="pointer"
              >
                로그인
              </Link>
            </Text>
          </VStack>
        </Box>
      </Container>
    </Flex>
  );
};

export default SignupLayout;

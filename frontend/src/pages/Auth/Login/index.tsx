import { useState } from "react";
import { useNavigate } from "react-router-dom";
import {
  Box,
  VStack,
  HStack,
  Text,
  Link,
  Icon,
  Flex,
  Container,
  Checkbox,
} from "@chakra-ui/react";
import { LuArrowRight } from "react-icons/lu";
import BaseButton from "@/components/common/basebutton/BaseButton";
import TextInput from "@/components/common/input/TextInput";

const LoginPage = () => {
  const navigate = useNavigate();
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [rememberEmail, setRememberEmail] = useState(false);
  const [emailError, setEmailError] = useState("");

  const validateEmail = (email: string) => {
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return emailRegex.test(email);
  };

  const validatePassword = (password: string) => {
    return password.length >= 1; // 비밀번호가 입력되었는지만 확인
  };

  const handleEmailChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const value = e.target.value;
    setEmail(value);

    if (value && !validateEmail(value)) {
      setEmailError("올바른 이메일 형식을 입력해주세요");
    } else {
      setEmailError("");
    }
  };

  const handlePasswordChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const value = e.target.value;
    setPassword(value);
  };

  // 폼 유효성 검사
  const isFormValid = () => {
    return validateEmail(email) && validatePassword(password);
  };

  const handleLogin = () => {
    if (!validateEmail(email)) {
      setEmailError("올바른 이메일 형식을 입력해주세요");
      return;
    }

    console.log("로그인 시도:", { email, password, rememberEmail });
    // TODO: 실제 로그인 로직 구현
  };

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
            {/* 로고 및 제목 */}
            <VStack gap={3} align="center">
              <Box
                bg="brand.500"
                borderRadius="lg"
                p={3}
                display="flex"
                alignItems="center"
                justifyContent="center"
              >
                <Icon as={LuArrowRight} color="white" boxSize={6} />
              </Box>
              <VStack gap={1} align="center">
                <Text
                  textStyle="heading-lg"
                  color="gray.800"
                  textAlign="center"
                >
                  우리소식
                </Text>
                <Text textStyle="body-sm" color="gray.600" textAlign="center">
                  지역 소식을 한눈에
                </Text>
              </VStack>
            </VStack>

            {/* 입력 폼 */}
            <VStack gap={3} align="stretch">
              {/* 이메일 입력 */}
              <TextInput
                label="이메일"
                type="email"
                value={email}
                onChange={handleEmailChange}
                placeholder="your@email.com"
                errorText={emailError}
              />

              {/* 비밀번호 입력 */}
              <TextInput
                label="비밀번호"
                type="password"
                value={password}
                onChange={handlePasswordChange}
                placeholder="비밀번호를 입력하세요"
              />

              {/* 옵션 및 링크 */}
              <HStack justify="space-between" align="center">
                <Checkbox.Root
                  checked={rememberEmail}
                  onCheckedChange={(details) =>
                    setRememberEmail(details.checked === true)
                  }
                  colorPalette="brand"
                  size="sm"
                >
                  <Checkbox.HiddenInput />
                  <Checkbox.Control />
                  <Checkbox.Label>
                    <Text textStyle="body-sm" color="gray.600">
                      이메일 저장
                    </Text>
                  </Checkbox.Label>
                </Checkbox.Root>
                <Link
                  href="#"
                  color="brand.500"
                  textStyle="body-sm"
                  _hover={{ textDecoration: "underline" }}
                >
                  비밀번호 찾기
                </Link>
              </HStack>

              {/* 로그인 버튼 */}
              <BaseButton
                onClick={handleLogin}
                size="lg"
                disabled={!isFormValid()}
              >
                로그인
              </BaseButton>

              {/* 회원가입 링크 */}
              <Text textAlign="center" textStyle="body-sm" color="gray.600">
                계정이 없으신가요?{" "}
                <Link
                  onClick={() => navigate("/register")}
                  color="brand.500"
                  _hover={{ textDecoration: "underline" }}
                  cursor="pointer"
                >
                  회원가입
                </Link>
              </Text>
            </VStack>
          </VStack>
        </Box>
      </Container>
    </Flex>
  );
};

export default LoginPage;

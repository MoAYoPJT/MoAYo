import { Box, Heading, Image, Text, VStack } from '@chakra-ui/react';
import { useNavigate, useLocation } from 'react-router-dom';
import { useEffect } from 'react';
import BaseButton from '@/components/common/basebutton/BaseButton';
import checkCarrot from '@/assets/imgs/check-carrot.webp';
import { PAGE_PATHS } from '@/constants/api';

const SignupSuccessPage = () => {
  const navigate = useNavigate();
  const location = useLocation();
  
  // location.state에서 email 추출 (회원가입 완료 시에만 전달됨)
  const email = (location.state as { email?: string } | null)?.email;

  useEffect(() => {
  localStorage.removeItem('verified_email');
}, []);

  return (
    <Box
      display="flex"
      justifyContent="center"
      alignItems="center"
      minH="80vh"
      bg="white"
      px={4}
    >
      <VStack
        gap="6"
        p={{ base: 8, md: 12 }}
        maxW="480px"
        w="100%"
        textAlign="center"
      >
        <Image
          src={checkCarrot}
          alt="회원가입 완료 아이콘"
          w={20}
          h={20}
          objectFit="contain"
        />
        <Heading as="h3" size="lg">
          회원가입이 완료되었어요!
        </Heading>
        <VStack gap="2">
          {email ? (
            <Text fontSize="md" color="gray.600">
              {email} 주소로 가입이 완료되었습니다.
            </Text>
          ) : null}
          <Text fontSize="sm" color="gray.500">
            지금 바로 로그인하고 다양한 축제 소식을 만나보세요.
          </Text>
        </VStack>
        <BaseButton
          size="lg"
          w="100%"
          onClick={() => {
            // 회원가입 완료 후: 로그인 페이지로 이동
            navigate(PAGE_PATHS.LOGIN);
          }}
        >
          로그인하러 가기
        </BaseButton>
      </VStack>
    </Box>
  );
};

export default SignupSuccessPage;

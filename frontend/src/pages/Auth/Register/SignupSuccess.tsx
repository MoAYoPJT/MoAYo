import { Box, Heading, Image, Text, VStack } from '@chakra-ui/react';
import { useNavigate, useLocation } from 'react-router-dom';
import BaseButton from '@/components/common/basebutton/BaseButton';
import checkCarrot from '@/assets/imgs/check-carrot.gif';
import { PAGE_PATHS } from '@/constants/api';

const SignupSuccessPage = () => {
  const navigate = useNavigate();
  const location = useLocation();
  
  // URL query parameters 또는 location.state에서 email 추출
  const params = new URLSearchParams(location.search);
  const email = params.get('email') || (location.state as { email?: string } | null)?.email;
  
  // 페이지 타입 결정: 
  // 1. 이메일 인증 완료 페이지 (/email-verified): 백엔드의 리다이렉트로 도착
  // 2. 회원가입 완료 페이지 (/register/success): 프론트엔드에서 네비게이션
  const isEmailVerified = location.pathname === PAGE_PATHS.EMAIL_VERIFIED && email;
  
  // 로컬스토리지에 인증된 이메일 저장
  if (isEmailVerified && email) {
    localStorage.setItem('verified_email', email);
  }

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
          alt={isEmailVerified ? "이메일 인증 완료 아이콘" : "회원가입 완료 아이콘"}
          w={20}
          h={20}
          objectFit="contain"
        />
        <Heading as="h3" size="lg">
          {isEmailVerified ? '이메일 인증이 완료되었어요!' : '회원가입이 완료되었어요!'}
        </Heading>
        <VStack gap="2">
          {email ? (
            <Text fontSize="md" color="gray.600">
              {isEmailVerified 
                ? `${email} 주소의 인증이 완료되었습니다.`
                : `${email} 주소로 가입이 완료되었습니다.`
              }
            </Text>
          ) : null}
          <Text fontSize="sm" color="gray.500">
            {isEmailVerified 
              ? '이제 회원가입을 진행해주세요.'
              : '지금 바로 로그인하고 다양한 축제 소식을 만나보세요.'
            }
          </Text>
        </VStack>
        <BaseButton
          size="lg"
          w="100%"
          onClick={() => {
            if (isEmailVerified) {
              // 이메일 인증 완료 후: 회원가입 페이지로 이동
              navigate(PAGE_PATHS.REGISTER, { state: { email } });
            } else {
              // 회원가입 완료 후: 로그인 페이지로 이동
              navigate(PAGE_PATHS.LOGIN);
            }
          }}
        >
          {isEmailVerified ? '회원가입 페이지로 이동' : '로그인하러 가기'}
        </BaseButton>
      </VStack>
    </Box>
  );
};

export default SignupSuccessPage;

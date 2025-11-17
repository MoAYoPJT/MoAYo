import { useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { Flex, Container, Box, Heading, Text, Button } from '@chakra-ui/react';
import { FiCheckCircle } from 'react-icons/fi';

const ResetPasswordSuccess = () => {
  const navigate = useNavigate();

  useEffect(() => {
    // localStorage에서 password_reset_email 제거
    localStorage.removeItem('password_reset_email');
  }, []);

  const handleLoginClick = () => {
    navigate('/login');
  };

  return (
    <Flex minHeight="100vh" alignItems="center" justifyContent="center" bg="gray.50">
      <Container maxW="400px" centerContent>
        <Box textAlign="center" py={10} px={6}>
          {/* Success Icon */}
          <Flex justifyContent="center" mb={4}>
            <FiCheckCircle size={64} color="#48BB78" />
          </Flex>

          {/* Title */}
          <Heading as="h1" size="lg" mb={3} color="gray.800">
            비밀번호
            <br />
            재설정 완료
          </Heading>

          {/* Message */}
          <Text color="gray.600" mb={8} fontSize="sm">
            새로운 비밀번호로 계정이 업데이트되었습니다.
            <br />
            로그인 페이지로 이동하여 로그인해주세요.
          </Text>

          {/* Button */}
          <Button
            width="100%"
            height="48px"
            bg="brand.600"
            color="white"
            fontSize="sm"
            fontWeight="600"
            borderRadius="8px"
            _hover={{ bg: 'brand.700' }}
            onClick={handleLoginClick}
          >
            로그인 하러가기
          </Button>
        </Box>
      </Container>
    </Flex>
  );
};

export default ResetPasswordSuccess;

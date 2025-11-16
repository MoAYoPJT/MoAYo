import { useState, useEffect } from 'react';
import { useNavigate } from 'react-router-dom';
import { VStack, Box, Container, Flex, Heading, Icon } from '@chakra-ui/react';
import BaseButton from '@/components/common/basebutton/BaseButton';
import TextInput from '@/components/common/input/TextInput';
import { checkEmail, sendPasswordResetEmail } from '@/api/register';
import Modal from '@/components/common/modal/Modal';
import { FiUser } from 'react-icons/fi';

const ResetPasswordPage = () => {
  const navigate = useNavigate();
  const [email, setEmail] = useState('');
  const [newPassword, setNewPassword] = useState('');
  const [confirmPassword, setConfirmPassword] = useState('');
  const [emailError, setEmailError] = useState('');
  const [passwordError, setPasswordError] = useState('');
  const [confirmPasswordError, setConfirmPasswordError] = useState('');
  const [isEmailVerified, setIsEmailVerified] = useState(false);
  const [isEmailVerifying, setIsEmailVerifying] = useState(false);
  const [isEmailVerificationModalOpen, setIsEmailVerificationModalOpen] = useState(false);
  const [emailWaitingForVerification, setEmailWaitingForVerification] = useState<string | null>(null);

  useEffect(() => {
    const passwordResetEmail = localStorage.getItem('password_reset_email');
    if (passwordResetEmail) {
      setEmail(passwordResetEmail);
      setIsEmailVerified(true);
    }
  }, []);

  useEffect(() => {
    if (!emailWaitingForVerification) {
      return;
    }

    console.log('SSE 연결 시작:', emailWaitingForVerification);

    const eventSource = new EventSource(
      `${import.meta.env.VITE_BASE_URL}/api/auth/password/reset-sse/${encodeURIComponent(emailWaitingForVerification)}`
    );

    eventSource.onmessage = (event) => {
      try {
        const data = JSON.parse(event.data);
        console.log('SSE 메시지 수신:', data);
        
        if (data.type === 'password_reset_ready') {
          console.log('비밀번호 재설정 준비 완료:', emailWaitingForVerification);
          setIsEmailVerified(true);
          setEmailWaitingForVerification(null);
          setIsEmailVerificationModalOpen(false);
          localStorage.setItem('password_reset_email', emailWaitingForVerification);
          eventSource.close();
        }
      } catch (error) {
        console.error('SSE 메시지 파싱 오류:', error, event.data);
      }
    };

    eventSource.onerror = (error) => {
      console.error('SSE 연결 오류:', error);
      eventSource.close();
    };

    return () => {
      console.log('SSE 연결 종료');
      eventSource.close();
    };
  }, [emailWaitingForVerification]);

  const validateEmail = (email: string) => {
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    return emailRegex.test(email);
  };

  const validatePassword = (password: string) => {
    if (password.length < 8) return false;

    const hasNumber = /\d/.test(password);
    const hasLetter = /[a-zA-Z]/.test(password);
    const hasSpecialChar = /[!@#$%^&*(),.?":{}|<>]/.test(password);

    return hasNumber && hasLetter && hasSpecialChar;
  };

  const handleEmailChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const value = e.target.value;
    setEmail(value);

    if (isEmailVerified) {
      setIsEmailVerified(false);
      localStorage.removeItem('password_reset_email');
    }

    if (value && !validateEmail(value)) {
      setEmailError('올바른 이메일 형식이 아닙니다');
    } else {
      setEmailError('');
    }
  };

  const handlePasswordChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const value = e.target.value;
    setNewPassword(value);

    if (value && !validatePassword(value)) {
      setPasswordError(
        '비밀번호는 8자 이상, 숫자, 문자, 특수문자를 포함해야 합니다'
      );
    } else {
      setPasswordError('');
    }

    if (confirmPassword && value !== confirmPassword) {
      setConfirmPasswordError('비밀번호가 일치하지 않습니다');
    } else {
      setConfirmPasswordError('');
    }
  };

  const handleConfirmPasswordChange = (
    e: React.ChangeEvent<HTMLInputElement>
  ) => {
    const value = e.target.value;
    setConfirmPassword(value);

    if (value && newPassword && value !== newPassword) {
      setConfirmPasswordError('비밀번호가 일치하지 않습니다');
    } else {
      setConfirmPasswordError('');
    }
  };

  const handleEmailVerificationClick = async () => {
    if (!email.trim()) {
      setEmailError('이메일을 입력해주세요');
      return;
    }

    if (!validateEmail(email)) {
      setEmailError('올바른 이메일 형식이 아닙니다');
      return;
    }

    try {
      setIsEmailVerifying(true);
      setEmailError('');
      
      const emailCheckResult = await checkEmail(email);
      if (emailCheckResult.available) {
        setEmailError('가입되지 않은 이메일입니다');
        setIsEmailVerifying(false);
        return;
      }
      
      await sendPasswordResetEmail(email);
      
      setIsEmailVerificationModalOpen(true);
      setEmailWaitingForVerification(email);
    } catch (error) {
      console.error('이메일 인증 전송 실패', error);
      setEmailError('이메일 전송 중 오류가 발생했습니다. 다시 시도해주세요.');
    } finally {
      setIsEmailVerifying(false);
    }
  };

  const isFormValid = () => {
    return (
      validateEmail(email) &&
      isEmailVerified &&
      validatePassword(newPassword) &&
      newPassword === confirmPassword
    );
  };

  const handleSubmit = async () => {
    if (!isFormValid()) {
      return;
    }

    try {
      const response = await fetch(`${import.meta.env.VITE_BASE_URL}/api/auth/password/reset/${email}`, {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          new_password: newPassword,
          confirm_password: confirmPassword,
        }),
      });

      if (!response.ok) {
        const error = await response.json();
        throw new Error(error.detail || '비밀번호 재설정 실패');
      }

      navigate('/reset-password/success');
    } catch (error) {
      console.error('비밀번호 재설정 실패:', error);
      alert('비밀번호 재설정에 실패했습니다. 다시 시도해주세요.');
    }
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
            <VStack gap={2} align="center">
              <Box
                w={12}
                h={12}
                borderRadius="lg"
                bg="brand.500"
                display="flex"
                alignItems="center"
                justifyContent="center"
              >
                <Icon as={FiUser} boxSize={6} color="white" />
              </Box>
              <Heading as="h2" size="lg" color="gray.800">
                비밀번호 재설정
              </Heading>
            </VStack>

            <VStack gap={4} align="stretch">
              <TextInput
                label="이메일"
                type="email"
                value={email}
                onChange={handleEmailChange}
                placeholder="이메일을 입력하세요"
                errorText={emailError}
                required
                readOnly={isEmailVerified}
                showEmailVerification={true}
                onEmailVerification={handleEmailVerificationClick}
                emailVerificationDisabled={!email.trim() || !validateEmail(email) || isEmailVerifying || isEmailVerified}
                emailVerificationLoading={isEmailVerifying}
                emailVerificationText={isEmailVerified ? '인증완료' : '메일인증'}
                emailVerificationColorPalette="brand"
              />

              <TextInput
                label="새 비밀번호"
                type="password"
                value={newPassword}
                onChange={handlePasswordChange}
                placeholder="비밀번호를 입력하세요"
                errorText={passwordError}
                required
                disabled={!isEmailVerified}
              />

              <TextInput
                label="새 비밀번호 확인"
                type="password"
                value={confirmPassword}
                onChange={handleConfirmPasswordChange}
                placeholder="비밀번호를 다시 입력하세요"
                errorText={confirmPasswordError}
                required
                disabled={!isEmailVerified}
              />
            </VStack>

            <BaseButton 
              onClick={handleSubmit} 
              disabled={!isFormValid()}
              size="lg"
              w="100%"
            >
              완료
            </BaseButton>

            <Modal
              open={isEmailVerificationModalOpen}
              onOpenChange={(details) => {
                if (!details.open) {
                  setIsEmailVerificationModalOpen(false);
                }
              }}
              title="이메일 인증"
              size="sm"
              confirmText="확인"
              onConfirm={() => setIsEmailVerificationModalOpen(false)}
            >
              <Box textAlign="center" py={4}>
                <p style={{ whiteSpace: 'pre-line', lineHeight: '1.6' }}>
                  비밀번호 재설정 링크가 발송되었습니다.
                  <br />
                  메일함을 확인해주세요.
                </p>
              </Box>
            </Modal>
          </VStack>
        </Box>
      </Container>
    </Flex>
  );
};

export default ResetPasswordPage;

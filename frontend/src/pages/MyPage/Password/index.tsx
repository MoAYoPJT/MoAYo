import { useState } from 'react';
import {
  Box,
  Flex,
  Text,
  Input,
  VStack,
  IconButton,
  InputGroup,
  Separator,
} from '@chakra-ui/react';
import { LuEye, LuEyeOff } from 'react-icons/lu';
import MyPageSidebar from '@/components/features/mypage/MyPageSidebar';
import BaseButton from '@/components/common/basebutton/BaseButton';
import { changePassword, type ChangePasswordPayload } from '@/api/users';
import { login } from '@/api/login';
import { useAuthStore } from '@/stores/authStore';
import { toaster } from '@/components/ui/toaster';

const PasswordPage = () => {
  const [step, setStep] = useState<'verify' | 'change'>('verify');
  const [oldPassword, setOldPassword] = useState('');
  const [newPassword, setNewPassword] = useState('');
  const [confirmPassword, setConfirmPassword] = useState('');
  const [showOldPassword, setShowOldPassword] = useState(false);
  const [showNewPassword, setShowNewPassword] = useState(false);
  const [showConfirmPassword, setShowConfirmPassword] = useState(false);
  const [isLoading, setIsLoading] = useState(false);

  const user = useAuthStore((state) => state.user);

  // 현재 비밀번호 확인 단계
  const handleVerifyPassword = async () => {
    if (!oldPassword) {
      toaster.create({
        title: '입력 오류',
        description: '현재 비밀번호를 입력해주세요.',
        type: 'error',
        meta: { closable: true },
      });
      return;
    }

    if (!user?.email) {
      toaster.create({
        title: '오류',
        description: '사용자 정보를 가져올 수 없습니다.',
        type: 'error',
        meta: { closable: true },
      });
      return;
    }

    try {
      setIsLoading(true);
      // 로그인 API를 사용하여 현재 비밀번호 확인
      // 실제 로그인은 수행하지 않고 비밀번호 검증만 수행
      await login({
        email: user.email,
        password: oldPassword,
      });

      // 비밀번호가 맞으면 다음 단계로 이동
      setStep('change');
      toaster.create({
        title: '비밀번호 확인 완료',
        description: '새 비밀번호를 입력해주세요.',
        type: 'success',
        meta: { closable: true },
      });
    } catch (error: unknown) {
      console.error('비밀번호 확인 실패:', error);
      const errorMessage =
        (error &&
          typeof error === 'object' &&
          'response' in error &&
          error.response &&
          typeof error.response === 'object' &&
          'data' in error.response &&
          error.response.data &&
          typeof error.response.data === 'object' &&
          'detail' in error.response.data &&
          typeof error.response.data.detail === 'string' &&
          error.response.data.detail) ||
        '현재 비밀번호가 일치하지 않습니다.';
      toaster.create({
        title: '비밀번호 확인 실패',
        description: errorMessage,
        type: 'error',
        meta: { closable: true },
      });
    } finally {
      setIsLoading(false);
    }
  };

  // 새 비밀번호 변경 단계
  const handleChangePassword = async () => {
    // 유효성 검사
    if (!newPassword || !confirmPassword) {
      toaster.create({
        title: '입력 오류',
        description: '모든 필드를 입력해주세요.',
        type: 'error',
        meta: { closable: true },
      });
      return;
    }

    if (newPassword !== confirmPassword) {
      toaster.create({
        title: '비밀번호 불일치',
        description: '새 비밀번호와 재입력 비밀번호가 일치하지 않습니다.',
        type: 'error',
        meta: { closable: true },
      });
      return;
    }

    if (oldPassword === newPassword) {
      toaster.create({
        title: '비밀번호 오류',
        description: '새 비밀번호는 현재 비밀번호와 달라야 합니다.',
        type: 'error',
        meta: { closable: true },
      });
      return;
    }

    // 비밀번호 복잡도 검사 (영문, 숫자, 특수문자 조합)
    const passwordRegex = /^(?=.*[a-zA-Z])(?=.*[0-9])(?=.*[!@#$%^&*])/;
    if (!passwordRegex.test(newPassword)) {
      toaster.create({
        title: '비밀번호 형식 오류',
        description:
          '비밀번호는 영문, 숫자, 특수문자를 조합하여 8자 이상이어야 합니다.',
        type: 'error',
        meta: { closable: true },
      });
      return;
    }

    if (newPassword.length < 8) {
      toaster.create({
        title: '비밀번호 길이 오류',
        description: '비밀번호는 최소 8자 이상이어야 합니다.',
        type: 'error',
        meta: { closable: true },
      });
      return;
    }

    try {
      setIsLoading(true);
      const payload: ChangePasswordPayload = {
        old_password: oldPassword,
        new_password: newPassword,
        confirm_password: confirmPassword,
      };

      await changePassword(payload);

      // 성공 시 폼 초기화 및 첫 단계로 돌아가기
      setOldPassword('');
      setNewPassword('');
      setConfirmPassword('');
      setStep('verify');

      toaster.create({
        title: '비밀번호 변경 완료',
        description: '비밀번호가 성공적으로 변경되었습니다.',
        type: 'success',
        meta: { closable: true },
      });
    } catch (error: unknown) {
      console.error('비밀번호 변경 실패:', error);
      const errorMessage =
        (error &&
          typeof error === 'object' &&
          'response' in error &&
          error.response &&
          typeof error.response === 'object' &&
          'data' in error.response &&
          error.response.data &&
          typeof error.response.data === 'object' &&
          'detail' in error.response.data &&
          typeof error.response.data.detail === 'string' &&
          error.response.data.detail) ||
        '비밀번호 변경에 실패했습니다. 다시 시도해주세요.';
      toaster.create({
        title: '비밀번호 변경 실패',
        description: errorMessage,
        type: 'error',
        meta: { closable: true },
      });
    } finally {
      setIsLoading(false);
    }
  };

  return (
    <Flex minH="100vh" bg="white">
      {/* Sidebar */}
      <MyPageSidebar />

      {/* Main Content */}
      <Box flex={1} py={8} px={12} bg="white">
        <Box maxW="960px" mx="auto">
          <Text fontSize="2xl" fontWeight="bold" mb={2}>
            비밀번호 재설정
          </Text>
          <Separator mt={2} mb={8} borderColor="gray.400" borderWidth="1px" />
          {step === 'verify' ? (
            <>
              <Text fontSize="lg" fontWeight="medium" mb={1} color="gray.600">
                현재 비밀번호
              </Text>
              <Text fontSize="sm" color="gray.600" mb={3}>
                현재 비밀번호를 확인한 후 새 비밀번호로 변경할 수 있습니다.
              </Text>

              <VStack align="stretch" gap={6} maxW="400px">
                {/* 현재 비밀번호 입력 */}
                <Box>
                  <InputGroup
                    endElement={
                      <IconButton
                        tabIndex={-1}
                        me="-2"
                        aspectRatio="square"
                        size="sm"
                        variant="ghost"
                        height="calc(100% - 4px)"
                        aria-label="현재 비밀번호 표시/숨김"
                        bg="transparent"
                        color="gray.500"
                        _hover={{ bg: 'transparent', color: 'gray.600' }}
                        _active={{ bg: 'transparent' }}
                        _focus={{ bg: 'transparent' }}
                        onPointerDown={(e) => {
                          if (e.button !== 0) return;
                          e.preventDefault();
                          setShowOldPassword(!showOldPassword);
                        }}
                      >
                        {showOldPassword ? <LuEyeOff /> : <LuEye />}
                      </IconButton>
                    }
                    w="full"
                  >
                    <Input
                      type={showOldPassword ? 'text' : 'password'}
                      value={oldPassword}
                      onChange={(e) => setOldPassword(e.target.value)}
                      placeholder="비밀번호를 입력해주세요"
                      bg="white"
                      borderColor="gray.300"
                      _hover={{ borderColor: 'gray.400' }}
                      _focus={{
                        borderColor: 'blue.500',
                        boxShadow: '0 0 0 1px #3182ce',
                      }}
                      onKeyDown={(e) => {
                        if (e.key === 'Enter' && !isLoading) {
                          handleVerifyPassword();
                        }
                      }}
                    />
                  </InputGroup>
                </Box>

                {/* 확인 버튼 */}
                <Box mt={4}>
                  <BaseButton
                    size="lg"
                    w="100%"
                    disabled={isLoading}
                    onClick={handleVerifyPassword}
                  >
                    확인
                  </BaseButton>
                </Box>
              </VStack>
            </>
          ) : (
            <>
              <Text fontSize="lg" fontWeight="medium" mb={1} color="gray.600">
                새로운 비밀번호
              </Text>
              <Text fontSize="sm" color="gray.600" mb={4}>
                영문, 숫자, 특수문자를 조합하여 안전한 비밀번호를 만들어주세요.
              </Text>

              <VStack align="stretch" gap={6} maxW="400px">
                {/* 새 비밀번호 입력 */}
                <Box>
                  <Text
                    fontSize="sm"
                    fontWeight="medium"
                    mb={2}
                    color="gray.700"
                  >
                    새 비밀번호
                  </Text>
                  <InputGroup
                    endElement={
                      <IconButton
                        tabIndex={-1}
                        me="-2"
                        aspectRatio="square"
                        size="sm"
                        variant="ghost"
                        height="calc(100% - 4px)"
                        aria-label="새 비밀번호 표시/숨김"
                        bg="transparent"
                        color="gray.500"
                        _hover={{ bg: 'transparent', color: 'gray.600' }}
                        _active={{ bg: 'transparent' }}
                        _focus={{ bg: 'transparent' }}
                        onPointerDown={(e) => {
                          if (e.button !== 0) return;
                          e.preventDefault();
                          setShowNewPassword(!showNewPassword);
                        }}
                      >
                        {showNewPassword ? <LuEyeOff /> : <LuEye />}
                      </IconButton>
                    }
                    w="full"
                  >
                    <Input
                      type={showNewPassword ? 'text' : 'password'}
                      value={newPassword}
                      onChange={(e) => setNewPassword(e.target.value)}
                      placeholder="비밀번호를 입력해주세요"
                      bg="white"
                      borderColor="gray.300"
                      _hover={{ borderColor: 'gray.400' }}
                      _focus={{
                        borderColor: 'blue.500',
                        boxShadow: '0 0 0 1px #3182ce',
                      }}
                    />
                  </InputGroup>
                </Box>

                {/* 비밀번호 재입력 */}
                <Box>
                  <Text
                    fontSize="sm"
                    fontWeight="medium"
                    mb={2}
                    color="gray.700"
                  >
                    비밀번호 재입력
                  </Text>
                  <InputGroup
                    endElement={
                      <IconButton
                        tabIndex={-1}
                        me="-2"
                        aspectRatio="square"
                        size="sm"
                        variant="ghost"
                        height="calc(100% - 4px)"
                        aria-label="비밀번호 재입력 표시/숨김"
                        bg="transparent"
                        color="gray.500"
                        _hover={{ bg: 'transparent', color: 'gray.600' }}
                        _active={{ bg: 'transparent' }}
                        _focus={{ bg: 'transparent' }}
                        onPointerDown={(e) => {
                          if (e.button !== 0) return;
                          e.preventDefault();
                          setShowConfirmPassword(!showConfirmPassword);
                        }}
                      >
                        {showConfirmPassword ? <LuEyeOff /> : <LuEye />}
                      </IconButton>
                    }
                    w="full"
                  >
                    <Input
                      type={showConfirmPassword ? 'text' : 'password'}
                      value={confirmPassword}
                      onChange={(e) => setConfirmPassword(e.target.value)}
                      placeholder="비밀번호를 재입력해주세요"
                      bg="white"
                      borderColor="gray.300"
                      _hover={{ borderColor: 'gray.400' }}
                      _focus={{
                        borderColor: 'blue.500',
                        boxShadow: '0 0 0 1px #3182ce',
                      }}
                      onKeyDown={(e) => {
                        if (e.key === 'Enter' && !isLoading) {
                          handleChangePassword();
                        }
                      }}
                    />
                  </InputGroup>
                </Box>

                {/* 확인 버튼 */}
                <Box mt={4}>
                  <BaseButton
                    size="lg"
                    w="100%"
                    disabled={isLoading}
                    onClick={handleChangePassword}
                  >
                    확인
                  </BaseButton>
                </Box>
              </VStack>
            </>
          )}
        </Box>
      </Box>
    </Flex>
  );
};

export default PasswordPage;

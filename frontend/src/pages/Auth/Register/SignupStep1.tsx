import { useState } from 'react';
import { VStack } from '@chakra-ui/react';
import BaseButton from '@/components/common/basebutton/BaseButton';
import TextInput from '@/components/common/input/TextInput';
import SignupHeader from '@/components/features/signup/SignupHeader';
import SignupLayout from '@/components/features/signup/SignupLayout';
import { checkUsername } from '@/api/register';

interface SignupStep1Props {
  onNext: (data: {
    email: string;
    password: string;
    username: string;
    isNicknameChecked: boolean;
  }) => void;
  initialData?: {
    email: string;
    password: string;
    username: string;
    isNicknameChecked: boolean;
  };
}

const SignupStep1 = ({ onNext, initialData }: SignupStep1Props) => {
  const [email, setEmail] = useState(initialData?.email ?? '');
  const [password, setPassword] = useState(initialData?.password ?? '');
  const [confirmPassword, setConfirmPassword] = useState(
    initialData?.password ?? ''
  );
  const [nickname, setNickname] = useState(initialData?.username ?? '');
  const [emailError, setEmailError] = useState('');
  const [passwordError, setPasswordError] = useState('');
  const [confirmPasswordError, setConfirmPasswordError] = useState('');
  const [nicknameError, setNicknameError] = useState('');
  const [isNicknameChecked, setIsNicknameChecked] = useState(
    initialData?.isNicknameChecked ?? false
  );
  const [isCheckingNickname, setIsCheckingNickname] = useState(false);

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

    if (value && !validateEmail(value)) {
      setEmailError('올바른 이메일 형식이 아닙니다');
    } else {
      setEmailError('');
    }
  };

  const handlePasswordChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const value = e.target.value;
    setPassword(value);

    if (value && !validatePassword(value)) {
      setPasswordError(
        '비밀번호는 8자 이상, 숫자, 문자, 특수문자를 포함해야 합니다'
      );
    } else {
      setPasswordError('');
    }

    // 비밀번호 확인도 다시 검증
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

    if (value && password && value !== password) {
      setConfirmPasswordError('비밀번호가 일치하지 않습니다');
    } else {
      setConfirmPasswordError('');
    }
  };

  const handleNicknameChange = (e: React.ChangeEvent<HTMLInputElement>) => {
    const value = e.target.value;
    setNickname(value);
    setNicknameError('');
    setIsNicknameChecked(false); // 닉네임 변경 시 중복확인 초기화
  };

  const handleNicknameCheck = async () => {
    if (!nickname.trim()) {
      setNicknameError('닉네임을 입력해주세요');
      return;
    }

    try {
      setNicknameError('');
      setIsCheckingNickname(true);

      const { available } = await checkUsername(nickname.trim());

      if (available) {
        setIsNicknameChecked(true);
      } else {
        setNicknameError('이미 사용 중인 닉네임입니다');
        setIsNicknameChecked(false);
      }
    } catch (error) {
      console.error('닉네임 중복 확인 실패', error);
      setNicknameError(
        '닉네임 확인 중 오류가 발생했습니다. 다시 시도해주세요.'
      );
      setIsNicknameChecked(false);
    } finally {
      setIsCheckingNickname(false);
    }
  };

  const isFormValid = () => {
    return (
      validateEmail(email) &&
      validatePassword(password) &&
      password === confirmPassword &&
      nickname.trim() &&
      isNicknameChecked
    );
  };

  const handleNext = () => {
    console.log('Step1 데이터 전달:', { email, password, username: nickname });
    // ✅ 데이터를 부모에 전달
    onNext({
      email,
      password,
      username: nickname,
      isNicknameChecked,
    });
  };

  return (
    <SignupLayout>
      <SignupHeader currentStep={1} />

      {/* 입력 폼 */}
      <VStack gap={4} align="stretch">
        {/* 이메일 입력 */}
        <TextInput
          label="이메일"
          type="email"
          value={email}
          onChange={handleEmailChange}
          placeholder="이메일을 입력하세요"
          errorText={emailError}
          required
        />

        {/* 비밀번호 입력 */}
        <TextInput
          label="비밀번호"
          type="password"
          value={password}
          onChange={handlePasswordChange}
          placeholder="비밀번호를 입력하세요"
          errorText={passwordError}
          required
        />

        {/* 비밀번호 확인 */}
        <TextInput
          label="비밀번호 확인"
          type="password"
          value={confirmPassword}
          onChange={handleConfirmPasswordChange}
          placeholder="비밀번호를 다시 입력하세요"
          errorText={confirmPasswordError}
          required
        />

        {/* 닉네임 입력 */}
        <TextInput
          label="닉네임"
          value={nickname}
          onChange={handleNicknameChange}
          placeholder="닉네임을 입력하세요"
          errorText={nicknameError}
          successText={
            isNicknameChecked ? '사용 가능한 닉네임입니다' : undefined
          }
          required
          showDuplicateCheck={true}
          onDuplicateCheck={handleNicknameCheck}
          duplicateCheckDisabled={!nickname.trim() || isCheckingNickname}
        />
      </VStack>

      {/* 다음 버튼 */}
      <BaseButton onClick={handleNext} disabled={!isFormValid()}>
        다음 →
      </BaseButton>
    </SignupLayout>
  );
};

export default SignupStep1;

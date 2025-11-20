import { useState, useEffect } from 'react';
import { VStack, Box } from '@chakra-ui/react';
import BaseButton from '@/components/common/basebutton/BaseButton';
import TextInput from '@/components/common/input/TextInput';
import SignupHeader from '@/components/features/signup/SignupHeader';
import SignupLayout from '@/components/features/signup/SignupLayout';
import { checkUsername, checkEmail, sendEmailVerificationCode } from '@/api/register';
import Modal from '@/components/common/modal/Modal';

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
  // 로컬스토리지에서 인증된 이메일 확인
  const [email, setEmail] = useState(() => {
    if (initialData?.email) return initialData.email;
    const verifiedEmail = localStorage.getItem('verified_email');
    return verifiedEmail || '';
  });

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
  
  // 이메일 인증 관련 상태
  const [isEmailVerificationModalOpen, setIsEmailVerificationModalOpen] = useState(false);
  const [isEmailVerifying, setIsEmailVerifying] = useState(false);
  const [isEmailVerified, setIsEmailVerified] = useState(false);
  const [emailWaitingForVerification, setEmailWaitingForVerification] = useState<string | null>(null);

  // 컴포넌트 마운트 시 로컬스토리지에서 이메일 로드 (인증 상태는 로드하지 않음)
  useEffect(() => {
    const verifiedEmail = localStorage.getItem('verified_email');
    if (verifiedEmail) {
      setEmail(verifiedEmail);
      setIsEmailVerified(true);  // 로컬스토리지에 있으면 이미 인증됨
    }
  }, []);

  // SSE를 통해 이메일 인증 완료 신호 받기 (모달과 독립적으로 작동)
  useEffect(() => {
    // 인증 대기 중인 이메일이 없으면 SSE 연결하지 않기
    if (!emailWaitingForVerification) {
      return;
    }

    console.log('SSE 연결 시작:', emailWaitingForVerification);

    // SSE 연결 설정
    const eventSource = new EventSource(
      `${import.meta.env.VITE_BASE_URL}/api/auth/email/verify-sse/${encodeURIComponent(emailWaitingForVerification)}`
    );

    // message 이벤트로 data: 형식의 메시지 받기
    eventSource.onmessage = (event) => {
      try {
        const data = JSON.parse(event.data);
        console.log('SSE 메시지 수신:', data);
        
        if (data.type === 'email_verified') {
          console.log('이메일 인증 완료 신호 수신:', emailWaitingForVerification);
          setIsEmailVerified(true);
          setEmailWaitingForVerification(null);  // 인증 대기 상태 해제
          setIsEmailVerificationModalOpen(false);  // 모달 닫기
          localStorage.setItem('verified_email', emailWaitingForVerification);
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

    // 컴포넌트 언마운트 시 SSE 연결 종료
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
    
    // 이메일 변경 시 인증 상태 초기화
    if (isEmailVerified) {
      setIsEmailVerified(false);
      localStorage.removeItem('verified_email');
    }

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
    setIsNicknameChecked(false);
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

  // 이메일 인증 버튼 클릭 핸들러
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
      
      // 1단계: 이메일 중복 확인
      const emailCheckResult = await checkEmail(email);
      if (!emailCheckResult.available) {
        setEmailError('이미 가입된 이메일입니다');
        setIsEmailVerifying(false);
        return;
      }
      
      // 2단계: 이메일 인증 코드 전송
      await sendEmailVerificationCode(email);
      
      // 모달 표시 + SSE 대기 상태 시작 (독립적으로 작동)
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
      validatePassword(password) &&
      password === confirmPassword &&
      nickname.trim() &&
      isNicknameChecked
    );
  };

  const handleNext = () => {
    console.log('Step1 데이터 전달:', { email, password, username: nickname });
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

      <VStack gap={4} align="stretch">
        {/* 이메일 입력 - 인증 버튼 포함 */}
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
          label="비밀번호"
          type="password"
          value={password}
          onChange={handlePasswordChange}
          placeholder="비밀번호를 입력하세요"
          errorText={passwordError}
          required
        />

        <TextInput
          label="비밀번호 확인"
          type="password"
          value={confirmPassword}
          onChange={handleConfirmPasswordChange}
          placeholder="비밀번호를 다시 입력하세요"
          errorText={confirmPasswordError}
          required
        />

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

      <BaseButton onClick={handleNext} disabled={!isFormValid()}>
        다음 →
      </BaseButton>

      {/* 이메일 인증 모달 */}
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
            인증 메일이 발송되었습니다.
            <br />
            메일함을 확인해주세요.
          </p>
        </Box>
      </Modal>
    </SignupLayout>
  );
};

export default SignupStep1;

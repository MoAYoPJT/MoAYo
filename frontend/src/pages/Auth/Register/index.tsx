import { useState } from 'react';
import { useNavigate } from 'react-router-dom';
import SignupStep1 from './SignupStep1';
import SignupStep2 from './SignupStep2';
import SignupStep3 from './SignupStep3';
import { registerUser } from '@/api/register';
import { formatRegionForAPI } from '@/utils/region';

interface FormData {
  // Step 1
  email: string;
  password: string;
  username: string;
  isNicknameChecked: boolean;
  // Step 2
  bio: string;
  emailAlarm: boolean;
  profileImageFile: File | null;
  profileImagePreview: string | null;
  // Step 3
  province: string[];
  district: string[];
}

const SignupPage = () => {
  const navigate = useNavigate();
  const [currentStep, setCurrentStep] = useState(1);
  const [isLoading, setIsLoading] = useState(false);
  const [formData, setFormData] = useState<FormData>({
    email: '',
    password: '',
    username: '',
    bio: '',
    emailAlarm: true,
    profileImageFile: null,
    profileImagePreview: null,
    province: [],
    district: [],
    isNicknameChecked: false,
  });

  // Step 1에서 데이터 받아서 업데이트
  const handleStep1Data = (data: {
    email: string;
    password: string;
    username: string;
    isNicknameChecked: boolean;
  }) => {
    setFormData((prev) => ({
      ...prev,
      email: data.email,
      password: data.password,
      username: data.username,
      isNicknameChecked: data.isNicknameChecked,
    }));
    setCurrentStep(2);
  };

  // Step 2에서 데이터 받아서 업데이트
  const handleStep2Data = (data: {
    bio: string;
    emailAlarm: boolean;
    profileImageFile: File | null;
    profileImagePreview: string | null;
  }) => {
    setFormData((prev) => ({
      ...prev,
      bio: data.bio,
      emailAlarm: data.emailAlarm,
      profileImageFile: data.profileImageFile,
      profileImagePreview: data.profileImagePreview,
    }));
    setCurrentStep(3);
  };

  // Step 3에서 최종 제출
  const handleStep3Complete = async (data: {
    province: string[];
    district: string[];
  }) => {
    try {
      setIsLoading(true);

      // 최종 데이터 완성
      const finalData = {
        ...formData,
        province: data.province,
        district: data.district,
      };

      console.log('회원가입 최종 데이터:', finalData);

      // ✅ FormData로 변환하여 회원가입 API 호출
      const formDataToSend = new FormData();
      formDataToSend.append('username', finalData.username);
      formDataToSend.append('email', finalData.email);
      formDataToSend.append('password', finalData.password);
      formDataToSend.append('confirmPassword', finalData.password);
      formDataToSend.append('email_opt_in', String(finalData.emailAlarm));
      formDataToSend.append('bio', finalData.bio || '');
      formDataToSend.append(
        'location',
        formatRegionForAPI(finalData.province, finalData.district)
      );

      // 프로필 이미지가 있으면 추가
      if (finalData.profileImageFile) {
        formDataToSend.append('profile_image', finalData.profileImageFile);
        console.log('프로필 이미지 FormData에 추가:', {
          filename: finalData.profileImageFile.name,
          size: finalData.profileImageFile.size,
          type: finalData.profileImageFile.type,
        });
      } else {
        console.log('프로필 이미지 파일이 없습니다.');
      }

      // FormData 내용 확인 (디버깅용)
      console.log('FormData 내용:');
      for (const [key, value] of formDataToSend.entries()) {
        if (value instanceof File) {
          console.log(`  ${key}: File(${value.name}, ${value.size} bytes)`);
        } else {
          console.log(`  ${key}: ${value}`);
        }
      }

      const response = await registerUser(formDataToSend);

      console.log('회원가입 성공:', response);

      // 완료 페이지로 이동
      navigate('/register/success', {
        state: { email: finalData.email },
        replace: true,
      });
    } catch (error) {
      console.error('회원가입 실패:', error);
      alert('회원가입에 실패했습니다');
    } finally {
      setIsLoading(false);
    }
  };

  const handlePrevious = () => {
    setCurrentStep(currentStep - 1);
  };

  const handleSkip = () => {
    setCurrentStep(3);
  };

  // 1단계: 기본 정보 입력
  if (currentStep === 1) {
    return (
      <SignupStep1
        onNext={handleStep1Data}
        initialData={{
          email: formData.email,
          password: formData.password,
          username: formData.username,
          isNicknameChecked: formData.isNicknameChecked,
        }}
      />
    );
  }

  // 2단계: 프로필 설정
  if (currentStep === 2) {
    return (
      <SignupStep2
        onNext={handleStep2Data}
        onPrevious={handlePrevious}
        onSkip={handleSkip}
        initialData={{
          bio: formData.bio,
          emailAlarm: formData.emailAlarm,
          profileImageFile: formData.profileImageFile,
          profileImagePreview: formData.profileImagePreview,
        }}
      />
    );
  }

  // 3단계: 최종 확인
  if (currentStep === 3) {
    return (
      <SignupStep3
        onPrevious={handlePrevious}
        onComplete={handleStep3Complete}
        isLoading={isLoading}
        initialData={{
          province: formData.province,
          district: formData.district,
        }}
      />
    );
  }

  return null;
};

export default SignupPage;

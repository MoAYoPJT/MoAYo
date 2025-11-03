import { useState } from "react";
import { useNavigate } from "react-router-dom";
import SignupStep1 from "./SignupStep1";
import SignupStep2 from "./SignupStep2";
import SignupStep3 from "./SignupStep3";
import { registerUser } from "@/api/register";

interface FormData {
  // Step 1
  email: string;
  password: string;
  username: string;
  // Step 2
  bio: string;
  emailAlarm: boolean;
  // Step 3
  province: string[];
  district: string[];
}

const SignupPage = () => {
  const navigate = useNavigate();
  const [currentStep, setCurrentStep] = useState(1);
  const [isLoading, setIsLoading] = useState(false);
  const [formData, setFormData] = useState<FormData>({
    email: "",
    password: "",
    username: "",
    bio: "",
    emailAlarm: true,
    province: [],
    district: [],
  });

  // Step 1에서 데이터 받아서 업데이트
  const handleStep1Data = (data: {
    email: string;
    password: string;
    username: string;
  }) => {
    setFormData((prev) => ({
      ...prev,
      email: data.email,
      password: data.password,
      username: data.username,
    }));
    setCurrentStep(2);
  };

  // Step 2에서 데이터 받아서 업데이트
  const handleStep2Data = (data: { bio: string; emailAlarm: boolean }) => {
    setFormData((prev) => ({
      ...prev,
      bio: data.bio,
      emailAlarm: data.emailAlarm,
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

      console.log("회원가입 최종 데이터:", finalData);

      // ✅ 회원가입 API 호출
      const response = await registerUser({
        username: finalData.username,
        email: finalData.email,
        password: finalData.password,
        confirmPassword: finalData.password,
        email_opt_in: finalData.emailAlarm,
        bio: finalData.bio,
        region: finalData.province.length > 0 && finalData.district.length > 0
          ? `${finalData.province[0]}-${finalData.district[0]}`
          : '',
      });

      console.log("회원가입 성공:", response);

      // 로그인 페이지로 이동
      navigate("/login");
    } catch (error) {
      console.error("회원가입 실패:", error);
      alert("회원가입에 실패했습니다");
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
    return <SignupStep1 onNext={handleStep1Data} />;
  }

  // 2단계: 프로필 설정
  if (currentStep === 2) {
    return (
      <SignupStep2
        onNext={handleStep2Data}
        onPrevious={handlePrevious}
        onSkip={handleSkip}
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
      />
    );
  }

  return null;
};

export default SignupPage;

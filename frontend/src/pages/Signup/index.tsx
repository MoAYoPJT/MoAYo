import { useState } from "react";
import SignupStep1 from "./SignupStep1";
import SignupStep2 from "./SignupStep2";
import SignupStep3 from "./SignupStep3";

const SignupPage = () => {
  const [currentStep, setCurrentStep] = useState(1);

  const handleNext = () => {
    setCurrentStep(currentStep + 1);
  };

  const handlePrevious = () => {
    setCurrentStep(currentStep - 1);
  };

  const handleSkip = () => {
    setCurrentStep(3);
  };

  const handleComplete = () => {
    console.log("회원가입 완료");
    // TODO: 회원가입 완료 처리
  };

  // 1단계: 기본 정보 입력
  if (currentStep === 1) {
    return <SignupStep1 onNext={handleNext} />;
  }

  // 2단계: 프로필 설정
  if (currentStep === 2) {
    return (
      <SignupStep2
        onNext={handleNext}
        onPrevious={handlePrevious}
        onSkip={handleSkip}
      />
    );
  }

  // 3단계: 최종 확인
  if (currentStep === 3) {
    return (
      <SignupStep3 onPrevious={handlePrevious} onComplete={handleComplete} />
    );
  }

  return null;
};

export default SignupPage;

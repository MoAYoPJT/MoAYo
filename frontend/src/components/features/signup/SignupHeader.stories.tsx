import type { Meta, StoryObj } from "@storybook/react";
import SignupHeader from "./SignupHeader";

const meta: Meta<typeof SignupHeader> = {
  title: "Features/Signup/SignupHeader",
  component: SignupHeader,
  parameters: {
    layout: "padded",
    docs: {
      description: {
        component:
          "회원가입 페이지 헤더 컴포넌트 - 단계 표시, 진행률, 제목을 포함합니다.",
      },
    },
  },
  argTypes: {
    currentStep: {
      control: { type: "number", min: 1, max: 3 },
      description: "현재 단계",
    },
    totalSteps: {
      control: { type: "number", min: 1, max: 10 },
      description: "전체 단계 수",
    },
  },
};

export default meta;
type Story = StoryObj<typeof meta>;

export const Step1: Story = {
  args: {
    currentStep: 1,
    totalSteps: 3,
  },
};

export const Step2: Story = {
  args: {
    currentStep: 2,
    totalSteps: 3,
  },
};

export const Step3: Story = {
  args: {
    currentStep: 3,
    totalSteps: 3,
  },
};

export const CustomSteps: Story = {
  args: {
    currentStep: 2,
    totalSteps: 5,
  },
  parameters: {
    docs: {
      description: {
        story: "전체 단계를 커스터마이징할 수 있습니다.",
      },
    },
  },
};

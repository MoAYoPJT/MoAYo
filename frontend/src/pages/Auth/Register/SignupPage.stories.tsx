import type { Meta, StoryObj } from "@storybook/react";
import { MemoryRouter } from "react-router-dom";
import SignupPage from "./index";

const meta: Meta<typeof SignupPage> = {
  title: "Pages/Signup/Complete Flow",
  component: SignupPage,
  parameters: {
    layout: "fullscreen",
    docs: {
      description: {
        component: "전체 회원가입 플로우 - 3단계로 구성된 회원가입 과정입니다.",
      },
    },
  },
  decorators: [
    (Story) => (
      <MemoryRouter>
        <Story />
      </MemoryRouter>
    ),
  ],
};

export default meta;
type Story = StoryObj<typeof meta>;

export const Step1: Story = {
  args: {},
  parameters: {
    docs: {
      description: {
        story: "1단계: 기본 정보 입력 (이메일, 비밀번호, 닉네임)",
      },
    },
  },
};

export const Step2: Story = {
  args: {},
  parameters: {
    docs: {
      description: {
        story: "2단계: 프로필 설정 (이미지, 소개, 알림 설정)",
      },
    },
  },
};

export const Step3: Story = {
  args: {},
  parameters: {
    docs: {
      description: {
        story: "3단계: 최종 확인 (추후 구현 예정)",
      },
    },
  },
};

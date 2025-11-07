import type { Meta, StoryObj } from "@storybook/react";
import { MemoryRouter } from "react-router-dom";
import SignupStep2 from "./SignupStep2";

const meta: Meta<typeof SignupStep2> = {
  title: "Pages/Signup/Step2",
  component: SignupStep2,
  parameters: {
    layout: "fullscreen",
    docs: {
      description: {
        component: "회원가입 2단계 - 프로필 설정 페이지입니다.",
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
  argTypes: {
    onNext: { action: "next clicked" },
    onPrevious: { action: "previous clicked" },
    onSkip: { action: "skip clicked" },
  },
};

export default meta;
type Story = StoryObj<typeof meta>;

export const Default: Story = {
  args: {},
};

export const WithProfileImage: Story = {
  args: {},
  parameters: {
    docs: {
      description: {
        story: "프로필 이미지가 업로드된 상태를 보여줍니다.",
      },
    },
  },
};

export const WithIntroduction: Story = {
  args: {},
  parameters: {
    docs: {
      description: {
        story: "프로필 소개가 작성된 상태를 보여줍니다.",
      },
    },
  },
};

export const WithEmailNotificationDisabled: Story = {
  args: {},
  parameters: {
    docs: {
      description: {
        story: "이메일 알림이 비활성화된 상태를 보여줍니다.",
      },
    },
  },
};

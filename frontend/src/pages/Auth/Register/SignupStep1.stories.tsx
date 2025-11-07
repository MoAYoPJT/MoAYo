import type { Meta, StoryObj } from "@storybook/react";
import { MemoryRouter } from "react-router-dom";
import SignupStep1 from "./SignupStep1";

const meta: Meta<typeof SignupStep1> = {
  title: "Pages/Signup/Step1",
  component: SignupStep1,
  parameters: {
    layout: "fullscreen",
    docs: {
      description: {
        component: "회원가입 1단계 - 기본 정보 입력 페이지입니다.",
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

export const WithValidationErrors: Story = {
  args: {},
  parameters: {
    docs: {
      description: {
        story: "유효성 검사 오류가 있는 상태를 보여줍니다.",
      },
    },
  },
};

export const WithValidData: Story = {
  args: {},
  parameters: {
    docs: {
      description: {
        story: "모든 필드가 유효한 데이터로 채워진 상태를 보여줍니다.",
      },
    },
  },
};

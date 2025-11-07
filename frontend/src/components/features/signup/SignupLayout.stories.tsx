import type { Meta, StoryObj } from "@storybook/react";
import { MemoryRouter } from "react-router-dom";
import SignupLayout from "./SignupLayout";
import { VStack, Text } from "@chakra-ui/react";
import BaseButton from "../../common/basebutton/BaseButton";

const meta: Meta<typeof SignupLayout> = {
  title: "Features/Signup/SignupLayout",
  component: SignupLayout,
  parameters: {
    layout: "fullscreen",
    docs: {
      description: {
        component:
          "회원가입 페이지 레이아웃 컴포넌트 - 중앙 정렬된 카드와 로그인 링크를 포함합니다.",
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

export const Default: Story = {
  args: {
    children: (
      <VStack gap={4} align="stretch">
        <Text textStyle="heading-md">회원가입</Text>
        <Text textStyle="body-md">레이아웃 내부 콘텐츠 영역입니다.</Text>
        <BaseButton>다음</BaseButton>
      </VStack>
    ),
  },
};

export const WithForm: Story = {
  args: {
    children: (
      <VStack gap={6} align="stretch">
        <Text textStyle="heading-md">회원가입</Text>
        <VStack gap={4} align="stretch">
          <input
            type="email"
            placeholder="이메일"
            style={{
              padding: "8px 12px",
              borderRadius: "6px",
              border: "1px solid #E2E8F0",
            }}
          />
          <input
            type="password"
            placeholder="비밀번호"
            style={{
              padding: "8px 12px",
              borderRadius: "6px",
              border: "1px solid #E2E8F0",
            }}
          />
        </VStack>
        <BaseButton>다음</BaseButton>
      </VStack>
    ),
  },
  parameters: {
    docs: {
      description: {
        story: "폼 요소들을 포함한 레이아웃 예시입니다.",
      },
    },
  },
};

import type { Meta, StoryObj } from "@storybook/react-vite";
import BaseButton from "./BaseButton";

const meta: Meta<typeof BaseButton> = {
  title: "Components/BaseButton",
  component: BaseButton,
  tags: ["autodocs"],
  args: {
    children: "확인",
  },
};

export default meta;
type Story = StoryObj<typeof BaseButton>;

export const Default: Story = {};

export const Disabled: Story = {
  args: {
    disabled: true,
  },
};

export const Loading: Story = {
  args: {
    loading: true,
    loadingText: "로딩 중...",
  },
};

export const CustomText: Story = {
  args: {
    children: "제출하기",
  },
};

import type { Meta, StoryObj } from "@storybook/react";
import BackButton from "@/components/common/backbutton/BackButton";

const meta: Meta<typeof BackButton> = {
  title: "Components/BackButton",
  component: BackButton,
  parameters: {
    layout: "centered",
  },
  argTypes: {
    onBack: { action: "back clicked" },
  },
};

export default meta;
type Story = StoryObj<typeof BackButton>;

export const Default: Story = {
  args: {},
};

export const WithAction: Story = {
  args: {
    onBack: () => console.log("뒤로가기 클릭됨"),
  },
};

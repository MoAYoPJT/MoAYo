import type { Meta, StoryObj } from "@storybook/react";
import ProfileMenu from "./ProfileMenu";

const meta: Meta<typeof ProfileMenu> = {
  title: "Features/Profile/ProfileMenu",
  component: ProfileMenu,
  parameters: {
    layout: "centered",
  },
  args: {
    username: "미니언피자",
  },
};

export default meta;

type Story = StoryObj<typeof ProfileMenu>;

export const Default: Story = {
  args: {
    onClickMyPage: () => alert("마이페이지 이동"),
    onClickBookmark: () => alert("북마크 이동"),
    onClickKeyword: () => alert("알림 키워드 이동"),
    onLogout: () => alert("로그아웃"),
  },
};

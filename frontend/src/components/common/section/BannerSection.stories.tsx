import type { Meta, StoryObj } from "@storybook/react";
import { Box } from "@chakra-ui/react";
import BannerSection from "./BannerSection";

const meta = {
  title: "Components/Common/Section/BannerSection",
  component: BannerSection,
  parameters: {
    layout: "fullscreen",
  },
  tags: ["autodocs"],
  argTypes: {
    title: {
      control: "text",
      description: "배너 상단 텍스트",
    },
    highlight: {
      control: "text",
      description: "강조할 메인 텍스트",
    },
    description: {
      control: "text",
      description: "배너 하단 설명 텍스트",
    },
    imageSrc: {
      control: "text",
      description: "배너 우측에 표시될 이미지 URL (데스크톱에서만 표시)",
    },
    contentPx: {
      control: "object",
      description: "좌우 패딩 설정",
    },
  },
} satisfies Meta<typeof BannerSection>;

export default meta;
type Story = StoryObj<typeof meta>;

export const Default: Story = {
  args: {
    title: "우리 동네 소식,",
    highlight: (
      <>
        <Box as="span" fontWeight="800">
          여기서 한번에
        </Box>{" "}
        확인하세요
      </>
    ),
    description: "지자체와 주민센터의 소식을 이곳에서 쉽고 빠르게 만나볼 수 있습니다.",
  },
};

export const WithImage: Story = {
  args: {
    title: "우리 동네 소식,",
    highlight: (
      <>
        <Box as="span" fontWeight="800">
          여기서 한번에
        </Box>{" "}
        확인하세요
      </>
    ),
    description: "지자체와 주민센터의 소식을 이곳에서 쉽고 빠르게 만나볼 수 있습니다.",
    imageSrc: "/banner_speaker.webp",
  },
};

export const ShortText: Story = {
  args: {
    title: "간단한 공지",
    highlight: "확인하세요",
    description: "중요한 소식입니다.",
  },
};

export const LongText: Story = {
  args: {
    title: "우리 지역의 모든 소식과 행사, 축제 정보를 한곳에서",
    highlight: (
      <>
        <Box as="span" fontWeight="800">
          지금 바로 확인하고 참여해보세요
        </Box>{" "}
        다양한 혜택이 기다립니다
      </>
    ),
    description:
      "지자체와 주민센터, 문화센터의 모든 소식을 놓치지 않도록 실시간으로 업데이트되는 정보를 제공합니다. 우리 동네에서 열리는 축제와 행사에 참여하고 이웃과 함께하는 즐거운 시간을 만들어보세요.",
  },
};

export const CustomPadding: Story = {
  args: {
    title: "커스텀 패딩",
    highlight: "좌우 여백 조정",
    description: "contentPx prop으로 좌우 패딩을 조정할 수 있습니다.",
    contentPx: { base: 4, md: 20 },
  },
};

export const Festival: Story = {
  args: {
    title: "다가오는 축제,",
    highlight: (
      <>
        <Box as="span" fontWeight="800">
          함께 즐겨요
        </Box>
      </>
    ),
    description: "우리 동네에서 열리는 다양한 축제와 행사 정보를 한눈에 확인하세요.",
    imageSrc: "/banner_speaker.webp",
  },
};

export const Notice: Story = {
  args: {
    title: "중요한 소식,",
    highlight: (
      <>
        <Box as="span" fontWeight="800">
          놓치지 마세요
        </Box>
      </>
    ),
    description: "주민센터와 지자체의 공지사항을 실시간으로 확인할 수 있습니다.",
  },
};

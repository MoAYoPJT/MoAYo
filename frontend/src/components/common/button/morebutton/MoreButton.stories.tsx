import type { Meta, StoryObj } from "@storybook/react";
import { Box } from "@chakra-ui/react";
import MoreButton from "../MoreButton";

const meta: Meta<typeof MoreButton> = {
  title: "Components/Button/MoreButton",
  component: MoreButton,
  tags: ["autodocs"],
  parameters: {
    layout: "centered",
  },
  argTypes: {
    label: {
      control: "text",
      description: "버튼에 표시될 텍스트",
      defaultValue: "더 보기",
    },
    onClick: {
      action: "clicked",
      description: "버튼 클릭 이벤트 핸들러",
    },
  },
  decorators: [
    (Story) => (
      <Box p={8}>
        <Story />
      </Box>
    ),
  ],
};

export default meta;
type Story = StoryObj<typeof MoreButton>;

/**
 * 기본 더보기 버튼
 */
export const Default: Story = {
  args: {},
};

/**
 * 커스텀 라벨
 */
export const CustomLabel: Story = {
  args: {
    label: "전체보기",
  },
};

/**
 * 다양한 라벨 예시
 */
export const VariousLabels: Story = {
  render: () => (
    <Box display="flex" flexDirection="column" gap={4}>
      <MoreButton label="더 보기" />
      <MoreButton label="전체보기" />
      <MoreButton label="더보기" />
      <MoreButton label="View More" />
    </Box>
  ),
};

/**
 * 클릭 이벤트
 */
export const WithClickHandler: Story = {
  args: {
    onClick: () => alert("더보기 클릭!"),
  },
};

/**
 * 마진 적용 예시
 */
export const WithMargin: Story = {
  args: {
    mt: 4,
  },
};

/**
 * 실제 사용 예시 - 섹션 헤더와 함께
 */
export const WithSectionHeader: Story = {
  render: () => (
    <Box w="600px">
      <Box
        display="flex"
        justifyContent="space-between"
        alignItems="flex-start"
        pt={4}
        pb={4}
      >
        <Box>
          <Box textStyle="heading-xl" mb={2}>
            관심 지역 공지사항
          </Box>
          <Box textStyle="caption_sm" color="gray.500">
            관심 지역의 공지사항을 확인해보세요!
          </Box>
        </Box>
        <MoreButton mt={1} />
      </Box>
    </Box>
  ),
};

/**
 * 호버 상태 테스트
 */
export const HoverState: Story = {
  render: () => (
    <Box>
      <Box mb={2} fontSize="sm" color="gray.600">
        버튼에 마우스를 올려보세요
      </Box>
      <MoreButton />
    </Box>
  ),
};

/**
 * 비활성화 상태
 */
export const Disabled: Story = {
  args: {
    disabled: true,
  },
};

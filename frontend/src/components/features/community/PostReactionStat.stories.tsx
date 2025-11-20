import { HStack } from '@chakra-ui/react';
import type { Meta, StoryObj } from '@storybook/react';
import { PostCommentStat, PostLikeStat } from './PostReactionStat';

const meta = {
  title: 'Components/Features/Community/PostReactionStat',
  component: PostLikeStat,
  subcomponents: {
    PostLikeStat,
    PostCommentStat,
  },
  parameters: {
    layout: 'centered',
  },
  tags: ['autodocs'],
  argTypes: {
    count: {
      control: 'number',
      description: '표시할 수치',
    },
    isActive: {
      control: 'boolean',
      description: '선택(활성화) 상태 여부',
    },
    onClick: {
      action: 'clicked',
      description: '클릭 이벤트 핸들러',
    },
  },
} satisfies Meta<typeof PostLikeStat>;

export default meta;

type Story = StoryObj<typeof meta>;

export const LikeDefault: Story = {
  args: {
    count: 132,
    isActive: false,
  },
  render: (args) => <PostLikeStat {...args} />,
};

export const LikeActive: Story = {
  args: {
    count: 132,
    isActive: true,
  },
  render: (args) => <PostLikeStat {...args} />,
};

export const CommentDefault: Story = {
  args: {
    count: 18,
  },
  render: (args) => <PostCommentStat {...args} />,
};

export const InlineExample: Story = {
  args: {
    count: 0,
  },
  render: () => (
    <HStack gap="3">
      <PostLikeStat count={256} />
      <PostCommentStat count={64} />
    </HStack>
  ),
};

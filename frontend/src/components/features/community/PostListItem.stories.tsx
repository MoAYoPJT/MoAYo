import type { Meta, StoryObj } from '@storybook/react';
import PostListItem from './PostListItem';

const meta = {
  title: 'Components/Features/Community/PostListItem',
  component: PostListItem,
  parameters: {
    layout: 'padded',
  },
  tags: ['autodocs'],
  argTypes: {
    onClick: {
      action: 'card-click',
      description: '카드 전체 클릭',
    },
    onLikeClick: {
      action: 'like-click',
      description: '좋아요 버튼 클릭',
    },
    onCommentClick: {
      action: 'comment-click',
      description: '댓글 버튼 클릭',
    },
  },
} satisfies Meta<typeof PostListItem>;

export default meta;

type Story = StoryObj<typeof meta>;

const baseBody =
  '요즘 오픽 응시료 지원 프로그램이 정말 많아졌어요. 서울시 청년지원센터에서도 10% 할인된 응시료로 신청할 수 있었고, 지역마다 청년지원센터에서 자격증 시험 비용을 일부 지원해 주더라고요. 혹시 준비하시는 분들은 꼭 찾아보세요!';

export const Default: Story = {
  args: {
    nickname: '최강미니멀피자',
    title: '요즘 오픽 응시료 지원하는 프로그램 많음',
    body: baseBody,
    likeCount: 23,
    commentCount: 5,
    profileImageUrl:
      'https://images.unsplash.com/photo-1535713875002-d1d0cf377fde?w=200&h=200&fit=crop',
    createdAt: new Date(Date.now() - 1000 * 60 * 10).toISOString(),
    thumbnailUrl:
      'https://images.unsplash.com/photo-1521737604893-d14cc237f11d?w=320&h=320&fit=crop',
  },
};

export const WithAnnouncement: Story = {
  args: {
    ...Default.args,
    announcementId: 42,
    announcementTitle: '2025 물산업 일자리 박람회 개최',
    announcementContent:
      '2025년 10월 31일 서울하수도과학관에서 물산업 일자리 박람회가 열립니다. 채용 상담과 설명회, 부대행사가 진행됩니다.',
  },
};

export const WithoutThumbnail: Story = {
  args: {
    ...Default.args,
    thumbnailUrl: undefined,
    likeCount: 0,
    commentCount: 0,
    createdAt: new Date(Date.now() - 1000 * 60 * 60 * 24 * 3).toISOString(),
  },
};

export const LikedState: Story = {
  args: {
    ...Default.args,
    isLiked: true,
    likeCount: 124,
  },
};


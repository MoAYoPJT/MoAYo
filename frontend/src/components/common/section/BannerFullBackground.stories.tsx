import type { Meta, StoryObj } from '@storybook/react';
import { Box } from '@chakra-ui/react';
import BannerFullBackground from './BannerFullBackground';

const meta = {
  title: 'Components/Common/Section/BannerFullBackground',
  component: BannerFullBackground,
  parameters: {
    layout: 'fullscreen',
  },
  tags: ['autodocs'],
  argTypes: {
    title: {
      control: 'text',
      description: '배너 상단 텍스트',
    },
    highlight: {
      control: 'text',
      description: '강조할 메인 텍스트',
    },
    description: {
      control: 'text',
      description: '배너 하단 설명 텍스트',
    },
    imageSrc: {
      control: 'text',
      description: '배경으로 사용할 이미지 URL',
    },
    contentPx: {
      control: 'object',
      description: '좌우 패딩 설정',
    },
    overlayOpacity: {
      control: { type: 'range', min: 0, max: 1, step: 0.1 },
      description: '텍스트 가독성을 위한 어두운 오버레이 투명도',
    },
    minHeight: {
      control: 'object',
      description: '배너 최소 높이',
    },
  },
} satisfies Meta<typeof BannerFullBackground>;

export default meta;
type Story = StoryObj<typeof meta>;

export const Default: Story = {
  args: {
    title: '우리 동네 소식,',
    highlight: (
      <>
        <Box as="span" fontWeight="800">
          여기서 한번에
        </Box>{' '}
        확인하세요
      </>
    ),
    description:
      '지자체와 주민센터의 소식을 이곳에서 쉽고 빠르게 만나볼 수 있습니다.',
    imageSrc:
      'https://images.unsplash.com/photo-1486406146926-c627a92ad1ab?w=1200&h=600&fit=crop',
    overlayOpacity: 0.5,
  },
};

export const FestivalBanner: Story = {
  args: {
    title: '다가오는 축제,',
    highlight: (
      <>
        <Box as="span" fontWeight="800">
          함께 즐겨요
        </Box>
      </>
    ),
    description:
      '우리 동네에서 열리는 다양한 축제와 행사 정보를 한눈에 확인하세요.',
    imageSrc:
      'https://images.unsplash.com/photo-1519681393784-d120267933ba?w=1200&h=600&fit=crop',
    overlayOpacity: 0.4,
  },
};

export const CommunityBanner: Story = {
  args: {
    title: '동네 주민과 함께 만드는',
    highlight: (
      <>
        <Box as="span" fontWeight="800">
          따뜻한 지역 커뮤니티
        </Box>
      </>
    ),
    description:
      '자주 찾는 서비스와 맞춤 소식을 모아 지역 생활에 필요한 정보를 한 번에 받아보세요.',
    imageSrc:
      'https://images.unsplash.com/photo-1521737711867-e3b97375f902?w=1200&h=600&fit=crop',
    overlayOpacity: 0.6,
  },
};

export const LightOverlay: Story = {
  args: {
    title: '밝은 배경 이미지',
    highlight: (
      <>
        <Box as="span" fontWeight="800">
          가벼운 오버레이
        </Box>
      </>
    ),
    description:
      'overlayOpacity를 낮게 설정하면 더 밝은 느낌을 줄 수 있습니다.',
    imageSrc:
      'https://images.unsplash.com/photo-1491466424936-e304919aada7?w=1200&h=600&fit=crop',
    overlayOpacity: 0.2,
  },
};

export const DarkOverlay: Story = {
  args: {
    title: '어두운 배경 이미지',
    highlight: (
      <>
        <Box as="span" fontWeight="800">
          진한 오버레이
        </Box>
      </>
    ),
    description: 'overlayOpacity를 높게 설정하면 텍스트 가독성이 향상됩니다.',
    imageSrc:
      'https://images.unsplash.com/photo-1449824913935-59a10b8d2000?w=1200&h=600&fit=crop',
    overlayOpacity: 0.7,
  },
};

export const TallBanner: Story = {
  args: {
    title: '큰 배너',
    highlight: (
      <>
        <Box as="span" fontWeight="800">
          높은 배너
        </Box>
      </>
    ),
    description: 'minHeight를 조정하여 배너의 높이를 변경할 수 있습니다.',
    imageSrc:
      'https://images.unsplash.com/photo-1486406146926-c627a92ad1ab?w=1200&h=800&fit=crop',
    overlayOpacity: 0.5,
    minHeight: { base: '400px', md: '500px' },
  },
};

export const ShortBanner: Story = {
  args: {
    title: '작은 배너',
    highlight: (
      <>
        <Box as="span" fontWeight="800">
          낮은 배너
        </Box>
      </>
    ),
    description: '작은 공간에 배치할 때 사용할 수 있습니다.',
    imageSrc:
      'https://images.unsplash.com/photo-1486406146926-c627a92ad1ab?w=1200&h=400&fit=crop',
    overlayOpacity: 0.5,
    minHeight: { base: '240px', md: '280px' },
  },
};

export const CustomPadding: Story = {
  args: {
    title: '커스텀 패딩',
    highlight: (
      <>
        <Box as="span" fontWeight="800">
          좌우 여백 조정
        </Box>
      </>
    ),
    description: 'contentPx prop으로 좌우 패딩을 조정할 수 있습니다.',
    imageSrc:
      'https://images.unsplash.com/photo-1486406146926-c627a92ad1ab?w=1200&h=600&fit=crop',
    overlayOpacity: 0.5,
    contentPx: { base: 4, md: 20 },
  },
};



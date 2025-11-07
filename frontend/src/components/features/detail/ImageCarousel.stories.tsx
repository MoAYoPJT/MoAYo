import type { Meta, StoryObj } from "@storybook/react";
import { Box } from "@chakra-ui/react";
import ImageCarousel from "@/components/features/detail/ImageCarousel";

const meta = {
  title: "Components/Features/Detail/ImageCarousel",
  component: ImageCarousel,
  parameters: {
    layout: "padded",
  },
  tags: ["autodocs"],
  decorators: [
    (Story) => (
      <Box maxW="1200px" mx="auto">
        <Story />
      </Box>
    ),
  ],
  argTypes: {
    images: {
      control: "object",
      description: "표시할 이미지 URL 배열",
    },
    alt: {
      control: "text",
      description: "이미지 대체 텍스트",
    },
  },
} satisfies Meta<typeof ImageCarousel>;

export default meta;
type Story = StoryObj<typeof meta>;

export const Default: Story = {
  args: {
    images: [
      "https://images.unsplash.com/photo-1504674900247-0877df9cc836?w=800&h=600&fit=crop",
      "https://images.unsplash.com/photo-1493225457124-a3eb161ffa5f?w=600&h=900&fit=crop",
      "https://images.unsplash.com/photo-1514525253161-7a46d19cd819?w=800&h=600&fit=crop",
      "https://images.unsplash.com/photo-1501281668745-f7f57925c3b4?w=800&h=600&fit=crop",
    ],
    alt: "축제 이미지",
  },
};

export const SingleImage: Story = {
  args: {
    images: [
      "https://images.unsplash.com/photo-1504674900247-0877df9cc836?w=800&h=600&fit=crop",
    ],
    alt: "단일 이미지",
  },
};

export const TwoImages: Story = {
  args: {
    images: [
      "https://images.unsplash.com/photo-1504674900247-0877df9cc836?w=800&h=600&fit=crop",
      "https://images.unsplash.com/photo-1493225457124-a3eb161ffa5f?w=600&h=900&fit=crop",
    ],
    alt: "두 개 이미지",
  },
};

export const ManyImages: Story = {
  args: {
    images: [
      "https://images.unsplash.com/photo-1504674900247-0877df9cc836?w=800&h=600&fit=crop",
      "https://images.unsplash.com/photo-1493225457124-a3eb161ffa5f?w=600&h=900&fit=crop",
      "https://images.unsplash.com/photo-1514525253161-7a46d19cd819?w=800&h=600&fit=crop",
      "https://images.unsplash.com/photo-1501281668745-f7f57925c3b4?w=800&h=600&fit=crop",
      "https://images.unsplash.com/photo-1555939594-58d7cb561ad1?w=800&h=600&fit=crop",
      "https://images.unsplash.com/photo-1414235077428-338989a2e8c0?w=800&h=600&fit=crop",
      "https://images.unsplash.com/photo-1567620905732-2d1ec7ab7445?w=800&h=600&fit=crop",
    ],
    alt: "여러 이미지",
  },
};

export const FestivalImages: Story = {
  args: {
    images: [
      "https://images.unsplash.com/photo-1533174072545-7a4b6ad7a6c3?w=800&h=600&fit=crop",
      "https://images.unsplash.com/photo-1506157786151-b8491531f063?w=800&h=600&fit=crop",
      "https://images.unsplash.com/photo-1470229722913-7c0e2dbbafd3?w=800&h=600&fit=crop",
      "https://images.unsplash.com/photo-1519681393784-d120267933ba?w=800&h=600&fit=crop",
    ],
    alt: "축제 현장",
  },
};

export const PortraitImages: Story = {
  args: {
    images: [
      "https://images.unsplash.com/photo-1493225457124-a3eb161ffa5f?w=600&h=900&fit=crop",
      "https://images.unsplash.com/photo-1501281668745-f7f57925c3b4?w=600&h=900&fit=crop",
      "https://images.unsplash.com/photo-1506157786151-b8491531f063?w=600&h=900&fit=crop",
    ],
    alt: "세로 이미지",
  },
};

export const LandscapeImages: Story = {
  args: {
    images: [
      "https://images.unsplash.com/photo-1504674900247-0877df9cc836?w=1200&h=600&fit=crop",
      "https://images.unsplash.com/photo-1514525253161-7a46d19cd819?w=1200&h=600&fit=crop",
      "https://images.unsplash.com/photo-1555939594-58d7cb561ad1?w=1200&h=600&fit=crop",
    ],
    alt: "가로 이미지",
  },
};

export const EmptyImages: Story = {
  args: {
    images: [],
    alt: "빈 이미지",
  },
};

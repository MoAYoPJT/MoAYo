import type { Meta, StoryObj } from "@storybook/react-vite";
import ImageCard from "./ImageCard";

const meta: Meta<typeof ImageCard> = {
  title: "Components/ImageCard",
  component: ImageCard,
  tags: ["autodocs"],
  args: {
    label: "2025.10.15",
    title: "AI로 10초 만에 백내장 진단...",
    content: "축제 상세 텍스트 축제 상세 텍스트 축제 상세 텍스트",
    imageUrl:
      "https://images.unsplash.com/photo-1551288049-bebda4e38f71?w=400&h=200&fit=crop",
    imageAlt: "AI 기술 부스 전시회",
  },
  argTypes: {
    label: {
      control: { type: "text" },
      description: "카드 상단에 표시될 라벨 (날짜, 카테고리 등)",
    },
    title: {
      control: { type: "text" },
      description: "메인 제목",
    },
    content: {
      control: { type: "text" },
      description: "본문 내용",
    },
    imageUrl: {
      control: { type: "text" },
      description: "이미지 URL (비어 있으면 기본 축제 이미지 사용)",
    },
    imageAlt: {
      control: { type: "text" },
      description: "이미지 alt 텍스트",
    },
    onClick: {
      action: "clicked",
      description: "카드 클릭 시 실행될 함수",
    },
  },
};

export default meta;
type Story = StoryObj<typeof ImageCard>;

export const Default: Story = {};

export const WithoutLabel: Story = {
  args: {
    label: undefined,
    title: "기술 혁신의 새로운 시대",
    content:
      "인공지능 기술이 우리의 일상생활을 어떻게 변화시키고 있는지 살펴보겠습니다.",
  },
};

export const LongContent: Story = {
  args: {
    title: "긴 내용을 가진 이미지 카드",
    content:
      "이 카드는 매우 긴 텍스트 내용을 포함하고 있습니다. 실제 뉴스 기사나 블로그 포스트에서는 더 많은 내용이 들어갈 수 있지만, 카드에서는 2줄로 제한되어 표시됩니다. 이렇게 하면 사용자가 한눈에 내용을 파악할 수 있고, 전체 내용을 보고 싶다면 카드를 클릭해서 상세 페이지로 이동할 수 있습니다. 이는 사용자 경험을 향상시키는 좋은 방법입니다.",
  },
};

export const Clickable: Story = {
  args: {
    title: "클릭 가능한 카드",
    content:
      "이 카드는 클릭할 수 있습니다. 마우스를 올리면 그림자와 위치가 변경됩니다.",
    onClick: () => alert("카드가 클릭되었습니다!"),
  },
};

export const DefaultFallbackImage: Story = {
  args: {
    label: "이미지 없음",
    title: "이미지가 없을 때",
    content: "기본 축제 이미지가 자동으로 표시됩니다.",
    imageUrl: undefined,
    imageAlt: "기본 축제 이미지",
  },
};

export const LongTitleTruncation: Story = {
  args: {
    label: "2025.11.20",
    title:
      "이것은 매우 긴 제목으로 카드의 상단에서 한 줄로만 표시되어야 하는 테스트 케이스입니다",
    content: "제목이 너무 길 때 어떻게 보이는지 확인하세요.",
  },
};

export const TextLengthVariations: Story = {
  render: () => (
    <div style={{ display: "flex", gap: "16px", flexWrap: "wrap" }}>
      <div style={{ width: "300px" }}>
        <ImageCard
          title="짧은 텍스트"
          content="짧은 내용입니다."
          imageUrl="https://images.unsplash.com/photo-1551288049-bebda4e38f71?w=300&h=150&fit=crop"
          imageAlt="짧은 텍스트"
        />
      </div>
      <div style={{ width: "300px" }}>
        <ImageCard
          title="중간 길이 텍스트"
          content="이것은 중간 길이의 텍스트 내용입니다. 두 줄 정도로 표시될 것입니다."
          imageUrl="https://images.unsplash.com/photo-1551288049-bebda4e38f71?w=300&h=150&fit=crop"
          imageAlt="중간 텍스트"
        />
      </div>
      <div style={{ width: "300px" }}>
        <ImageCard
          title="매우 긴 텍스트"
          content="이것은 매우 긴 텍스트 내용입니다. 실제 뉴스 기사나 블로그 포스트에서는 이렇게 긴 내용이 들어갈 수 있지만, 카드에서는 2줄로 제한되어 표시되고 나머지는 ...으로 표시됩니다. 이렇게 하면 사용자가 한눈에 내용을 파악할 수 있습니다."
          imageUrl="https://images.unsplash.com/photo-1551288049-bebda4e38f71?w=300&h=150&fit=crop"
          imageAlt="긴 텍스트"
        />
      </div>
    </div>
  ),
};

export const DifferentImages: Story = {
  render: () => (
    <div style={{ display: "flex", gap: "16px", flexWrap: "wrap" }}>
      <ImageCard
        title="기술 뉴스"
        content="최신 AI 기술 소식입니다."
        imageUrl="https://images.unsplash.com/photo-1677442136019-21780ecad995?w=300&h=200&fit=crop"
        imageAlt="AI 기술"
      />
      <ImageCard
        title="의료 뉴스"
        content="의료 분야의 새로운 발전입니다."
        imageUrl="https://images.unsplash.com/photo-1576091160399-112ba8d25d1f?w=300&h=200&fit=crop"
        imageAlt="의료 기술"
      />
      <ImageCard
        title="환경 뉴스"
        content="지속가능한 기술 개발 소식입니다."
        imageUrl="https://images.unsplash.com/photo-1542601906990-b4d3fb778b09?w=300&h=200&fit=crop"
        imageAlt="환경 기술"
      />
    </div>
  ),
};

export const SizeVariations: Story = {
  render: () => (
    <div style={{ display: "flex", gap: "16px", alignItems: "flex-start" }}>
      <div style={{ width: "300px" }}>
        <ImageCard
          title="작은 카드"
          content="작은 크기의 카드입니다."
          imageUrl="https://images.unsplash.com/photo-1551288049-bebda4e38f71?w=300&h=150&fit=crop"
          imageAlt="작은 카드"
        />
      </div>
      <div style={{ width: "400px" }}>
        <ImageCard
          title="중간 카드"
          content="중간 크기의 카드입니다. 더 많은 내용을 표시할 수 있습니다."
          imageUrl="https://images.unsplash.com/photo-1551288049-bebda4e38f71?w=400&h=200&fit=crop"
          imageAlt="중간 카드"
        />
      </div>
      <div style={{ width: "500px" }}>
        <ImageCard
          title="큰 카드"
          content="큰 크기의 카드입니다. 가장 많은 내용과 이미지를 표시할 수 있습니다."
          imageUrl="https://images.unsplash.com/photo-1551288049-bebda4e38f71?w=500&h=250&fit=crop"
          imageAlt="큰 카드"
        />
      </div>
    </div>
  ),
};

export const DarkMode: Story = {
  render: () => (
    <div
      style={{
        backgroundColor: "#1a202c",
        padding: "20px",
        borderRadius: "8px",
      }}
    >
      <ImageCard
        title="다크 모드 카드"
        content="다크 모드에서 사용할 수 있는 카드입니다."
        imageUrl="https://images.unsplash.com/photo-1551288049-bebda4e38f71?w=400&h=200&fit=crop"
        imageAlt="다크 모드 카드"
      />
    </div>
  ),
};

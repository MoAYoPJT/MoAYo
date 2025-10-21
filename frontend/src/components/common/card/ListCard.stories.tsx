import type { Meta, StoryObj } from "@storybook/react-vite";
import ListCard from "./ListCard";

const meta: Meta<typeof ListCard> = {
  title: "Components/ListCard",
  component: ListCard,
  tags: ["autodocs"],
  args: {
    label: "2025.10.15",
    title: "AI로 10초 만에 백내장 진단...",
    content:
      "축제 상세 텍스트 축제 상세 텍스트 축제 상세 텍스트 축제 상세 텍스트 축제 상세 텍스트 축제 상세 텍스트축제 상세 텍스트 축제 상세 텍스트 축제 상세 텍스트축제 상세 텍스트 축제 상세 텍스트 축제 상세 텍스트",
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
    onClick: {
      action: "clicked",
      description: "카드 클릭 시 실행될 함수",
    },
  },
};

export default meta;
type Story = StoryObj<typeof ListCard>;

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
    title: "긴 내용을 가진 리스트 카드",
    content:
      "이 카드는 매우 긴 텍스트 내용을 포함하고 있습니다. 실제 뉴스 기사나 블로그 포스트에서는 더 많은 내용이 들어갈 수 있지만, 카드에서는 3줄로 제한되어 표시됩니다. 이렇게 하면 사용자가 한눈에 내용을 파악할 수 있고, 전체 내용을 보고 싶다면 카드를 클릭해서 상세 페이지로 이동할 수 있습니다. 이는 사용자 경험을 향상시키는 좋은 방법입니다.",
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

export const DifferentTopics: Story = {
  render: () => (
    <div style={{ display: "flex", flexDirection: "column", gap: "16px" }}>
      <ListCard
        title="기술 뉴스"
        content="최신 AI 기술 소식입니다."
        label="2025.10.15"
      />
      <ListCard
        title="의료 뉴스"
        content="의료 분야의 새로운 발전입니다."
        label="2025.10.14"
      />
      <ListCard
        title="환경 뉴스"
        content="지속가능한 기술 개발 소식입니다."
        label="2025.10.13"
      />
      <ListCard
        title="경제 뉴스"
        content="경제 동향과 시장 분석입니다."
        label="2025.10.12"
      />
    </div>
  ),
};

export const TextLengthVariations: Story = {
  render: () => (
    <div style={{ display: "flex", flexDirection: "column", gap: "16px" }}>
      <ListCard title="짧은 텍스트" content="짧은 내용입니다." />
      <ListCard
        title="중간 길이 텍스트"
        content="이것은 중간 길이의 텍스트 내용입니다. 세 줄 정도로 표시될 것입니다."
      />
      <ListCard
        title="매우 긴 텍스트"
        content="이것은 매우 긴 텍스트 내용입니다. 실제 뉴스 기사나 블로그 포스트에서는 이렇게 긴 내용이 들어갈 수 있지만, 카드에서는 3줄로 제한되어 표시되고 나머지는 ...으로 표시됩니다. 이렇게 하면 사용자가 한눈에 내용을 파악할 수 있습니다."
      />
    </div>
  ),
};

export const SizeVariations: Story = {
  render: () => (
    <div style={{ display: "flex", flexDirection: "column", gap: "16px" }}>
      <div style={{ width: "300px" }}>
        <ListCard title="작은 카드" content="작은 크기의 카드입니다." />
      </div>
      <div style={{ width: "500px" }}>
        <ListCard
          title="중간 카드"
          content="중간 크기의 카드입니다. 더 많은 내용을 표시할 수 있습니다."
        />
      </div>
      <div style={{ width: "700px" }}>
        <ListCard
          title="큰 카드"
          content="큰 크기의 카드입니다. 가장 많은 내용을 표시할 수 있습니다."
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
      <ListCard
        title="다크 모드 카드"
        content="다크 모드에서 사용할 수 있는 카드입니다."
        label="2025.10.15"
      />
    </div>
  ),
};

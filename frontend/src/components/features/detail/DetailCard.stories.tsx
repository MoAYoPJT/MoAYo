import type { Meta, StoryObj } from "@storybook/react";
import DetailCard from "@/components/features/detail/DetailCard";

const meta: Meta<typeof DetailCard> = {
  title: "Components/DetailCard",
  component: DetailCard,
  parameters: {
    layout: "padded",
  },
  argTypes: {
    onViewAllPosts: { action: "view all posts clicked" },
  },
};

export default meta;
type Story = StoryObj<typeof DetailCard>;

// 기본 스토리
export const Default: Story = {
  args: {
    title: "부산 해운대 불꽃축제 2024",
    content: `부산 해운대에서 5월 1일부터 3일까지 불꽃축제가 개최됩니다.

축제 일정:
• 5월 1일(수): 개막식 및 불꽃쇼
• 5월 2일(목): 국제 불꽃 경연대회
• 5월 3일(금): 폐막식 및 대형 불꽃쇼

주요 프로그램:
• 해외 불꽃팀 공연 (일본, 중국, 이탈리아, 스페인)
• 부산 관광 홍보관 운영
• 해운대 해변 푸드트럭존
• 야간 문화공연

관람 안내:
• 관람료: 무료
• 관람 장소: 해운대해변
• 교통편: 지하철 2호선 해운대역 하차

세계 각국의 불꽃이 하늘을 수놓을 예정입니다. 많은 시민 여러분의 관심과 참여를 부탁드립니다.

문의: 부산시청 관광진흥과 (051-888-1234)`,
    date: "2024년 3월 13일 오후 06:15",
    views: 2101,
    category: "이벤트",
    source: {
      id: 1,
      name: "부산시청",
      url: "https://www.busan.go.kr",
      regionCode: "KR-26",
    },
    image: {
      src: "https://images.unsplash.com/photo-1470229722913-7c0e2dbbafd3?w=800&h=400&fit=crop",
      alt: "부산 해운대 불꽃축제 이미지",
    },
    status: "진행중",
  },
};

// 이미지 없는 스토리
export const WithoutImage: Story = {
  args: {
    title: "공지사항 제목입니다",
    content: `이것은 이미지가 없는 게시물의 예시입니다.

내용이 여러 줄에 걸쳐 작성될 수 있으며,
줄바꿈도 정상적으로 표시됩니다.

• 목록 항목 1
• 목록 항목 2
• 목록 항목 3

추가적인 내용이 여기에 들어갈 수 있습니다.`,
    date: "2024년 3월 10일 오전 09:30",
    views: 542,
    category: "공지사항",
    source: {
      name: "기본 출처",
      url: "https://example.com",
    },
  },
};

// 출처 없는 스토리
export const WithoutSource: Story = {
  args: {
    title: "일반 게시글 제목",
    content: `이것은 출처 정보가 없는 일반 게시글의 예시입니다.

간단한 내용으로 구성되어 있으며,
사용자가 직접 작성한 게시물을 나타냅니다.`,
    date: "2024년 3월 12일 오후 02:45",
    views: 123,
    category: "일반",
  },
};

// 최소 정보만 있는 스토리
export const Minimal: Story = {
  args: {
    title: "최소 정보 게시글",
    content: "제목과 내용만 있는 최소한의 정보로 구성된 게시글입니다.",
    date: "2024년 3월 14일",
    source: {
      name: "기본 출처",
      url: "https://example.com",
    },
  },
};

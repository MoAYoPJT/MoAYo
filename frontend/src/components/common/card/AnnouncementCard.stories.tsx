import { Heading, VStack } from "@chakra-ui/react";
import type { Meta, StoryObj } from "@storybook/react";
import AnnouncementCard from "./AnnouncementCard";

const meta = {
  title: "Components/Common/Card/AnnouncementCard",
  component: AnnouncementCard,
  parameters: {
    layout: "padded",
  },
  tags: ["autodocs"],
  argTypes: {
    title: {
      control: "text",
      description: "공지사항 제목",
    },
    content: {
      control: "text",
      description: "공지사항 내용 요약",
    },
    date: {
      control: "text",
      description: "공지사항 날짜",
    },
    source: {
      control: "text",
      description: "출처 (지역명 등)",
    },
    thumbnailUrl: {
      control: "text",
      description: "썸네일 이미지 URL",
    },
    onClick: {
      action: "clicked",
      description: "카드 클릭 이벤트",
    },
  },
} satisfies Meta<typeof AnnouncementCard>;

export default meta;
type Story = StoryObj<typeof meta>;

export const Default: Story = {
  args: {
    title: "강남구 교통 정책 변경 안내",
    content:
      "서울특별시 강남구에서는 2025년 10월 25일부터 11월 5일까지 교통 정책 시범 조정이 진행됩니다. 버스 노선 일부 개편, 주요 도로 차선 정비, 주정차 단속 강화 등이 포함되며, 출퇴근 시간대 교통 혼잡 완화를 목표로 합니다.",
    date: "2025.10.20",
    source: "서울특별시 강남구",
    thumbnailUrl:
      "https://images.unsplash.com/photo-1504384308090-c894fdcc538d?w=400&h=300&fit=crop",
  },
};

export const WithoutThumbnail: Story = {
  args: {
    title: "코엑스몰 리노베이션 안내",
    content:
      "코엑스몰이 2025년 10월 10일부터 11월 30일까지 리모델링에 들어갑니다. 일부 구역은 공사 기간 중 출입이 제한되며, 리모델링 후에는 조명 개선과 스마트 내비게이션 서비스가 도입됩니다.",
    date: "2025.10.18",
    source: "서울특별시 강남구 삼성동",
  },
};

export const WithoutSource: Story = {
  args: {
    title: "강남구 공공자전거 '따릉이' 대여소 확대",
    content:
      "2025년 10월 20일부터 11월 10일까지 강남구 전역에 공공자전거 '따릉이' 대여소가 15곳 추가 설치됩니다. 삼성역, 신사역, 논현역 주변 지역을 중심으로 확대되며, 이용요금은 기존과 동일합니다.",
    date: "2025.10.19",
    thumbnailUrl:
      "https://images.unsplash.com/photo-1558618047-3c8c76ca7d13?w=400&h=300&fit=crop",
  },
};

export const LongTitle: Story = {
  args: {
    title:
      "강남구 압구정로데오거리 안전관리 강화 및 야간 교통 통제 실시에 대한 상세 안내사항",
    content:
      "강남구청은 2025년 10월 26일부터 11월 3일까지 주말 인파가 집중되는 압구정로데오 일대에서 보행자 안전 강화를 위해 안전요원을 추가 배치하고, 야간 교통 통제를 실시합니다.",
    date: "2025.10.18",
    source: "서울특별시 강남구 압구정동",
    thumbnailUrl:
      "https://images.unsplash.com/photo-1522199710521-72d69614c702?w=400&h=300&fit=crop",
  },
};

export const LongContent: Story = {
  args: {
    title: "강남패션위크 개최 안내",
    content:
      "'2025 강남패션위크'가 2025년 10월 28일부터 11월 2일까지 청담동 일대에서 개최됩니다. 디자이너 브랜드 패션쇼, 거리 퍼레이드, 시민 참여 체험 부스가 운영됩니다. 지역 상권과 연계된 패션축제로 강남의 트렌드를 선도합니다. 많은 관심과 참여 부탁드립니다. 자세한 일정과 프로그램은 홈페이지를 참고해주세요.",
    date: "2025.10.17",
    source: "서울특별시 강남구 청담동",
    thumbnailUrl:
      "https://images.unsplash.com/photo-1490481651871-ab68de25d43d?w=400&h=300&fit=crop",
  },
};

export const MinimalContent: Story = {
  args: {
    title: "긴급 공지",
    content: "간단한 공지사항입니다.",
    date: "2025.10.31",
  },
};

export const Clickable: Story = {
  args: {
    title: "클릭 가능한 카드",
    content: "이 카드는 클릭할 수 있습니다.",
    date: "2025.10.31",
    source: "서울특별시 강남구",
    thumbnailUrl:
      "https://images.unsplash.com/photo-1504384308090-c894fdcc538d?w=400&h=300&fit=crop",
    onClick: () => alert("카드가 클릭되었습니다!"),
  },
};

export const WithoutContent: Story = {
  args: {
    title: "내용 없는 공지사항",
    date: "2025.10.31",
    source: "서울특별시 강남구",
    thumbnailUrl:
      "https://images.unsplash.com/photo-1504384308090-c894fdcc538d?w=400&h=300&fit=crop",
  },
};

export const ContentLengthComparison: Story = {
  args: {
    title: "",
    date: "",
  },
  render: () => (
    <VStack align="stretch" gap={6} maxW="560px">
      <VStack align="stretch" gap={3}>
        <Heading size="sm">한 줄 내용</Heading>
        <AnnouncementCard
          title="한 줄 요약 공지"
          content="간단한 안내 문구입니다."
          date="2025.11.01"
          source="서울특별시 강남구"
          thumbnailUrl="https://images.unsplash.com/photo-1498050108023-c5249f4df085?w=400&h=300&fit=crop"
        />
      </VStack>
      <VStack align="stretch" gap={3}>
        <Heading size="sm">두 줄 내용</Heading>
        <AnnouncementCard
          title="두 줄 안내 공지"
          content="이 공지는 안내 문구가 조금 더 길어서 두 줄로 표시됩니다. 카드의 제목과 날짜 간격은 동일하게 유지됩니다."
          date="2025.11.01"
          source="서울특별시 강남구"
          thumbnailUrl="https://images.unsplash.com/photo-1522199710521-72d69614c702?w=400&h=300&fit=crop"
        />
      </VStack>
    </VStack>
  ),
};


import { useState } from "react";
import {
  Box,
  Button,
  Heading,
  Text,
  VStack,
  HStack,
  Image,
} from "@chakra-ui/react";
import reactLogo from "./assets/react.svg";
import viteLogo from "/vite.svg";
import DetailPage from "./pages/detail/DetailPage";

function App() {
  const [count, setCount] = useState(0);
  const [showDetailPage, setShowDetailPage] = useState(false);

  if (showDetailPage) {
    return (
      <DetailPage
        id={1}
        title="부산 해운대 불꽃축제 2024"
        content={`부산 해운대에서 5월 1일부터 3일까지 불꽃축제가 개최됩니다.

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

문의: 부산시청 관광진흥과 (051-888-1234)`}
        date="2024년 3월 13일 오후 06:15"
        views={2101}
        category="이벤트"
        source={{
          id: 1,
          name: "부산시청",
          url: "https://www.busan.go.kr",
          regionCode: "KR-26",
        }}
        image={{
          src: "https://images.unsplash.com/photo-1470229722913-7c0e2dbbafd3?w=800&h=400&fit=crop",
          alt: "부산 해운대 불꽃축제 이미지",
        }}
        status="진행중"
        onBack={() => setShowDetailPage(false)}
        onViewAllPosts={() => console.log("전체 게시글 보기")}
      />
    );
  }

  return (
    <Box p={8} textAlign="center">
      <VStack gap={8}>
        <HStack gap={8}>
          <a href="https://vite.dev" target="_blank">
            <Image src={viteLogo} alt="Vite logo" w={16} h={16} />
          </a>
          <a href="https://react.dev" target="_blank">
            <Image src={reactLogo} alt="React logo" w={16} h={16} />
          </a>
        </HStack>

        <Heading size="xl">Vite + React + Chakra UI v3</Heading>

        <VStack gap={4}>
          <Button
            onClick={() => setCount((count) => count + 1)}
            colorPalette="brand"
            size="lg"
          >
            count is {count}
          </Button>
          <Button
            onClick={() => setShowDetailPage(true)}
            colorPalette="brand"
            size="lg"
          >
            DetailPage 보기
          </Button>
          <Text>
            Edit <Text as="code">src/App.tsx</Text> and save to test HMR
          </Text>
        </VStack>

        <Text color="gray.500">
          Click on the Vite and React logos to learn more
        </Text>
      </VStack>
    </Box>
  );
}

export default App;

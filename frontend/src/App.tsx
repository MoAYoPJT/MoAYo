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
import NavBar from "./components/NavBar";

function App() {
  const [count, setCount] = useState(0);

  return (
    <Box w="100%" minH="100vh">
      <NavBar />
      <Box p={8} textAlign="center" w="100%">
        {/* 스크롤 테스트를 위한 추가 콘텐츠 */}
        <VStack gap={4} mt={20}>
          <Heading size="lg">스크롤 테스트</Heading>
          <Text>
            네비게이션 바가 sticky 속성으로 상단에 고정되는지 확인해보세요.
          </Text>
          {Array.from({ length: 20 }, (_, i) => (
            <Box key={i} p={4} bg="gray.50" borderRadius="md" w="100%">
              <Text>콘텐츠 섹션 {i + 1}</Text>
              <Text fontSize="sm" color="gray.600">
                이 섹션들을 스크롤하면서 네비게이션 바가 상단에 고정되는지
                확인해보세요.
              </Text>
            </Box>
          ))}
        </VStack>
      </Box>
    </Box>
  );
}

export default App;

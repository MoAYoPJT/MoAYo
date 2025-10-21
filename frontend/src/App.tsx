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

function App() {
  const [count, setCount] = useState(0);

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

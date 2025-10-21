import { Box } from "@chakra-ui/react";
import NavBar from "./components/NavBar";
import TypographyDemoPage from "./components/TypographyDemoPage";

function App() {
  return (
    <Box w="100%" minH="100vh">
      <NavBar />
      <TypographyDemoPage />
    </Box>
  );
}

export default App;

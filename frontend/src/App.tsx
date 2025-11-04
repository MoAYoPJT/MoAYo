import { useEffect } from "react";
import { Box, Flex } from "@chakra-ui/react";
import { BrowserRouter } from "react-router-dom";
import NavBar from "./components/NavBar";
import AppRouter from "./routes/AppRouter";
import { useAuthStore } from "./stores/authStore";
import { Toaster } from "./components/ui/toaster";
import Footer from "./components/common/footer/Footer";


function App() {
  // 앱 시작 시 localStorage에서 토큰 복원
  useEffect(() => {
    useAuthStore.getState().initAuth();
  }, []);

  return (
    <BrowserRouter>
      <Flex direction="column" w="100%" minH="100vh" overflowX="hidden">
        <NavBar />
        <Box flex="1">
          <AppRouter />
        </Box>
        <Footer />
        <Toaster />
      </Flex>
    </BrowserRouter>
  );
}

export default App;

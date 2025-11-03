import { Box } from "@chakra-ui/react";
import { BrowserRouter } from "react-router-dom";
import { useEffect } from "react";
import NavBar from "./components/NavBar";
import AppRouter from "./routes/AppRouter";
import { Toaster } from "./components/ui/toaster";
import { useAuthStore } from "./stores/authStore";

function App() {
  // 앱 시작 시 localStorage에서 인증 정보 복원
  useEffect(() => {
    useAuthStore.getState().initAuth();
  }, []);

  return (
    <BrowserRouter>
      <Box w="100%" minH="100vh">
        <NavBar />
        <AppRouter />
        <Toaster />
      </Box>
    </BrowserRouter>
  );
}

export default App;

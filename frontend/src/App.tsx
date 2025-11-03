import { useEffect } from "react";
import { Box } from "@chakra-ui/react";
import { BrowserRouter } from "react-router-dom";
import NavBar from "./components/NavBar";
import AppRouter from "./routes/AppRouter";
import { useAuthStore } from "./stores/authStore";

function App() {
  // 앱 시작 시 localStorage에서 토큰 복원
  useEffect(() => {
    useAuthStore.getState().initAuth();
  }, []);

  return (
    <BrowserRouter>
      <Box w="100%" minH="100vh">
        <NavBar />
        <AppRouter />
      </Box>
    </BrowserRouter>
  );
}

export default App;

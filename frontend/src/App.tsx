import { Box } from "@chakra-ui/react";
import { BrowserRouter } from "react-router-dom";
import NavBar from "./components/NavBar";
import AppRouter from "./routes/AppRouter";

function App() {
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

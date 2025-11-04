import { Box } from '@chakra-ui/react';
import { BrowserRouter } from 'react-router-dom';
import NavBar from './components/NavBar';
import AppRouter from './routes/AppRouter';
import { Toaster } from './components/ui/toaster';

function App() {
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

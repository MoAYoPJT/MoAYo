import { Box, Text, VStack } from '@chakra-ui/react';
import { useLocation, useNavigate } from 'react-router-dom';

interface MenuItem {
  label: string;
  path: string;
}

const menuItems: MenuItem[] = [
  { label: '프로필 설정', path: '/mypage' },
  { label: '북마크된 글', path: '/mypage/bookmark' },
  { label: '키워드', path: '/mypage/keyword' },
  { label: '비밀번호 설정', path: '/mypage/password' },
];

const MyPageSidebar = () => {
  const location = useLocation();
  const navigate = useNavigate();

  return (
    <Box w="240px" bg="white" borderRight="1px" borderColor="gray.200" p={6}>
      <Text fontSize="xl" fontWeight="bold" mb={6}>
        마이페이지
      </Text>
      <VStack align="stretch" gap={2}>
        {menuItems.map((item) => {
          const isActive = location.pathname === item.path;
          return (
            <Text
              key={item.path}
              fontSize="sm"
              px={3}
              py={2}
              bg={isActive ? 'gray.100' : 'transparent'}
              borderRadius="md"
              cursor="pointer"
              _hover={{ bg: isActive ? 'gray.100' : 'gray.50' }}
              onClick={() => navigate(item.path)}
            >
              {item.label}
            </Text>
          );
        })}
      </VStack>
    </Box>
  );
};

export default MyPageSidebar;


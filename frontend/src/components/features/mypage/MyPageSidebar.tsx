import { Box, Text, VStack, Separator } from '@chakra-ui/react';
import { useLocation, useNavigate } from 'react-router-dom';

interface MenuItem {
  label: string;
  path: string;
}

interface MenuSection {
  title: string;
  items: MenuItem[];
}

const menuSections: MenuSection[] = [
  {
    title: '마이페이지',
    items: [
      { label: '프로필 설정', path: '/mypage' },
      { label: '북마크한 공지사항', path: '/mypage/bookmark' },
      { label: '키워드', path: '/mypage/keyword' },
      { label: '비밀번호 설정', path: '/mypage/password' },
    ],
  },
  {
    title: '커뮤니티',
    items: [{ label: '작성한 게시글', path: '/mypage/posts' }],
  },
];

const MyPageSidebar = () => {
  const location = useLocation();
  const navigate = useNavigate();

  return (
    <Box w="240px" bg="white" borderRight="1px" borderColor="gray.200" p={6}>
      <VStack align="stretch" gap={6}>
        {menuSections.map((section, sectionIndex) => (
          <VStack key={section.title} align="stretch" gap={2}>
            <Text fontSize="lg" fontWeight="bold">
              {section.title}
            </Text>
            <Separator borderColor="gray.400" borderWidth="1px" />
            <VStack align="stretch" gap={2}>
              {section.items.map((item) => {
                const isActive = location.pathname === item.path;
                return (
                  <Text
                    key={item.path}
                    fontSize="sm"
                    px={3}
                    py={2}
                    fontWeight={isActive ? 'bold' : 'normal'}
                    cursor="pointer"
                    onClick={() => navigate(item.path)}
                  >
                    {item.label}
                  </Text>
                );
              })}
            </VStack>
          </VStack>
        ))}
      </VStack>
    </Box>
  );
};

export default MyPageSidebar;


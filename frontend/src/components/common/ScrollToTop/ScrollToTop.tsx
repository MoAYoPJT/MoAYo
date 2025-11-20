import { useState, useEffect } from 'react';
import { IconButton, Icon } from '@chakra-ui/react';
import { useLocation } from 'react-router-dom';
import { FiChevronUp } from 'react-icons/fi';

const ScrollToTop = () => {
  const [isVisible, setIsVisible] = useState(false);
  const location = useLocation();

  // 마이페이지와 관리자 페이지는 제외
  const shouldShow =
    !location.pathname.startsWith('/mypage') &&
    !location.pathname.startsWith('/admin');

  useEffect(() => {
    const toggleVisibility = () => {
      // 스크롤이 300px 이상 내려갔을 때 버튼 표시
      if (window.scrollY > 300) {
        setIsVisible(true);
      } else {
        setIsVisible(false);
      }
    };

    window.addEventListener('scroll', toggleVisibility);

    return () => {
      window.removeEventListener('scroll', toggleVisibility);
    };
  }, []);

  const scrollToTop = () => {
    window.scrollTo({
      top: 0,
      behavior: 'smooth',
    });
  };

  if (!shouldShow || !isVisible) {
    return null;
  }

  return (
    <IconButton
      aria-label="맨 위로 스크롤"
      onClick={scrollToTop}
      position="fixed"
      bottom="24px"
      right="24px"
      zIndex={1000}
      size="lg"
      borderRadius="full"
      bg="white"
      border="1px solid"
      borderColor="gray.200"
      boxShadow="0 4px 12px rgba(0, 0, 0, 0.15), 0 2px 4px rgba(0, 0, 0, 0.1)"
      _hover={{
        transform: 'translateY(-2px)',
        boxShadow:
          '0 6px 16px rgba(0, 0, 0, 0.2), 0 4px 6px rgba(0, 0, 0, 0.15)',
        bg: 'gray.50',
      }}
      transition="all 0.2s"
    >
      <Icon color="brand.500" boxSize={5}>
        <FiChevronUp />
      </Icon>
    </IconButton>
  );
};

export default ScrollToTop;

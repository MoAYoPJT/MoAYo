import { useNavigate } from 'react-router-dom';
import { Box, Text, VStack, Container } from '@chakra-ui/react';
import BaseButton from '@/components/common/basebutton/BaseButton';

const CommunityPostNewPage = () => {
  const navigate = useNavigate();

  return (
    <Container maxW="4xl" pt={10} pb={28}>
      <VStack align="stretch" gap={6}>
        <Box textAlign="center" py={12}>
          <Text textStyle="heading-xl" mb={3}>
            게시글 작성
          </Text>
          <Text textStyle="body-md" color="gray.500" mb={4}>
            새로운 게시글을 작성하는 페이지입니다.
          </Text>
          <BaseButton
            w="auto"
            onClick={() => navigate('/community')}
          >
            목록으로 돌아가기
          </BaseButton>
        </Box>
      </VStack>
    </Container>
  );
};

export default CommunityPostNewPage;


import { useParams, useNavigate } from 'react-router-dom';
import { Box, Text, VStack, Container } from '@chakra-ui/react';
import BaseButton from '@/components/common/basebutton/BaseButton';

const CommunityPostDetailPage = () => {
  const { postId } = useParams<{ postId: string }>();
  const navigate = useNavigate();

  return (
    <Container maxW="4xl" pt={10} pb={28}>
      <VStack align="stretch" gap={6}>
        <Box textAlign="center" py={12}>
          <Text textStyle="heading-xl" mb={3}>
            게시글 상세
          </Text>
          <Text textStyle="body-md" color="gray.500" mb={4}>
            게시글 ID: {postId}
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

export default CommunityPostDetailPage;


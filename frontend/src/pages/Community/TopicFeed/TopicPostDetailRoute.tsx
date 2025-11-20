import { Box, Button, HStack, Text } from '@chakra-ui/react';
import { useNavigate } from 'react-router-dom';
import CommunityPostDetailPage from '@/pages/Community/Posts/Detail';

const TopicPostDetailRoute = () => {
  const navigate = useNavigate();

  return (
    <Box>
      <HStack justify="space-between" align="center" mb={4}>
        <Button
          size="sm"
          bg="transparent"
          color="gray.500"
          px={0}
          onClick={() => navigate('..')}
        >
          <HStack gap={1}>
            <Text>목록으로</Text>
          </HStack>
        </Button>
      </HStack>
      <CommunityPostDetailPage
        containerProps={{
          px: 0,
          pt: 0,
        }}
        showBackLink={false}
      />
    </Box>
  );
};

export default TopicPostDetailRoute;

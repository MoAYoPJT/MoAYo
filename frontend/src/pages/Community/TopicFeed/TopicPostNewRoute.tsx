import { Box, Button, HStack, Text } from '@chakra-ui/react';
import { useNavigate, useParams, useOutletContext } from 'react-router-dom';
import CommunityPostNewPage from '@/pages/Community/Posts/New';
import { type TopicFeedOutletContext } from './index';

const TopicPostNewRoute = () => {
  const navigate = useNavigate();
  const { topicId } = useParams<{ topicId: string }>();
  const { topic } = useOutletContext<TopicFeedOutletContext>();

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
      <CommunityPostNewPage
        containerProps={{
          px: 0,
          pt: 0,
        }}
        topicId={topicId ? Number(topicId) : null}
        topicName={topic?.name ?? null}
      />
    </Box>
  );
};

export default TopicPostNewRoute;


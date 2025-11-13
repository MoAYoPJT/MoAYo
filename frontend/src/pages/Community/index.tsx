import {
  Box,
  Flex,
  Image,
  Text,
  VStack,
  Spinner,
  Center,
} from '@chakra-ui/react';
import { Link } from 'react-router-dom';
import { useEffect, useMemo, useState } from 'react';
import PostListItem from '@/components/features/community/PostListItem';
import CommonPagination from '@/components/common/pagination/Pagination';
import HotTopicCard, {
  type HotTopicItem,
} from '@/components/features/community/HotTopicCard';
import MyTopicList from '@/components/features/community/MyTopicList';
import noTopicIllustration from '@/assets/imgs/no-topic.png';
import { COMMUNITY_TOPICS } from '@/constants/topics';
import {
  getMyCommunityTopics,
  type CommunityTopicResponse,
} from '@/api/communityTopics';

type CommunityPost = {
  id: number;
  username: string;
  title: string;
  content: string;
  likes_count: number;
  comments_count: number;
  created_at: string;
  profile_image_url?: string | null;
  image_url?: string | null;
  announcement_id?: number | null;
  announcement_title?: string | null;
  announcement_content?: string | null;
};

const mockPosts: CommunityPost[] = [];
const PAGE_SIZE = 10;
const TOTAL_COUNT = mockPosts.length;

const hotTopics: HotTopicItem[] = COMMUNITY_TOPICS.slice(0, 5).map((topic) => ({
  id: topic.id,
  name: topic.name,
  href: `/community?topic=${topic.id}`,
}));

const CommunityListPage = () => {
  const [currentPage, setCurrentPage] = useState(1);
  const [myTopics, setMyTopics] = useState<CommunityTopicResponse[]>([]);
  const [isMyTopicsLoading, setIsMyTopicsLoading] = useState(true);
  const [myTopicsError, setMyTopicsError] = useState<string | null>(null);

  useEffect(() => {
    const fetchMyTopics = async () => {
      try {
        setIsMyTopicsLoading(true);
        setMyTopicsError(null);
        const data = await getMyCommunityTopics();
        setMyTopics(data);
      } catch (error) {
        console.error('나의 토픽 조회 실패:', error);
        setMyTopics([]);
        setMyTopicsError('관심 토픽 정보를 불러오지 못했습니다.');
      } finally {
        setIsMyTopicsLoading(false);
      }
    };

    fetchMyTopics();
  }, []);

  const paginatedPosts = useMemo(() => {
    const start = (currentPage - 1) * PAGE_SIZE;
    const end = start + PAGE_SIZE;
    return mockPosts.slice(start, end);
  }, [currentPage]);

  return (
    <Box px="pageX" py={{ base: 8, md: 10 }}>
      <VStack align="stretch" gap={{ base: 6, md: 8 }}>
        <Flex align="center" gap="2" fontSize="sm" color="gray.400">
          <Link to="/" style={{ textDecoration: 'none' }}>
            <Text color="gray.500" _hover={{ color: 'gray.700' }}>
              홈
            </Text>
          </Link>
          <Text aria-hidden="true">&gt;</Text>
          <Link to="/community" style={{ textDecoration: 'none' }}>
            <Text color="gray.500" _hover={{ color: 'gray.700' }}>
              커뮤니티
            </Text>
          </Link>
        </Flex>

        <Flex
          align="flex-start"
          gap={{ base: 6, lg: 10 }}
          direction={{ base: 'column', lg: 'row' }}
        >
          <Box flex="1" minW="0">
            <VStack align="stretch" gap={{ base: 6, md: 8 }}>
              <Box>
                <Flex align="center" gap="3" mb="4">
                  <Text fontSize="lg" fontWeight="bold">
                    나의 TOPIC
                  </Text>
                  <Link
                    to="/community/topics"
                    style={{ textDecoration: 'none' }}
                  >
                    <Text fontSize="sm" color="gray.300" fontWeight="medium">
                      변경하기
                    </Text>
                  </Link>
                </Flex>

                {isMyTopicsLoading ? (
                  <Center py={10}>
                    <Spinner size="md" color="orange.400" />
                  </Center>
                ) : myTopics.length > 0 ? (
                  <MyTopicList topics={myTopics} />
                ) : (
                  <Box textAlign="center">
                    <VStack align="center" gap="0">
                      <Image
                        src={noTopicIllustration}
                        alt="선택한 토픽이 없을 때 안내"
                        boxSize={{ base: '120px', md: '160px' }}
                        objectFit="contain"
                        mb="3"
                      />
                      <Text fontSize="md" color="gray.600" fontWeight="medium">
                        앗! 선택한 TOPIC이 없어요
                      </Text>
                      <Text fontSize="sm" color="gray.500">
                        '변경하기'를 통해 관심있는 주제를 선택해보세요
                      </Text>
                    </VStack>
                    {myTopicsError && (
                      <Text mt={3} fontSize="sm" color="red.500">
                        {myTopicsError}
                      </Text>
                    )}
                  </Box>
                )}
              </Box>

              <Box>
                <Text fontSize="lg" fontWeight="bold" mb="4">
                  전체게시글
                </Text>
                <VStack align="stretch" gap="0">
                  {paginatedPosts.map((post, index) => {
                    const isLast = index === paginatedPosts.length - 1;

                    return (
                      <Box
                        key={post.id}
                        borderBottom={isLast ? 'none' : '1px solid'}
                        borderColor="gray.100"
                        py="2"
                      >
                        <PostListItem
                          nickname={post.username}
                          title={post.title}
                          body={post.content}
                          likeCount={post.likes_count}
                          commentCount={post.comments_count}
                          profileImageUrl={post.profile_image_url ?? undefined}
                          createdAt={post.created_at}
                          thumbnailUrl={post.image_url ?? undefined}
                          announcementId={post.announcement_id ?? undefined}
                          announcementTitle={
                            post.announcement_title ?? undefined
                          }
                          announcementContent={
                            post.announcement_content ?? undefined
                          }
                        />
                      </Box>
                    );
                  })}
                </VStack>

                <Flex justify="center" mt="6">
                  <CommonPagination
                    count={TOTAL_COUNT}
                    pageSize={PAGE_SIZE}
                    page={currentPage}
                    onPageChange={setCurrentPage}
                  />
                </Flex>
              </Box>
            </VStack>
          </Box>

          <Box
            w={{ base: 'full', lg: '320px' }}
            position={{ lg: 'sticky' }}
            top={{ lg: '100px' }}
            alignSelf={{ base: 'stretch', lg: 'flex-start' }}
          >
            <HotTopicCard topics={hotTopics} />
          </Box>
        </Flex>
      </VStack>
    </Box>
  );
};

export default CommunityListPage;

import { Box, Flex, Image, Text, VStack } from '@chakra-ui/react';
import { Link } from 'react-router-dom';
import { useMemo, useState } from 'react';
import PostListItem from '@/components/features/community/PostListItem';
import CommonPagination from '@/components/common/pagination/Pagination';
import HotTopicCard, {
  type HotTopicItem,
} from '@/components/features/community/HotTopicCard';
import noTopicIllustration from '@/assets/imgs/no-topic.png';

const mockPostsResponse = {
  posts: [
    {
      id: 1,
      topic_id: 3,
      user_id: 7,
      title: '요즘 오픽 응시료 지원하는 프로그램 많음',
      content: `나도 방금 서울시 청년지원센터 통해서 신청했는데 응시료 10퍼 할인됨 개꿀
요즘 지역마다 청년지원센터, 일자리카페, 고용센터 같은데에서
오픽 말고도 한국사처럼 자격증 시험비 지원하는 경우 많으니까 다들 잘 알아봐 ㅎㅎ`,
      image_url:
        'https://images.unsplash.com/photo-1521737604893-d14cc237f11d?auto=format&fit=crop&w=320&h=320&q=80',
      created_at: new Date(Date.now() - 1000 * 60 * 5).toISOString(),
      likes_count: 23,
      comments_count: 5,
      views_count: 128,
      is_notice: false,
      is_edited: true,
      username: '최강미니언밥피자',
      profile_image_url:
        'https://images.unsplash.com/photo-1535713875002-d1d0cf377fde?auto=format&fit=crop&w=120&h=120&q=80',
      topic_name: '취업/진로',
      announcement_id: null,
      announcement_title: null,
      announcement_content: null,
    },
    {
      id: 2,
      topic_id: 5,
      user_id: 11,
      title: '오픽 어떻게 준비했어?',
      content: `오픽 다들 몇 점까지가 취업에 영향 간다고 생각해?
시험 준비 루틴 공유해주면 고마워요!`,
      image_url:
        'https://images.unsplash.com/photo-1517248135467-4c7edcad34c4?auto=format&fit=crop&w=320&h=320&q=80',
      created_at: new Date(Date.now() - 1000 * 60 * 60 * 3).toISOString(),
      likes_count: 8,
      comments_count: 16,
      views_count: 75,
      is_notice: false,
      is_edited: false,
      username: '서울살아요',
      profile_image_url:
        'https://images.unsplash.com/photo-1521572267360-ee0c2909d518?auto=format&fit=crop&w=120&h=120&q=80',
      topic_name: '어학',
      announcement_id: 45,
      announcement_title: '2025 강남구 일자리 박람회 개최',
      announcement_content:
        '2025년 3월 강남구청에서 열리는 일자리 박람회에 대한 안내입니다.',
    },
    {
      id: 3,
      topic_id: 4,
      user_id: 4,
      title: '디지털 노마드 카페 추천',
      content: `강남역 근처에서 조용하게 작업할 수 있는 카페 추천받아요.
콘센트 많고 인터넷 빠른 곳이면 최고!`,
      image_url:
        'https://images.unsplash.com/photo-1504384308090-c894fdcc538d?auto=format&fit=crop&w=320&h=320&q=80',
      created_at: new Date(Date.now() - 1000 * 60 * 60 * 6).toISOString(),
      likes_count: 15,
      comments_count: 9,
      views_count: 210,
      is_notice: false,
      is_edited: false,
      username: '코딩하는토끼',
      profile_image_url:
        'https://images.unsplash.com/photo-1494790108377-be9c29b29330?auto=format&fit=crop&w=120&h=120&q=80',
      topic_name: '생활/정보',
      announcement_id: null,
      announcement_title: null,
      announcement_content: null,
    },
    {
      id: 4,
      topic_id: 2,
      user_id: 9,
      title: '24일 연차 쓰고 여행 가려는데',
      content: `24일 연차 쓰고 근교 여행 가고 싶은데 추천지 있을까요?
당일치기 또는 1박2일 코스로 알려주세요!`,
      image_url:
        'https://images.unsplash.com/photo-1500530855697-b586d89ba3ee?auto=format&fit=crop&w=320&h=320&q=80',
      created_at: new Date(Date.now() - 1000 * 60 * 60 * 12).toISOString(),
      likes_count: 5,
      comments_count: 12,
      views_count: 60,
      is_notice: false,
      is_edited: true,
      username: '여행러버',
      profile_image_url:
        'https://images.unsplash.com/photo-1524504388940-b1c1722653e1?auto=format&fit=crop&w=120&h=120&q=80',
      topic_name: '여행',
      announcement_id: null,
      announcement_title: null,
      announcement_content: null,
    },
    {
      id: 5,
      topic_id: 1,
      user_id: 15,
      title: '포트폴리오 첨삭 받을 곳 있을까요?',
      content: `디자인 포트폴리오 첨삭 받을만한 온라인 커뮤니티나 서비스 추천 부탁드립니다.
유료도 상관 없어요.`,
      image_url:
        'https://images.unsplash.com/photo-1521737604893-d14cc237f11d?auto=format&fit=crop&w=320&h=320&q=80',
      created_at: new Date(Date.now() - 1000 * 60 * 60 * 24).toISOString(),
      likes_count: 30,
      comments_count: 21,
      views_count: 301,
      is_notice: false,
      is_edited: false,
      username: '디자인하는고래',
      profile_image_url:
        'https://images.unsplash.com/photo-1524504388940-b1c1722653e1?auto=format&fit=crop&w=120&h=120&q=80',
      topic_name: '취업/진로',
      announcement_id: null,
      announcement_title: null,
      announcement_content: null,
    },
    {
      id: 6,
      topic_id: 6,
      user_id: 20,
      title: '부업으로 추천할만한 것 있나요?',
      content: `퇴근 후에 할 수 있는 부업 아이디어 공유 부탁해요.
블로그나 유튜브 말고 새로운 거 하고 싶은데...`,
      image_url:
        'https://images.unsplash.com/photo-1522202176988-66273c2fd55f?auto=format&fit=crop&w=320&h=320&q=80',
      created_at: new Date(Date.now() - 1000 * 60 * 60 * 30).toISOString(),
      likes_count: 12,
      comments_count: 18,
      views_count: 110,
      is_notice: false,
      is_edited: false,
      username: '슬기로운직장인',
      profile_image_url:
        'https://images.unsplash.com/photo-1544723795-3fb6469f5b39?auto=format&fit=crop&w=120&h=120&q=80',
      topic_name: '재테크',
      announcement_id: null,
      announcement_title: null,
      announcement_content: null,
    },
    {
      id: 7,
      topic_id: 8,
      user_id: 18,
      title: '올해는 헬스 꾸준히 하기',
      content: `헬스장 등록하고 3일 만에 안 가는 사람 여기 있습니다...
꾸준히 다니는 분들 동기부여 팁 좀 주세요!`,
      image_url:
        'https://images.unsplash.com/photo-1546483875-ad9014c88eba?auto=format&fit=crop&w=320&h=320&q=80',
      created_at: new Date(Date.now() - 1000 * 60 * 60 * 50).toISOString(),
      likes_count: 19,
      comments_count: 14,
      views_count: 145,
      is_notice: false,
      is_edited: false,
      username: '헬린이탈출',
      profile_image_url:
        'https://images.unsplash.com/photo-1506089676908-3592f7389d4d?auto=format&fit=crop&w=120&h=120&q=80',
      topic_name: '건강/운동',
      announcement_id: null,
      announcement_title: null,
      announcement_content: null,
    },
    {
      id: 8,
      topic_id: 9,
      user_id: 22,
      title: '반려동물 동반 가능한 카페 추천',
      content: `서울에서 반려견이랑 함께 갈 수 있는 예쁜 카페 아시는 분?
주차 가능한 곳이면 더 좋아요.`,
      image_url:
        'https://images.unsplash.com/photo-1517423440428-a5a00ad493e8?auto=format&fit=crop&w=320&h=320&q=80',
      created_at: new Date(Date.now() - 1000 * 60 * 60 * 70).toISOString(),
      likes_count: 17,
      comments_count: 10,
      views_count: 98,
      is_notice: false,
      is_edited: false,
      username: '댕댕이집사',
      profile_image_url:
        'https://images.unsplash.com/photo-1544723795-3fb6469f5b39?auto=format&fit=crop&w=120&h=120&q=80',
      topic_name: '반려동물',
      announcement_id: null,
      announcement_title: null,
      announcement_content: null,
    },
    {
      id: 9,
      topic_id: 10,
      user_id: 25,
      title: '영화 동호회 모집합니다',
      content: `매주 토요일에 모여서 영화 보고 이야기 나누는 동호회입니다.
관심 있는 분들은 댓글 주세요!`,
      image_url:
        'https://images.unsplash.com/photo-1478720568477-152d9b164e26?auto=format&fit=crop&w=320&h=320&q=80',
      created_at: new Date(Date.now() - 1000 * 60 * 60 * 90).toISOString(),
      likes_count: 9,
      comments_count: 7,
      views_count: 64,
      is_notice: true,
      is_edited: false,
      username: '시네필',
      profile_image_url:
        'https://images.unsplash.com/photo-1517841905240-472988babdf9?auto=format&fit=crop&w=120&h=120&q=80',
      topic_name: '취미/모임',
      announcement_id: null,
      announcement_title: null,
      announcement_content: null,
    },
    {
      id: 10,
      topic_id: 2,
      user_id: 13,
      title: '주말에 가볍게 등산 갈 사람!',
      content: `북한산 가볍게 등반할 사람 구합니다.
초보도 환영해요. 준비물은 간단한 간식과 물이면 충분!`,
      image_url:
        'https://images.unsplash.com/photo-1500530855697-b586d89ba3ee?auto=format&fit=crop&w=320&h=320&q=80',
      created_at: new Date(Date.now() - 1000 * 60 * 60 * 110).toISOString(),
      likes_count: 11,
      comments_count: 6,
      views_count: 87,
      is_notice: false,
      is_edited: false,
      username: '산타는여자',
      profile_image_url:
        'https://images.unsplash.com/photo-1507003211169-0a1dd7228f2d?auto=format&fit=crop&w=120&h=120&q=80',
      topic_name: '여행',
      announcement_id: null,
      announcement_title: null,
      announcement_content: null,
    },
  ],
  meta: {
    page: 1,
    page_size: 10,
    total: 36,
  },
};

const PAGE_SIZE = mockPostsResponse.meta.page_size;
const TOTAL_COUNT = mockPostsResponse.meta.total;
const mockPosts = mockPostsResponse.posts;

const hotTopics: HotTopicItem[] = [
  { id: 1, name: '임신/출산/육아', href: '/community?topic=parenting' },
  { id: 2, name: '취업준비생', href: '/community?topic=career' },
  { id: 3, name: '문화/예술', href: '/community?topic=culture' },
  { id: 4, name: '취미', href: '/community?topic=hobby' },
  { id: 5, name: '건강/의료', href: '/community?topic=health' },
];

const CommunityListPage = () => {
  const [currentPage, setCurrentPage] = useState(mockPostsResponse.meta.page);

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
                </Box>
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

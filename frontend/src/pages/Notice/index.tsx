import { Box, Text, Heading, Stack, VStack } from "@chakra-ui/react";
import { useState, useEffect } from "react";
import { useNavigate } from "react-router-dom";
import AnnouncementCard from "@/components/common/card/AnnouncementCard";
import { getAllNotices, type MainItem } from "@/mocks/api";

const NoticeListPage = () => {
  const navigate = useNavigate();
  const [notices, setNotices] = useState<MainItem[]>([]);
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    const fetchNotices = async () => {
      try {
        setIsLoading(true);
        const data = await getAllNotices();
        setNotices(data);
      } catch (error) {
        console.error("공지사항 로드 실패:", error);
        setNotices([]);
      } finally {
        setIsLoading(false);
      }
    };

    fetchNotices();
  }, []);

  const formatDate = (isoDate: string): string => {
    const date = new Date(isoDate);
    const year = date.getFullYear();
    const month = String(date.getMonth() + 1).padStart(2, "0");
    const day = String(date.getDate()).padStart(2, "0");
    return `${year}.${month}.${day}`;
  };

  if (isLoading) {
    return (
      <Box px="pageX" py={12} textAlign="center">
        <Heading textStyle="heading-xl" mb={3}>
          공지사항을 불러오는 중이에요
        </Heading>
        <Text textStyle="body-md" color="gray.600">
          최신 공지사항을 준비하고 있어요. 잠시만 기다려 주세요.
        </Text>
      </Box>
    );
  }

  return (
    <Box px="pageX" py={{ base: 10, md: 12 }}>
      <VStack align="stretch" gap={{ base: 8, md: 10 }}>
        {/* 헤더 */}
        <Box>
          <Heading textStyle="heading-xl" mb={2}>
            관내 주요 공지사항
          </Heading>
          <Text textStyle="body-md" color="gray.600">
            지역 최신 공지사항을 한눈에 확인해 보세요.
          </Text>
        </Box>

        {/* 공지사항 목록 */}
        <Stack gap={4}>
          {notices.map((notice) => (
            <AnnouncementCard
              key={notice.id}
              title={notice.title}
              content={notice.content_text}
              date={formatDate(notice.posted_at)}
              source={notice.location}
              thumbnailUrl={notice.thumbnail_url}
              onClick={() => navigate(`/notice/${notice.id}`)}
            />
          ))}
        </Stack>

        {notices.length === 0 && (
          <Box textAlign="center" py={12}>
            <Text textStyle="body-md" color="gray.500">
              등록된 공지사항이 없습니다.
            </Text>
          </Box>
        )}
      </VStack>
    </Box>
  );
};

export default NoticeListPage;

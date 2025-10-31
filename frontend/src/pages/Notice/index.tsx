import { Box, Text, Heading, Stack, VStack, Separator } from "@chakra-ui/react";
import { useState, useEffect } from "react";
import { useNavigate } from "react-router-dom";
import AnnouncementCard from "@/components/common/card/AnnouncementCard";
import { getAllNotices, type NoticeListItem } from "@/mocks/api";
import BannerSection from "@/components/common/section/BannerSection";

const NoticeListPage = () => {
  const navigate = useNavigate();
  const [notices, setNotices] = useState<NoticeListItem[]>([]);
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
    <Box px="pageX">
      <VStack align="stretch" gap={{ base: 8, md: 10 }}>
        {/* 배너 - 페이지 패딩 제거하여 전체 너비 */}
        <Box mx="-pageX">
          <BannerSection
            title="우리 동네 소식,"
            highlight={
              <>
                <Box as="span" fontWeight="800">
                  여기서 한번에
                </Box>{" "}
                확인하세요
              </>
            }
            description="지자체와 주민센터의 소식을 이곳에서 쉽고 빠르게 만나볼 수 있습니다."
          />
        </Box>

        {/* 공지사항 목록 */}
        <Stack gap={4}>
          {notices.map((notice, index) => (
            <Box key={notice.id}>
              <AnnouncementCard
                title={notice.title}
                content={notice.summary}
                date={formatDate(notice.posted_at)}
                source={notice.location}
                thumbnailUrl={notice.thumbnail_url || ""}
                onClick={() => navigate(`/notice/${notice.id}`)}
              />
              {index !== notices.length - 1 && (
                <Separator my={4} borderColor="gray.200" />
              )}
            </Box>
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

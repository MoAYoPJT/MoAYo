import { Box, Text, Heading } from "@chakra-ui/react";

const NoticeListPage = () => {
  return (
    <Box p={8}>
      <Heading textStyle="heading-xl" mb={4}>
        공지사항
      </Heading>
      <Text textStyle="body-md">공지사항 목록 페이지입니다.</Text>
    </Box>
  );
};

export default NoticeListPage;

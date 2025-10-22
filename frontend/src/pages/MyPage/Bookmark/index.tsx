import { Box, Text, Heading } from "@chakra-ui/react";

const BookmarkPage = () => {
  return (
    <Box p={8}>
      <Heading textStyle="heading-xl" mb={4}>
        북마크
      </Heading>
      <Text textStyle="body-md">북마크 페이지입니다.</Text>
    </Box>
  );
};

export default BookmarkPage;

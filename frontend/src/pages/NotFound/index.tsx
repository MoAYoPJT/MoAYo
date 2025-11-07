import { Box, Text, Heading } from "@chakra-ui/react";

const NotFoundPage = () => {
  return (
    <Box p={8} textAlign="center">
      <Heading textStyle="heading-xl" mb={4}>
        404 Not Found
      </Heading>
      <Text textStyle="body-md">페이지를 찾을 수 없습니다.</Text>
    </Box>
  );
};

export default NotFoundPage;

import { Box, Text, Heading } from "@chakra-ui/react";

const MainPage = () => {
  return (
    <Box p={8}>
      <Heading textStyle="heading-xl" mb={4}>
        메인 페이지
      </Heading>
      <Text textStyle="body-md">메인 페이지입니다.</Text>
    </Box>
  );
};

export default MainPage;

import { Box, Text, Heading } from "@chakra-ui/react";

const MyPageHome = () => {
  return (
    <Box p={8}>
      <Heading textStyle="heading-xl" mb={4}>
        마이페이지
      </Heading>
      <Text textStyle="body-md">마이페이지 홈입니다.</Text>
    </Box>
  );
};

export default MyPageHome;

import { Box, Flex } from "@chakra-ui/react";
import { Outlet } from "react-router-dom";
import AdminSidebar from "./AdminSidebar";

const AdminLayout = () => {
  return (
    <Flex minH="100vh">
      {/* 사이드바 */}
      <AdminSidebar />

      {/* 메인 콘텐츠 영역 */}
      <Box flex="1" bg="white">
        <Outlet /> {/* 중첩된 라우트의 내용이 여기에 렌더링됩니다 */}
      </Box>
    </Flex>
  );
};

export default AdminLayout;

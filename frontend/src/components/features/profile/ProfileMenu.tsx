import { useState } from "react";
import { Menu, Portal, HStack, Text, Icon } from "@chakra-ui/react";
import BaseButton from "@/components/common/basebutton/BaseButton";
import { LuChevronDown, LuChevronUp } from "react-icons/lu";

export interface ProfileMenuProps {
  username: string;
  onClickMyPage?: () => void;
  onClickBookmark?: () => void;
  onClickKeyword?: () => void;
  onClickAdmin?: () => void;
  onLogout?: () => void;
}

const ProfileMenu = ({
  username,
  onClickMyPage,
  onClickBookmark,
  onClickKeyword,
  onClickAdmin,
  onLogout,
}: ProfileMenuProps) => {
  const [isOpen, setIsOpen] = useState(false);

  return (
    <Menu.Root
      positioning={{ placement: "bottom" }}
      onOpenChange={(details) => setIsOpen(details.open)}
    >
      <Menu.Trigger asChild>
        <BaseButton
          bg="transparent"
          w="auto"
          variant="ghost"
          border="none"
          borderWidth="0"
          borderColor="transparent"
          outline="none"
          focusRing="none"
          _hover={{ bg: "transparent", borderColor: "transparent" }}
          _active={{ bg: "gray.100", borderColor: "transparent" }}
          _focus={{
            boxShadow: "none",
            borderColor: "transparent",
            outline: "none",
          }}
          _focusVisible={{
            boxShadow: "none",
            borderColor: "transparent",
            outline: "none",
          }}
          boxShadow="none"
        >
          <HStack gap="2">
            <Text color="black">{username} 님</Text>
            <Icon
              as={isOpen ? LuChevronUp : LuChevronDown}
              color="gray.600"
              boxSize={4}
            />
          </HStack>
        </BaseButton>
      </Menu.Trigger>

      <Portal>
        <Menu.Positioner>
          <Menu.Content border="none" borderColor="transparent" boxShadow="lg">
            <Menu.Item
              value="mypage"
              onClick={onClickMyPage}
              border="none"
              borderColor="transparent"
              _hover={{ borderColor: "transparent" }}
              _active={{ borderColor: "transparent" }}
            >
              마이페이지
            </Menu.Item>
            <Menu.Item
              value="bookmark"
              onClick={onClickBookmark}
              border="none"
              borderColor="transparent"
              _hover={{ borderColor: "transparent" }}
              _active={{ borderColor: "transparent" }}
            >
              북마크
            </Menu.Item>
            <Menu.Item
              value="keyword"
              onClick={onClickKeyword}
              border="none"
              borderColor="transparent"
              _hover={{ borderColor: "transparent" }}
              _active={{ borderColor: "transparent" }}
            >
              키워드
            </Menu.Item>
            {onClickAdmin && (
              <Menu.Item
                value="admin"
                onClick={onClickAdmin}
                border="none"
                borderColor="transparent"
                _hover={{ borderColor: "transparent" }}
                _active={{ borderColor: "transparent" }}
              >
                관리자
              </Menu.Item>
            )}
            <Menu.Item
              value="logout"
              onClick={onLogout}
              color="red.500"
              border="none"
              borderColor="transparent"
              _hover={{ borderColor: "transparent" }}
              _active={{ borderColor: "transparent" }}
            >
              로그아웃
            </Menu.Item>
          </Menu.Content>
        </Menu.Positioner>
      </Portal>
    </Menu.Root>
  );
};

export default ProfileMenu;

import { forwardRef } from "react";
import { Box, Text } from "@chakra-ui/react";
import { FiArrowRight } from "react-icons/fi";
import BaseButton from "../../basebutton/BaseButton";
import type { BaseButtonProps } from "../../basebutton/BaseButton";

export interface MoreButtonProps extends Omit<BaseButtonProps, "children"> {
  /** 버튼 텍스트 */
  label?: string;
  /** 클릭 핸들러 */
  onClick?: () => void;
  /** 아이콘 원 배경색 */
  iconBg?: string;
  /** 아이콘 색상 */
  iconColor?: string;
}

const MoreButton = forwardRef<HTMLButtonElement, MoreButtonProps>(
  ({ label = "더 보기", onClick, iconBg = "black", iconColor = "white", ...rest }, ref) => {
    return (
      <BaseButton
        ref={ref}
        w="auto"
        px={4}
        size="sm"
        bg="transparent"
        color="black"
        border="none"
        boxShadow="none"
        _hover={{ opacity: 0.7 }}
        display="flex"
        alignItems="center"
        gap={2}
        onClick={onClick}
        {...rest}
      >
        <Text fontSize="md" fontWeight="semibold">
          {label}
        </Text>
        <Box
          as="span"
          display="flex"
          alignItems="center"
          justifyContent="center"
          bg={iconBg}
          borderRadius="full"
          w="32px"
          h="32px"
          color={iconColor}
        >
          <FiArrowRight size={16} />
        </Box>
      </BaseButton>
    );
  }
);

MoreButton.displayName = "MoreButton";

export default MoreButton;

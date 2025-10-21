// LongButton.tsx

import { forwardRef } from "react";

import { Button } from "@chakra-ui/react";

import type { ButtonProps } from "@chakra-ui/react";

export type BaseButtonProps = Omit<
  ButtonProps,
  "variant" | "colorPalette" | "colorScheme"
>;

const BaseButton = forwardRef<HTMLButtonElement, BaseButtonProps>(
  ({ children = "확인", ...rest }, ref) => {
    return (
      <Button
        ref={ref}
        w="full"
        size="lg"
        bg="blue.500"
        color="white"
        textStyle="body_sm"
        rounded="md"
        _hover={{ bg: "blue.600" }}
        _active={{ bg: "blue.700" }}
        _disabled={{ opacity: 0.5, cursor: "not-allowed", bg: "gray.300" }}
        {...rest}
      >
        {children}
      </Button>
    );
  }
);

BaseButton.displayName = "BaseButton";

export default BaseButton;

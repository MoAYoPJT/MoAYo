// LongButton.tsx

import { forwardRef } from "react";

import { Button } from "@chakra-ui/react";

import type { ButtonProps } from "@chakra-ui/react";

export type BaseButtonProps = Omit<
  ButtonProps,
  "variant" | "colorPalette" | "colorScheme"
> & {
  variant?: "primary" | "secondary" | "outline" | "ghost";
  colorPalette?: "brand" | "gray";
};

const BaseButton = forwardRef<HTMLButtonElement, BaseButtonProps>(
  (
    {
      children = "확인",
      variant = "primary",
      colorPalette = "brand",
      size = "lg",
      w = "full",
      ...rest
    },
    ref
  ) => {
    // 색상 팔레트별 설정
    const getColorConfig = (palette: string) => {
      switch (palette) {
        case "brand":
          return {
            bg: "brand.500",
            color: "white",
            _hover: { bg: "brand.600" },
            _active: { bg: "brand.700" },
            _disabled: { bg: "brand.200" },
          };
        case "gray":
          return {
            bg: "gray.500",
            color: "white",
            _hover: { bg: "gray.600" },
            _active: { bg: "gray.700" },
            _disabled: { bg: "gray.200" },
          };
        default:
          return {
            bg: "brand.500",
            color: "white",
            _hover: { bg: "brand.600" },
            _active: { bg: "brand.700" },
            _disabled: { bg: "brand.200" },
          };
      }
    };

    // variant별 설정
    const getVariantConfig = (variant: string) => {
      switch (variant) {
        case "primary":
          return getColorConfig(colorPalette);
        case "secondary":
          return {
            bg: "transparent",
            color: `${colorPalette}.500`,
            border: `1px solid`,
            borderColor: `${colorPalette}.500`,
            _hover: { bg: `${colorPalette}.50` },
            _active: { bg: `${colorPalette}.100` },
            _disabled: { bg: "gray.100", color: "gray.400" },
          };
        case "outline":
          return {
            bg: "transparent",
            color: `${colorPalette}.500`,
            border: `1px solid`,
            borderColor: `${colorPalette}.300`,
            _hover: { bg: `${colorPalette}.50` },
            _active: { bg: `${colorPalette}.100` },
            _disabled: { bg: "gray.100", color: "gray.400" },
          };
        case "ghost":
          return {
            bg: "transparent",
            color: `${colorPalette}.500`,
            _hover: { bg: `${colorPalette}.50` },
            _active: { bg: `${colorPalette}.100` },
            _disabled: { bg: "transparent", color: "gray.400" },
          };
        default:
          return getColorConfig(colorPalette);
      }
    };

    const colorConfig = getVariantConfig(variant);

    const { _disabled, ...colorProps } = colorConfig;

    return (
      <Button
        ref={ref}
        w={w}
        size={size}
        textStyle="body_sm"
        rounded="md"
        _disabled={{ opacity: 0.5, cursor: "not-allowed", ..._disabled }}
        {...colorProps}
        {...rest}
      >
        {children}
      </Button>
    );
  }
);

BaseButton.displayName = "BaseButton";

export default BaseButton;

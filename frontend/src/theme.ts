import { createSystem, defaultConfig, defineConfig } from "@chakra-ui/react";
import { typographyTokens } from "./typograpy";

const config = defineConfig({
  theme: {
    tokens: {
      colors: {
        brand: {
          50: { value: "#e6f2ff" },
          100: { value: "#bfdeff" },
          200: { value: "#99caff" },
          300: { value: "#73b6ff" },
          400: { value: "#4da2ff" },
          500: { value: "#268eff" },
          600: { value: "#1f7ae6" },
          700: { value: "#1966cc" },
          800: { value: "#1352b3" },
          900: { value: "#0d3e99" },
          950: { value: "#001a33" },
        },
      },
      spacing: {
        pageX: { value: "40px" }, // 페이지 좌우 패딩
      },
      ...typographyTokens,
    },
    textStyles: typographyTokens.textStyles,
    semanticTokens: {
      colors: {
        brand: {
          solid: { value: "{colors.brand.500}" },
          contrast: { value: "{colors.brand.100}" },
          fg: {
            value: {
              _light: "{colors.brand.700}",
              _dark: "{colors.brand.300}",
            },
          },
          muted: { value: "{colors.brand.100}" },
          subtle: { value: "{colors.brand.200}" },
          emphasized: { value: "{colors.brand.300}" },
          focusRing: { value: "{colors.brand.500}" },
        },
      },
    },
  },
});

export const system = createSystem(defaultConfig, config);

import { createSystem, defaultConfig, defineConfig } from '@chakra-ui/react';
import { typographyTokens } from './typograpy';

const config = defineConfig({
  globalCss: {
    ':where(button, button:focus, button:focus-visible, button:focus-within, a, a:focus, a:focus-visible, a:focus-within)':
      {
        outline: 'none !important',
        boxShadow: 'none !important',
      },
  },
  theme: {
    tokens: {
      colors: {
        brand: {
          50: { value: '#fff2ec' },
          100: { value: '#ffe8db' },
          200: { value: '#ffd5c0' },
          300: { value: '#ffb999' },
          400: { value: '#ff9364' },
          500: { value: '#ff6600' },
          600: { value: '#e14d00' },
          700: { value: '#b93901' },
          800: { value: '#862b00' },
          900: { value: '#471601' },
        },
      },
      spacing: {
        pageX: { value: '40px' }, // 페이지 좌우 패딩
      },
      ...typographyTokens,
    },
    textStyles: typographyTokens.textStyles,
    semanticTokens: {
      colors: {
        brand: {
          solid: { value: '{colors.brand.500}' },
          contrast: { value: '{colors.brand.100}' },
          fg: {
            value: {
              _light: '{colors.brand.700}',
              _dark: '{colors.brand.300}',
            },
          },
          muted: { value: '{colors.brand.100}' },
          subtle: { value: '{colors.brand.200}' },
          emphasized: { value: '{colors.brand.300}' },
          focusRing: { value: '{colors.brand.500}' },
        },
      },
    },
  },
});

export const system = createSystem(defaultConfig, config);

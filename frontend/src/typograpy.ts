// theme/typography.ts - Chakra UI v3용 타이포그래피 토큰

export const typographyTokens = {
  textStyles: {
    // Display
    "display-lg": {
      value: {
        fontSize: "48px",
        lineHeight: "130%",
        fontWeight: 700,
        letterSpacing: "-0.02em",
      },
    },

    // Hero
    "hero-xl": {
      value: {
        fontSize: "40px",
        lineHeight: "135%",
        fontWeight: 700,
        letterSpacing: "-0.01em",
      },
    },

    // Heading
    "heading-xl": {
      value: {
        fontSize: "32px",
        lineHeight: "140%",
        fontWeight: 700,
      },
    },
    "heading-lg": {
      value: {
        fontSize: "28px",
        lineHeight: "145%",
        fontWeight: 600,
      },
    },
    "heading-md": {
      value: {
        fontSize: "20px",
        lineHeight: "150%",
        fontWeight: 600,
      },
    },
    "heading-sm": {
      value: {
        fontSize: "18px",
        lineHeight: "150%",
        fontWeight: 600,
      },
    },

    // Body
    "body-lg": {
      value: {
        fontSize: "18px",
        lineHeight: "160%",
        fontWeight: 500,
      },
    },
    "body-md": {
      value: {
        fontSize: "16px",
        lineHeight: "160%",
        fontWeight: 400,
      },
    },
    "body-sm": {
      value: {
        fontSize: "14px",
        lineHeight: "160%",
        fontWeight: 400,
      },
    },

    // Caption
    "caption-lg": {
      value: {
        fontSize: "13px",
        lineHeight: "150%",
        fontWeight: 400,
      },
    },
    "caption-sm": {
      value: {
        fontSize: "12px",
        lineHeight: "150%",
        fontWeight: 400,
      },
    },

    // Button
    "button-lg": {
      value: {
        fontSize: "16px",
        lineHeight: "100%",
        fontWeight: 600,
      },
    },
    "button-md": {
      value: {
        fontSize: "14px",
        lineHeight: "100%",
        fontWeight: 600,
      },
    },

    // Badge
    "badge-md": {
      value: {
        fontSize: "12px",
        lineHeight: "100%",
        fontWeight: 500,
      },
    },
    "badge-sm": {
      value: {
        fontSize: "10px",
        lineHeight: "100%",
        fontWeight: 500,
      },
    },
  },
} as const;

// TypeScript 타입
export type TextStyleKey = keyof typeof typographyTokens.textStyles;

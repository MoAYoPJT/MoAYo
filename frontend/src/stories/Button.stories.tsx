import React from "react";
import type { Meta, StoryObj } from "@storybook/react";
import { Button, Box, VStack, HStack, Text, Heading } from "@chakra-ui/react";

const meta: Meta<typeof Button> = {
  title: "Example/Button",
  component: Button,
  parameters: {
    layout: "centered",
  },
  tags: ["autodocs"],
  argTypes: {
    colorPalette: {
      control: { type: "select" },
      options: ["blue", "green", "red", "brand", "gray"],
    },
    size: {
      control: { type: "select" },
      options: ["xs", "sm", "md", "lg", "xl"],
    },
    variant: {
      control: { type: "select" },
      options: ["solid", "outline", "ghost", "plain"],
    },
  },
};

export default meta;
type Story = StoryObj<typeof meta>;

export const Default: Story = {
  args: {
    children: "Button",
  },
};

export const Brand: Story = {
  args: {
    children: "Brand Button",
    colorPalette: "brand",
  },
};

export const Sizes: Story = {
  render: () => (
    <VStack gap={4}>
      <Button size="xs">Extra Small</Button>
      <Button size="sm">Small</Button>
      <Button size="md">Medium</Button>
      <Button size="lg">Large</Button>
      <Button size="xl">Extra Large</Button>
    </VStack>
  ),
};

export const Variants: Story = {
  render: () => (
    <VStack gap={4}>
      <Button variant="solid">Solid</Button>
      <Button variant="outline">Outline</Button>
      <Button variant="ghost">Ghost</Button>
      <Button variant="plain">Plain</Button>
    </VStack>
  ),
};

export const ColorPalettes: Story = {
  render: () => (
    <VStack gap={4}>
      <HStack gap={4}>
        <Button colorPalette="blue">Blue</Button>
        <Button colorPalette="green">Green</Button>
        <Button colorPalette="red">Red</Button>
        <Button colorPalette="brand">Brand</Button>
      </HStack>
    </VStack>
  ),
};

export const HoverEffects: Story = {
  render: () => (
    <VStack gap={6}>
      <Text fontSize="lg" fontWeight="bold">
        마우스를 올려보세요! 🖱️
      </Text>
      <VStack gap={4}>
        <Button
          colorPalette="brand"
          size="lg"
          _hover={{
            transform: "scale(1.05)",
            boxShadow: "lg",
          }}
        >
          Hover me! (크기 변화)
        </Button>

        <Button
          variant="outline"
          colorPalette="blue"
          size="lg"
          _hover={{
            bg: "blue.50",
            borderColor: "blue.300",
            color: "blue.700",
          }}
        >
          Hover me! (색상 변화)
        </Button>

        <Button
          variant="ghost"
          colorPalette="green"
          size="lg"
          _hover={{
            bg: "green.100",
            color: "green.800",
            borderRadius: "xl",
          }}
        >
          Hover me! (모양 변화)
        </Button>

        <Button
          colorPalette="red"
          size="lg"
          _hover={{
            bg: "red.600",
            transform: "translateY(-2px)",
            boxShadow: "0 8px 25px rgba(239, 68, 68, 0.3)",
          }}
        >
          Hover me! (그림자 효과)
        </Button>
      </VStack>
    </VStack>
  ),
};

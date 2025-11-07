import { Box, Flex, Text, Image } from "@chakra-ui/react";
import type React from "react";

interface BannerSectionProps {
  title: string;
  highlight: React.ReactNode;
  description: string;
  imageSrc?: string;
  contentPx?:
    | string
    | number
    | {
        base?: string | number;
        md?: string | number;
        [key: string]: string | number | undefined;
      };
}

export default function BannerSection({
  title,
  highlight,
  description,
  imageSrc,
  contentPx,
}: BannerSectionProps) {
  return (
    <Flex
      align="stretch"
      justify="space-between"
      bg="#FF6600"
      borderRadius="0"
      px={contentPx ?? { base: 6, md: 12 }}
      py={{ base: 8, md: 10 }}
      color="white"
      overflow="hidden"
      position="relative"
    >
      {/* Left Text Section */}
      <Box
        maxW="lg"
        display="flex"
        flexDirection="column"
        justifyContent="center"
        pr={{ base: 0, md: "220px" }}
      >
        <Text fontSize="lg" fontWeight="500" opacity={0.9}>
          {title}
        </Text>
        <Text fontSize="2xl" fontWeight="600" mt={1}>
          {highlight}
        </Text>
        <Text fontSize="sm" mt={3} opacity={0.8}>
          {description}
        </Text>
      </Box>

      {/* Right Image Section */}
      {imageSrc && (
        <Box
          display={{ base: "none", md: "block" }}
          position="absolute"
          top={0}
          bottom={0}
          right={0}
          w={{ md: "200px" }}
          h="100%"
          pointerEvents="none"
        >
          <Image
            src={imageSrc}
            alt="banner image"
            objectFit="contain"
            w="100%"
            h="100%"
          />
        </Box>
      )}
    </Flex>
  );
}

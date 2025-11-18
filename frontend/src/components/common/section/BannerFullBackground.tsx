import { Box, Flex, Text, Image } from '@chakra-ui/react';
import type React from 'react';

interface BannerFullBackgroundProps {
  title: string;
  highlight: React.ReactNode;
  description: string;
  imageSrc?: string;
  videoSrc?: string;
  contentPx?:
    | string
    | number
    | {
        base?: string | number;
        md?: string | number;
        [key: string]: string | number | undefined;
      };
  overlayOpacity?: number;
  minHeight?:
    | string
    | number
    | {
        base?: string | number;
        md?: string | number;
        [key: string]: string | number | undefined;
      };
}

export default function BannerFullBackground({
  title,
  highlight,
  description,
  imageSrc,
  videoSrc,
  contentPx,
  overlayOpacity = 0.5,
  minHeight = { base: '320px', md: '400px' },
}: BannerFullBackgroundProps) {
  return (
    <Box
      position="relative"
      overflow="hidden"
      borderRadius="0"
      minHeight={minHeight}
      w="100%"
    >
      {/* Background Video or Image */}
      {videoSrc ? (
        <Box
          as="video"
          position="absolute"
          top={0}
          left={0}
          width="100%"
          height="100%"
          zIndex={0}
          style={{
            objectFit: 'cover',
          }}
          // @ts-expect-error - video element props
          src={videoSrc}
          autoPlay
          loop
          muted
          playsInline
        />
      ) : (
        imageSrc && (
          <Image
            src={imageSrc}
            alt="banner background"
            objectFit="cover"
            objectPosition="center"
            position="absolute"
            top={0}
            left={0}
            width="100%"
            height="100%"
            zIndex={0}
          />
        )
      )}

      {/* Dark Overlay for Text Readability */}
      <Box
        position="absolute"
        top={0}
        left={0}
        width="100%"
        height="100%"
        bg="black"
        opacity={overlayOpacity}
        zIndex={1}
      />

      {/* Content */}
      <Flex
        position="relative"
        zIndex={2}
        align="center"
        justify="flex-start"
        px={contentPx ?? { base: 6, md: 12 }}
        py={{ base: 8, md: 10 }}
        minHeight={minHeight}
        color="white"
      >
        <Box maxW="lg">
          <Text fontSize="lg" fontWeight="500" opacity={0.95}>
            {title}
          </Text>
          <Box fontSize="2xl" fontWeight="600" mt={1} as="div" color="white">
            {highlight}
          </Box>
          <Text fontSize="sm" mt={3} opacity={0.9}>
            {description}
          </Text>
        </Box>
      </Flex>
    </Box>
  );
}

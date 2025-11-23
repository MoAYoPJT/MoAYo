import { Box, Flex, Text, Image } from '@chakra-ui/react';
import { FiArrowRight } from 'react-icons/fi';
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
  textColor?: string;
  labelColor?: 'black' | 'white';
  linkTo?: string;
  onLinkClick?: () => void;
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
  textColor = 'white',
  labelColor,
  linkTo,
  onLinkClick,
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
            loading="eager"
            fetchPriority="high"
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
        color={textColor}
      >
        <Box maxW="lg">
          {labelColor ? (
            <Box
              as="span"
              display="inline-block"
              bg={labelColor === 'white' ? 'white' : 'black'}
              color={labelColor === 'white' ? 'black' : 'white'}
              px={{ base: 4, md: 6 }}
              py={{ base: 0, md: 2 }}
              borderRadius="full"
              fontSize={{ base: 'sm', md: 'md' }}
              fontWeight="600"
              mb={3}
            >
              {title}
            </Box>
          ) : (
            <Text
              fontSize="lg"
              fontWeight="500"
              opacity={0.95}
              color={textColor}
            >
              {title}
            </Text>
          )}
          {labelColor ? (
            <Box
              fontSize={{ base: '3xl', md: '5xl' }}
              fontWeight="800"
              mt={2}
              as="div"
              color={textColor}
              lineHeight="1.2"
            >
              {highlight}
            </Box>
          ) : (
            <Box
              fontSize="2xl"
              fontWeight="600"
              mt={1}
              as="div"
              color={textColor}
            >
              {highlight}
            </Box>
          )}
          <Text
            fontSize={labelColor ? { base: 'sm', md: 'md' } : 'sm'}
            mt={labelColor ? 4 : 3}
            opacity={0.9}
            color={textColor}
            fontWeight={labelColor ? '500' : 'normal'}
          >
            {description}
          </Text>
          {(linkTo || onLinkClick) && (
            <Flex
              align="center"
              gap={2}
              mt={labelColor ? 6 : 5}
              cursor="pointer"
              onClick={onLinkClick}
              _hover={{ opacity: 0.8 }}
              transition="opacity 0.2s"
            >
              <Text
                fontSize={{ base: 'sm', md: 'md' }}
                fontWeight="600"
                color={textColor}
              >
                바로가기
              </Text>
              <Box
                as={FiArrowRight}
                fontSize={{ base: '16px', md: '18px' }}
                color={textColor}
              />
            </Flex>
          )}
        </Box>
      </Flex>
    </Box>
  );
}

import { Box, Text, HStack, VStack, Separator, Link } from '@chakra-ui/react';

export default function Footer() {
  return (
    <Box
      as="footer"
      bg="gray.800"
      borderTop="1px solid"
      borderColor="gray.700"
      py={{ base: 8, md: 10 }}
      px="pageX"
      mt="auto"
      minH={{base : "300px", md : "200px"}}
    >
      <VStack gap={{ base: 6, md: 8 }} align="stretch">
        {/* 팀 정보 */}
        <HStack
          gap={{ base: 4, md: 6 }}
          flexWrap="wrap"
          align={{ base: 'flex-start', md: 'center' }}
          justify={{ base: 'flex-start', md: 'center' }}
        >
          <HStack gap={2}>
            <Text fontSize="sm" color="gray.400" fontWeight="medium">
              팀장
            </Text>
            <Text fontSize="md" color="white" fontWeight="semibold">
              길태은
            </Text>
          </HStack>

          <HStack gap={2}>
            <Text fontSize="sm" color="gray.400" fontWeight="medium">
              팀원
            </Text>
            <HStack gap={2} flexWrap="wrap">
              <Text fontSize="md" color="white">
                권자은
              </Text>
              <Text fontSize="md" color="white">
                박준호
              </Text>
              <Text fontSize="md" color="white">
                안수진
              </Text>
              <Text fontSize="md" color="white">
                최인용
              </Text>
              <Text fontSize="md" color="white">
                허정현
              </Text>
            </HStack>
          </HStack>
        </HStack>

        <Separator opacity={0.3} />

        {/* 기관 및 감사 인사 */}
        <VStack gap={3} align={{ base: 'flex-start', md: 'center' }}>
          <Text fontSize="sm" color="gray.300">
            삼성청년SW·AI아카데미
          </Text>
          <Text fontSize="sm" color="gray.400">
            Special Thanks to{' '}
            <Link
              href="https://www.daangn.com/kr"
              target="_blank"
              rel="noopener noreferrer"
              color="brand.500"
              _hover={{ color: 'brand.600' }}
            >
              당근
            </Link>
          </Text>
        </VStack>

        {/* 저작권 */}
        <Text
          fontSize="xs"
          color="gray.500"
          textAlign={{ base: 'left', md: 'center' }}
        >
          © 2024 모아요. All rights reserved.
        </Text>
      </VStack>
    </Box>
  );
}

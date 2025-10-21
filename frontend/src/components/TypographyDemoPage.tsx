// TypographyDemoPage.tsx - 모든 텍스트 스타일 예시 페이지

import React from "react";
import { Box, Text, Heading, Grid, GridItem } from "@chakra-ui/react";

export const TypographyDemoPage = () => {
  return (
    <Box maxW="1400px" mx="auto" p={8}>
      {/* 페이지 헤더 */}
      <Box mb={12} textAlign="center">
        <Heading textStyle="display-lg" mb={2}>
          타이포그래피 시스템
        </Heading>
        <Text textStyle="body-lg" color="gray.600">
          모든 텍스트 스타일 가이드
        </Text>
      </Box>

      {/* Display & Hero */}
      <Box mb={16}>
        <Text textStyle="caption-lg" color="gray.500" mb={4}>
          DISPLAY & HERO
        </Text>

        <Box bg="gray.50" p={8} borderRadius="lg" mb={4}>
          <Heading textStyle="display-lg">Display Large (48px / 700)</Heading>
          <Text textStyle="caption-sm" color="gray.500" mt={2}>
            가장 큰 제목 - 히어로 섹션, 랜딩 페이지
          </Text>
        </Box>

        <Box bg="gray.50" p={8} borderRadius="lg">
          <Heading textStyle="hero-xl">Hero Extra Large (40px / 700)</Heading>
          <Text textStyle="caption-sm" color="gray.500" mt={2}>
            서브 히어로 제목 - 주요 섹션 타이틀
          </Text>
        </Box>
      </Box>

      {/* Headings */}
      <Box mb={16}>
        <Text textStyle="caption-lg" color="gray.500" mb={4}>
          HEADINGS
        </Text>

        <Grid templateColumns="repeat(2, 1fr)" gap={4}>
          <GridItem>
            <Box bg="gray.50" p={6} borderRadius="lg">
              <Heading textStyle="heading-xl">Heading XL (32px / 700)</Heading>
              <Text textStyle="caption-sm" color="gray.500" mt={2}>
                페이지 타이틀
              </Text>
            </Box>
          </GridItem>

          <GridItem>
            <Box bg="gray.50" p={6} borderRadius="lg">
              <Heading textStyle="heading-lg">
                Heading Large (28px / 600)
              </Heading>
              <Text textStyle="caption-sm" color="gray.500" mt={2}>
                섹션 헤딩
              </Text>
            </Box>
          </GridItem>

          <GridItem>
            <Box bg="gray.50" p={6} borderRadius="lg">
              <Heading textStyle="heading-md">
                Heading Medium (20px / 600)
              </Heading>
              <Text textStyle="caption-sm" color="gray.500" mt={2}>
                카드 타이틀
              </Text>
            </Box>
          </GridItem>

          <GridItem>
            <Box bg="gray.50" p={6} borderRadius="lg">
              <Heading textStyle="heading-sm">
                Heading Small (18px / 600)
              </Heading>
              <Text textStyle="caption-sm" color="gray.500" mt={2}>
                서브 타이틀
              </Text>
            </Box>
          </GridItem>
        </Grid>
      </Box>

      {/* Body Text */}
      <Box mb={16}>
        <Text textStyle="caption-lg" color="gray.500" mb={4}>
          BODY TEXT
        </Text>

        <Grid templateColumns="repeat(3, 1fr)" gap={4}>
          <GridItem>
            <Box bg="gray.50" p={6} borderRadius="lg">
              <Text textStyle="body-lg">Body Large (18px / 500)</Text>
              <Text textStyle="body-lg" color="gray.700" mt={2}>
                주요 본문 텍스트입니다. 강조하고 싶은 중요한 내용에 사용합니다.
              </Text>
              <Text textStyle="caption-sm" color="gray.500" mt={2}>
                용도: 주요 설명, 인트로 텍스트
              </Text>
            </Box>
          </GridItem>

          <GridItem>
            <Box bg="gray.50" p={6} borderRadius="lg">
              <Text textStyle="body-md">Body Medium (16px / 400)</Text>
              <Text textStyle="body-md" color="gray.700" mt={2}>
                일반적인 본문 텍스트입니다. 가장 많이 사용되는 기본 텍스트
                스타일입니다.
              </Text>
              <Text textStyle="caption-sm" color="gray.500" mt={2}>
                용도: 일반 본문, 설명 텍스트
              </Text>
            </Box>
          </GridItem>

          <GridItem>
            <Box bg="gray.50" p={6} borderRadius="lg">
              <Text textStyle="body-sm">Body Small (14px / 400)</Text>
              <Text textStyle="body-sm" color="gray.700" mt={2}>
                작은 본문 텍스트입니다. 부가 정보나 보조 설명에 사용합니다.
              </Text>
              <Text textStyle="caption-sm" color="gray.500" mt={2}>
                용도: 보조 설명, 작은 본문
              </Text>
            </Box>
          </GridItem>
        </Grid>
      </Box>

      {/* Caption */}
      <Box mb={16}>
        <Text textStyle="caption-lg" color="gray.500" mb={4}>
          CAPTION
        </Text>

        <Grid templateColumns="repeat(2, 1fr)" gap={4}>
          <GridItem>
            <Box bg="gray.50" p={6} borderRadius="lg">
              <Text textStyle="caption-lg">Caption Large (13px / 400)</Text>
              <Text textStyle="caption-lg" color="gray.600" mt={2}>
                날짜: 2024.10.21 | 카테고리: 공지사항
              </Text>
              <Text textStyle="caption-sm" color="gray.500" mt={2}>
                용도: 날짜, 메타 정보, 라벨
              </Text>
            </Box>
          </GridItem>

          <GridItem>
            <Box bg="gray.50" p={6} borderRadius="lg">
              <Text textStyle="caption-sm">Caption Small (12px / 400)</Text>
              <Text textStyle="caption-sm" color="gray.600" mt={2}>
                최소 글자 크기 | 매우 작은 정보
              </Text>
              <Text textStyle="caption-sm" color="gray.500" mt={2}>
                용도: 작은 레이블, 헬프 텍스트
              </Text>
            </Box>
          </GridItem>
        </Grid>
      </Box>

      {/* Button & Badge */}
      <Box mb={16}>
        <Text textStyle="caption-lg" color="gray.500" mb={4}>
          BUTTON & BADGE
        </Text>

        <Grid templateColumns="repeat(2, 1fr)" gap={4}>
          <GridItem>
            <Box bg="gray.50" p={6} borderRadius="lg">
              <Text textStyle="body-md" mb={3}>
                Button Styles
              </Text>

              <Box
                as="button"
                px={6}
                py={3}
                bg="brand.500"
                color="white"
                borderRadius="md"
                textStyle="button-lg"
                mr={3}
                mb={3}
              >
                Button Large (16px)
              </Box>

              <Box
                as="button"
                px={4}
                py={2}
                bg="brand.500"
                color="white"
                borderRadius="md"
                textStyle="button-md"
                mb={3}
              >
                Button Medium (14px)
              </Box>
            </Box>
          </GridItem>

          <GridItem>
            <Box bg="gray.50" p={6} borderRadius="lg">
              <Text textStyle="body-md" mb={3}>
                Badge Styles
              </Text>

              <Box
                as="span"
                px={3}
                py={1}
                bg="blue.100"
                color="blue.700"
                borderRadius="full"
                textStyle="badge-md"
                display="inline-block"
                mr={2}
                mb={2}
              >
                Badge Medium (12px)
              </Box>

              <Box
                as="span"
                px={2}
                py={1}
                bg="green.100"
                color="green.700"
                borderRadius="full"
                textStyle="badge-sm"
                display="inline-block"
                mb={2}
              >
                Badge Small (10px)
              </Box>
            </Box>
          </GridItem>
        </Grid>
      </Box>

      {/* 실제 사용 예시 */}
      <Box mb={16}>
        <Text textStyle="caption-lg" color="gray.500" mb={4}>
          REAL WORLD EXAMPLE
        </Text>

        <Box bg="white" borderWidth="1px" borderRadius="lg" overflow="hidden">
          {/* 히어로 섹션 */}
          <Box
            bg="gradient-to-r from-blue-500 to-purple-500"
            p={12}
            textAlign="center"
            color="white"
          >
            <Heading textStyle="hero-xl" mb={4}>
              지금 열리는 축제는?
            </Heading>
            <Text textStyle="body-lg" mb={6}>
              우리 지역에서 지금 열리고 있는 축제를 찾아보세요
            </Text>
            <Box
              as="button"
              px={6}
              py={3}
              bg="white"
              color="blue.600"
              borderRadius="md"
              textStyle="button-lg"
            >
              지금 시작하기
            </Box>
          </Box>

          {/* 콘텐츠 섹션 */}
          <Box p={8}>
            <Heading textStyle="heading-lg" mb={6}>
              관심 지역 공지사항
            </Heading>

            <Grid templateColumns="repeat(3, 1fr)" gap={6}>
              {[1, 2, 3].map((item) => (
                <GridItem key={item}>
                  <Box borderWidth="1px" borderRadius="lg" p={5}>
                    <Text textStyle="caption-lg" color="gray.500">
                      2024.10.21
                    </Text>

                    <Heading textStyle="heading-md" mt={2} mb={3}>
                      서울 10,26 열대 예상! 연평...
                    </Heading>

                    <Text textStyle="body-sm" color="gray.600" mb={4}>
                      서울 보라엑 보라엑으로 보라 서울 보라 보라엑 보라 보라엑
                      보라엑
                    </Text>

                    <Box display="flex" gap={2}>
                      <Box
                        as="span"
                        px={2}
                        py={1}
                        bg="blue.100"
                        color="blue.700"
                        borderRadius="full"
                        textStyle="badge-sm"
                      >
                        공지
                      </Box>
                      <Box
                        as="span"
                        px={2}
                        py={1}
                        bg="green.100"
                        color="green.700"
                        borderRadius="full"
                        textStyle="badge-sm"
                      >
                        서울
                      </Box>
                    </Box>
                  </Box>
                </GridItem>
              ))}
            </Grid>
          </Box>
        </Box>
      </Box>

      {/* 반응형 예시 */}
      <Box>
        <Text textStyle="caption-lg" color="gray.500" mb={4}>
          RESPONSIVE EXAMPLE
        </Text>

        <Box bg="gray.50" p={8} borderRadius="lg">
          <Heading
            textStyle={{
              base: "heading-md",
              md: "heading-lg",
              lg: "heading-xl",
            }}
            mb={4}
          >
            반응형 제목 (모바일: 20px → 태블릿: 28px → 데스크탑: 32px)
          </Heading>

          <Text
            textStyle={{
              base: "body-sm",
              md: "body-md",
              lg: "body-lg",
            }}
            color="gray.700"
          >
            반응형 본문 텍스트입니다. 화면 크기에 따라 글자 크기가 자동으로
            조정됩니다. (모바일: 14px → 태블릿: 16px → 데스크탑: 18px)
          </Text>
        </Box>
      </Box>
    </Box>
  );
};

export default TypographyDemoPage;

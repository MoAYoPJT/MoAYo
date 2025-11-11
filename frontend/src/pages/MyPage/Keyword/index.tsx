import { useState } from 'react';
import {
  Box,
  Flex,
  Text,
  Separator,
  Grid,
  Button,
  Image,
} from '@chakra-ui/react';
import MyPageSidebar from '@/components/features/mypage/MyPageSidebar';
import keywordImage from '@/assets/imgs/keyword.png';

const KEYWORDS = [
  '행사/이벤트',
  '교육/강좌',
  '모집/채용',
  '복지/지원금',
  '안전/재난',
  '교통/도로',
  '건강/보건',
  '환경/청소',
  '주거/부동산',
  '시설/공공서비스',
  '행정/제도',
  '출산/육아',
];

const KeywordPage = () => {
  const [selectedKeywords, setSelectedKeywords] = useState<Set<string>>(
    new Set()
  );

  const toggleKeyword = (keyword: string) => {
    setSelectedKeywords((prev) => {
      const newSet = new Set(prev);
      if (newSet.has(keyword)) {
        newSet.delete(keyword);
      } else {
        newSet.add(keyword);
      }
      return newSet;
    });
  };

  const handleComplete = () => {
    // TODO: 선택된 키워드를 서버에 저장하는 로직 추가
    console.log('선택된 키워드:', Array.from(selectedKeywords));
  };

  return (
    <Flex minH="100vh" bg="white">
      <MyPageSidebar />

      <Box flex={1} py={8} px={{ base: 4, md: 12 }} bg="white">
        <Box maxW="960px" mx="auto">
          <Text
            fontSize={{ base: 'xl', md: '2xl' }}
            fontWeight="bold"
            mb={0}
            whiteSpace={{ base: 'normal', md: 'nowrap' }}
          >
            키워드
            <Text
              fontSize={{ base: 'xl', md: '2xl' }}
              fontWeight="medium"
              mb={0}
              as="span"
            >
              를 설정해보세요
            </Text>
          </Text>
          <Separator mt={2} mb={8} borderColor="gray.400" borderWidth="1px" />

          <Flex
            gap={{ base: 6, md: 8 }}
            align="flex-start"
            direction={{ base: 'column', md: 'row' }}
          >
            {/* 왼쪽: 이미지 */}
            <Box
              flexShrink={0}
              alignSelf={{ base: 'center', md: 'flex-start' }}
            >
              <Image
                src={keywordImage}
                alt="키워드 설정"
                maxW={{ base: '250px', md: '300px' }}
                h="auto"
              />
            </Box>

            {/* 오른쪽: 키워드 태그와 선택완료 버튼 */}
            <Box flex={1} width="100%">
              <Grid
                templateColumns={{
                  base: 'repeat(2, 1fr)',
                  sm: 'repeat(2, 1fr)',
                  md: 'repeat(3, 1fr)',
                  lg: 'repeat(4, 1fr)',
                }}
                gap={3}
                width="100%"
                mb={6}
              >
                {KEYWORDS.map((keyword) => {
                  const isSelected = selectedKeywords.has(keyword);
                  return (
                    <Button
                      key={keyword}
                      onClick={() => toggleKeyword(keyword)}
                      borderRadius="md"
                      px={{ base: 3, md: 4 }}
                      py={2}
                      fontSize="sm"
                      fontWeight="medium"
                      bg={isSelected ? 'gray.800' : 'gray.100'}
                      color={isSelected ? 'white' : 'gray.700'}
                      border="none"
                      outline="none"
                      ring="0"
                      focusRing="none"
                      _hover={{
                        bg: isSelected ? 'gray.700' : 'gray.200',
                        outline: 'none',
                        boxShadow: 'none',
                        border: 'none',
                        ring: '0',
                      }}
                      _focus={{
                        outline: 'none',
                        boxShadow: 'none',
                        border: 'none',
                        ring: '0',
                      }}
                      _focusVisible={{
                        outline: 'none',
                        boxShadow: 'none',
                        border: 'none',
                        ring: '0',
                      }}
                      _active={{
                        outline: 'none',
                        boxShadow: 'none',
                        border: 'none',
                        ring: '0',
                      }}
                      transition="all 0.2s"
                      cursor="pointer"
                      whiteSpace="nowrap"
                      overflow="hidden"
                      textOverflow="ellipsis"
                      minW={0}
                      w="100%"
                    >
                      #{keyword}
                    </Button>
                  );
                })}
              </Grid>
              {/* 선택완료 버튼 */}
              <Button
                onClick={handleComplete}
                bg="orange.500"
                color="white"
                borderRadius="md"
                px={{ base: 8, md: 12 }}
                py={4}
                fontSize="md"
                fontWeight="medium"
                border="none"
                outline="none"
                ring="0"
                focusRing="none"
                _hover={{
                  bg: 'orange.600',
                  outline: 'none',
                  boxShadow: 'none',
                  border: 'none',
                  ring: '0',
                }}
                _focus={{
                  outline: 'none',
                  boxShadow: 'none',
                  border: 'none',
                  ring: '0',
                }}
                _focusVisible={{
                  outline: 'none',
                  boxShadow: 'none',
                  border: 'none',
                  ring: '0',
                }}
                _active={{
                  bg: 'orange.700',
                  outline: 'none',
                  boxShadow: 'none',
                  border: 'none',
                  ring: '0',
                }}
                transition="all 0.2s"
                width={{ base: '100%', md: 'auto' }}
              >
                선택완료
              </Button>
            </Box>
          </Flex>
        </Box>
      </Box>
    </Flex>
  );
};

export default KeywordPage;

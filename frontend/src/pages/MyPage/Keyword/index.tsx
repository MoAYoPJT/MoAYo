import { useState, useEffect } from 'react';
import {
  Box,
  Flex,
  Text,
  Separator,
  Grid,
  Button,
  Image,
  Spinner,
} from '@chakra-ui/react';
import MyPageSidebar from '@/components/features/mypage/MyPageSidebar';
import keywordImage from '@/assets/imgs/keyword.webp';
import {
  getKeywordSubscriptions,
  updateKeywordSubscriptions,
  type KeywordItem,
} from '@/api/keywords';
import { toaster } from '@/components/ui/toaster';

const KeywordPage = () => {
  const [keywords, setKeywords] = useState<KeywordItem[]>([]);
  const [selectedKeywordIds, setSelectedKeywordIds] = useState<Set<number>>(
    new Set()
  );
  const [isLoading, setIsLoading] = useState(true);
  const [isSaving, setIsSaving] = useState(false);

  // 키워드 목록 조회
  useEffect(() => {
    const fetchKeywords = async () => {
      try {
        setIsLoading(true);
        const response = await getKeywordSubscriptions();

        // 키워드를 ID 순서로 정렬 (응답이 정렬되지 않을 수 있으므로)
        const sortedKeywords = [...response.keywords].sort(
          (a, b) => a.id - b.id
        );
        setKeywords(sortedKeywords);

        // is_active가 true인 키워드들을 선택된 상태로 설정
        const activeKeywordIds = new Set(
          sortedKeywords
            .filter((keyword) => keyword.is_active)
            .map((keyword) => keyword.id)
        );
        setSelectedKeywordIds(activeKeywordIds);
      } catch (err) {
        console.error('키워드 목록 조회 실패:', err);
        toaster.create({
          title: '키워드 목록 조회 실패',
          description: '키워드 목록을 불러오는데 실패했습니다.',
          type: 'error',
          meta: { closable: true },
        });
      } finally {
        setIsLoading(false);
      }
    };

    fetchKeywords();
  }, []);

  const toggleKeyword = (keywordId: number) => {
    setSelectedKeywordIds((prev) => {
      const newSet = new Set(prev);
      if (newSet.has(keywordId)) {
        newSet.delete(keywordId);
      } else {
        newSet.add(keywordId);
      }
      return newSet;
    });
  };

  const handleComplete = async () => {
    try {
      setIsSaving(true);

      // 선택된 키워드 ID를 배열로 변환하고 정렬 (일관성 유지)
      const keywordIds = Array.from(selectedKeywordIds).sort((a, b) => a - b);

      await updateKeywordSubscriptions(keywordIds);

      // 성공 후 키워드 목록 다시 조회하여 최신 상태 반영
      try {
        const response = await getKeywordSubscriptions();
        const sortedKeywords = [...response.keywords].sort(
          (a, b) => a.id - b.id
        );
        setKeywords(sortedKeywords);

        // 업데이트된 is_active 상태로 선택 상태 동기화
        const activeKeywordIds = new Set(
          sortedKeywords
            .filter((keyword) => keyword.is_active)
            .map((keyword) => keyword.id)
        );
        setSelectedKeywordIds(activeKeywordIds);
      } catch (refreshError) {
        console.error('키워드 목록 새로고침 실패:', refreshError);
        // 새로고침 실패해도 업데이트는 성공했으므로 계속 진행
      }

      // 성공 메시지 표시
      const message =
        keywordIds.length > 0
          ? `키워드 ${keywordIds.length}개가 구독 설정되었습니다.`
          : '모든 키워드 구독이 해제되었습니다.';

      toaster.create({
        title: '키워드 구독 설정 완료',
        description: message,
        type: 'success',
        meta: { closable: true },
      });
    } catch (err: unknown) {
      console.error('키워드 구독 설정 실패:', err);

      // 에러 메시지 추출
      let errorMessage = '키워드 구독 설정에 실패했습니다.';

      if (err && typeof err === 'object' && 'response' in err) {
        const axiosError = err as {
          response?: {
            data?: {
              detail?: string | Array<{ msg?: string; type?: string }>;
            };
            status?: number;
          };
        };

        if (axiosError.response?.status === 404) {
          errorMessage = '존재하지 않는 키워드가 포함되어 있습니다.';
        } else if (axiosError.response?.status === 400) {
          errorMessage = '잘못된 요청입니다. 키워드 ID를 확인해주세요.';
        } else if (axiosError.response?.data?.detail) {
          const detail = axiosError.response.data.detail;
          if (typeof detail === 'string') {
            errorMessage = detail;
          } else if (Array.isArray(detail) && detail.length > 0) {
            errorMessage = detail[0]?.msg || errorMessage;
          }
        }
      }

      toaster.create({
        title: '키워드 구독 설정 실패',
        description: errorMessage,
        type: 'error',
        meta: { closable: true },
      });
    } finally {
      setIsSaving(false);
    }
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

          {isLoading ? (
            <Flex justify="center" align="center" minH="400px">
              <Spinner size="xl" color="orange.500" />
            </Flex>
          ) : (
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
                  maxW={{ base: '180px', md: '220px' }}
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
                  {keywords.map((keyword) => {
                    const isSelected = selectedKeywordIds.has(keyword.id);
                    return (
                      <Button
                        key={keyword.id}
                        onClick={() => toggleKeyword(keyword.id)}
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
                        disabled={isSaving}
                      >
                        #{keyword.keyword}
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
                  disabled={isSaving}
                  loading={isSaving}
                >
                  {isSaving ? '저장 중...' : '선택완료'}
                </Button>
              </Box>
            </Flex>
          )}
        </Box>
      </Box>
    </Flex>
  );
};

export default KeywordPage;

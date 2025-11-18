import {
  Box,
  Flex,
  HStack,
  Input,
  InputGroup,
  Text,
  VStack,
} from '@chakra-ui/react';
import { LuSearch, LuRotateCw } from 'react-icons/lu';
import BaseButton from '@/components/common/basebutton/BaseButton';
import Dropdown, {
  type DropdownOption,
} from '@/components/common/dropdown/Dropdown';

export interface SearchFilterBarProps {
  /** 카테고리 드롭다운 옵션 */
  categoryOptions?: DropdownOption[];
  /** 선택된 카테고리 값 */
  category?: string;
  /** 카테고리 변경 핸들러 */
  onCategoryChange?: (category: string) => void;
  /** 검색어 입력값 */
  keyword?: string;
  /** 검색어 변경 핸들러 */
  onKeywordChange?: (keyword: string) => void;
  /** 검색 실행 핸들러 */
  onSearch?: (keyword: string) => void;
  /** 검색 플레이스홀더 */
  searchPlaceholder?: string;
  /** 지역 드롭다운 옵션 */
  locationOptions?: DropdownOption[];
  /** 선택된 지역 값 */
  location?: string;
  /** 지역 변경 핸들러 */
  onLocationChange?: (location: string) => void;
  /** 카테고리 드롭다운 너비 */
  categoryWidth?: string | { base?: string; md?: string };
  /** 검색 인풋 최대 너비 */
  searchMaxWidth?: string | { base?: string; md?: string };
  /** 지역 드롭다운 너비 */
  locationWidth?: string | { base?: string; md?: string };
  /** 검색 타입 드롭다운 옵션 */
  searchTypeOptions?: DropdownOption[];
  /** 선택된 검색 타입 값 */
  searchType?: string;
  /** 검색 타입 변경 핸들러 */
  onSearchTypeChange?: (searchType: string) => void;
  /** 검색 타입 드롭다운 너비 */
  searchTypeWidth?: string | { base?: string; md?: string };
  /** 검색 조건 초기화 핸들러 */
  onReset?: () => void;
}

const SearchFilterBar = ({
  categoryOptions,
  category,
  onCategoryChange,
  keyword = '',
  onKeywordChange,
  onSearch,
  searchPlaceholder = '검색어를 입력하세요',
  locationOptions,
  location,
  onLocationChange,
  categoryWidth = { base: '40%', md: '200px' },
  searchMaxWidth = { base: '100%', md: '480px' },
  locationWidth = { base: '40%', md: '200px' },
  searchTypeOptions,
  searchType,
  onSearchTypeChange,
  searchTypeWidth = { base: '40%', md: '180px' },
  onReset,
}: SearchFilterBarProps) => {
  const handleSearch = () => {
    if (onSearch) {
      onSearch(keyword.trim());
    }
  };

  const handleKeyDown = (e: React.KeyboardEvent<HTMLInputElement>) => {
    if (e.key === 'Enter') {
      handleSearch();
    }
  };

  return (
    <VStack align="stretch" gap={3}>
      <Box borderRadius="lg">
        <Flex align="flex-end" gap={3} wrap="wrap">
          <HStack gap={3} align="flex-end">
            {/* 카테고리 드롭다운 */}
            {categoryOptions && categoryOptions.length > 0 && (
              <VStack align="stretch" gap={1} w={categoryWidth}>
                <Text fontSize="xs" color="gray.600" fontWeight="medium">
                  카테고리
                </Text>
                <Dropdown
                  options={categoryOptions}
                  size="sm"
                  value={category ? [category] : []}
                  onValueChange={(details) => {
                    if (onCategoryChange) {
                      onCategoryChange(details.value[0] ?? '');
                    }
                  }}
                  fullWidth
                  controlProps={{
                    h: '36px',
                    bg: 'white',
                    borderColor: 'gray.300',
                    rounded: 'md',
                    _hover: { borderColor: 'gray.300', boxShadow: 'none' },
                    _focus: { borderColor: 'gray.300', boxShadow: 'none' },
                    _focusVisible: {
                      borderColor: 'gray.300',
                      boxShadow: 'none',
                    },
                  }}
                />
              </VStack>
            )}

            {/* 지역 드롭다운 */}
            {locationOptions && locationOptions.length > 0 && (
              <VStack align="stretch" gap={1} w={locationWidth}>
                <Text fontSize="xs" color="gray.600" fontWeight="medium">
                  지역
                </Text>
                <Dropdown
                  options={locationOptions}
                  size="sm"
                  value={location ? [location] : []}
                  onValueChange={(details) => {
                    if (onLocationChange) {
                      onLocationChange(details.value[0] ?? '');
                    }
                  }}
                  fullWidth
                  controlProps={{
                    h: '36px',
                    bg: 'white',
                    borderColor: 'gray.300',
                    rounded: 'md',
                    _hover: { borderColor: 'gray.300', boxShadow: 'none' },
                    _focus: { borderColor: 'gray.300', boxShadow: 'none' },
                    _focusVisible: {
                      borderColor: 'gray.300',
                      boxShadow: 'none',
                    },
                  }}
                />
              </VStack>
            )}

            {/* 검색 인풋 */}
            <VStack align="stretch" gap={1}>
              <Text fontSize="xs" color="gray.600" fontWeight="medium">
                검색
              </Text>
              <InputGroup
                maxW={searchMaxWidth}
                startElement={
                  <Box as="span" color="gray.400">
                    <LuSearch size={18} />
                  </Box>
                }
              >
                <Input
                  h="36px"
                  value={keyword}
                  onChange={(e) => {
                    if (onKeywordChange) {
                      onKeywordChange(e.target.value);
                    }
                  }}
                  onKeyDown={handleKeyDown}
                  placeholder={searchPlaceholder}
                  bg="white"
                />
              </InputGroup>
            </VStack>

            {/* 검색 버튼 */}
            {onSearch && (
              <BaseButton
                onClick={handleSearch}
                colorPalette="brand"
                size="sm"
                w="auto"
                h="36px"
              >
                검색
              </BaseButton>
            )}

            {/* 검색 타입 드롭다운 */}
            {searchTypeOptions && searchTypeOptions.length > 0 && (
              <VStack align="stretch" gap={1} w={searchTypeWidth}>
                <Text fontSize="xs" color="gray.600" fontWeight="medium">
                  검색 타입
                </Text>
                <Dropdown
                  options={searchTypeOptions}
                  size="sm"
                  value={searchType ? [searchType] : []}
                  onValueChange={(details) => {
                    if (onSearchTypeChange) {
                      onSearchTypeChange(details.value[0] ?? '');
                    }
                  }}
                  fullWidth
                  controlProps={{
                    h: '36px',
                    bg: 'white',
                    borderColor: 'gray.300',
                    rounded: 'md',
                    fontWeight: 'normal',
                    _hover: { borderColor: 'gray.300', boxShadow: 'none' },
                    _focus: { borderColor: 'gray.300', boxShadow: 'none' },
                    _focusVisible: {
                      borderColor: 'gray.300',
                      boxShadow: 'none',
                    },
                  }}
                />
              </VStack>
            )}

            {/* 초기화 버튼 */}
            {onReset && (
              <BaseButton
                onClick={onReset}
                variant="ghost"
                colorPalette="gray"
                size="sm"
                w="auto"
                h="36px"
                px={2}
                ml={-2}
                border="none"
                boxShadow="none"
                _hover={{ bg: 'transparent', textDecoration: 'underline' }}
                _active={{ bg: 'transparent' }}
                _focus={{ boxShadow: 'none' }}
              >
                <HStack gap={1}>
                  <LuRotateCw size={14} />
                  <Text fontSize="sm">초기화</Text>
                </HStack>
              </BaseButton>
            )}
          </HStack>
        </Flex>
      </Box>
    </VStack>
  );
};

export default SearchFilterBar;

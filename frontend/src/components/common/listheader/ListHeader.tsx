import { Box, Flex, Text } from '@chakra-ui/react';
import Dropdown, {
  type DropdownOption,
} from '@/components/common/dropdown/Dropdown';

export interface ListHeaderProps {
  /** 총 아이템 개수 */
  totalCount: number;
  /** 정렬 옵션 */
  sortOptions: DropdownOption[];
  /** 선택된 정렬 값 */
  sortBy: string;
  /** 정렬 변경 핸들러 */
  onSortChange: (sort: string) => void;
  /** 세로 패딩 */
  py?: string | number;
}

const ListHeader = ({
  totalCount,
  sortOptions,
  sortBy,
  onSortChange,
  py = 2,
}: ListHeaderProps) => {
  return (
    <Flex justify="space-between" align="center" py={py}>
      <Text fontSize="sm" color="gray.600">
        총 {totalCount}개
      </Text>
      <Box minW="90px">
        <Dropdown
          options={sortOptions}
          size="xs"
          value={sortBy ? [sortBy] : []}
          onValueChange={(details) => {
            onSortChange(details.value[0] ?? '');
          }}
          fullWidth
          controlProps={{
            h: '36px',
            bg: 'white',
            rounded: 'md',
            fontSize: 'sm',
          }}
        />
      </Box>
    </Flex>
  );
};

export default ListHeader;

import React from 'react';
import { ButtonGroup, IconButton, Pagination } from '@chakra-ui/react';
import { LuChevronLeft, LuChevronRight } from 'react-icons/lu';

export interface CommonPaginationProps {
  count: number; // total items
  pageSize: number; // items per page
  page?: number; // 1-based current page (controlled)
  defaultPage?: number; // initial page (uncontrolled)
  onPageChange?: (page: number) => void;
  size?: 'xs' | 'sm' | 'md' | 'lg';
}

const CommonPagination: React.FC<CommonPaginationProps> = ({
  count,
  pageSize,
  page,
  defaultPage,
  onPageChange,
  size = 'xs',
}) => {
  return (
    <Pagination.Root
      count={count}
      pageSize={pageSize}
      page={page}
      defaultPage={defaultPage}
      onPageChange={(e) => onPageChange?.(e.page)}
    >
      <ButtonGroup variant="outline" size={size} wrap="wrap">
        <Pagination.PrevTrigger asChild>
          <IconButton
            aria-label="Previous page"
            variant="outline"
            colorPalette="gray"
            borderColor="gray.300"
            color="gray.600"
          >
            <LuChevronLeft />
          </IconButton>
        </Pagination.PrevTrigger>

        <Pagination.Items
          render={(item) => (
            <IconButton
              aria-label={`Go to page ${item.value}`}
              variant={{ base: 'outline', _selected: 'solid' }}
              colorPalette="gray"
              bg={{ base: 'transparent', _selected: 'gray.600' }}
              color={{ base: 'gray.600', _selected: 'white' }}
              borderColor={{ base: 'gray.300', _selected: 'gray.600' }}
            >
              {item.value}
            </IconButton>
          )}
        />

        <Pagination.NextTrigger asChild>
          <IconButton
            aria-label="Next page"
            variant="outline"
            colorPalette="gray"
            borderColor="gray.300"
            color="gray.600"
          >
            <LuChevronRight />
          </IconButton>
        </Pagination.NextTrigger>
      </ButtonGroup>
    </Pagination.Root>
  );
};

export default CommonPagination;

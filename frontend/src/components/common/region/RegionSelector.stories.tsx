import { useState } from 'react';
import type { Meta, StoryObj } from '@storybook/react';
import { Box, Text, VStack } from '@chakra-ui/react';
import RegionSelector, { type RegionSelectorProps } from './RegionSelector';

const meta = {
  title: 'Common/RegionSelector',
  component: RegionSelector,
  parameters: {
    layout: 'centered',
  },
  tags: ['autodocs'],
  decorators: [
    (Story) => (
      <Box p={8} minW="400px">
        <Story />
      </Box>
    ),
  ],
  args: {
    province: [],
    district: [],
    onProvinceChange: () => {},
    onDistrictChange: () => {},
  },
} satisfies Meta<typeof RegionSelector>;

export default meta;
type Story = StoryObj<typeof meta>;

// 기본 Wrapper 컴포넌트 (상태 관리)
const RegionSelectorWrapper = (args: Partial<RegionSelectorProps>) => {
  const [province, setProvince] = useState<string[]>(args.province || []);
  const [district, setDistrict] = useState<string[]>(args.district || []);

  return (
    <VStack align="stretch" gap={4}>
      <RegionSelector
        {...args}
        province={province}
        district={district}
        onProvinceChange={setProvince}
        onDistrictChange={setDistrict}
      />
      <Box p={4} bg="gray.100" borderRadius="md">
        <Text fontSize="sm" fontWeight="bold" mb={2}>
          선택된 값:
        </Text>
        <Text fontSize="sm">
          시/도: {province.length > 0 ? province[0] : '(없음)'}
        </Text>
        <Text fontSize="sm">
          구/군: {district.length > 0 ? district[0] : '(없음)'}
        </Text>
      </Box>
    </VStack>
  );
};

/**
 * 기본 RegionSelector 컴포넌트
 */
export const Default: Story = {
  render: (args) => <RegionSelectorWrapper {...args} />,
  args: {
    size: 'md',
  },
};

/**
 * 큰 크기 (Large)
 */
export const Large: Story = {
  render: (args) => <RegionSelectorWrapper {...args} />,
  args: {
    size: 'lg',
  },
};

/**
 * 작은 크기 (Small)
 */
export const Small: Story = {
  render: (args) => <RegionSelectorWrapper {...args} />,
  args: {
    size: 'sm',
  },
};

/**
 * 초기값이 설정된 경우
 */
export const WithInitialValue: Story = {
  render: (args) => <RegionSelectorWrapper {...args} />,
  args: {
    province: ['서울특별시'],
    district: ['강남구'],
    size: 'md',
  },
};

/**
 * 비활성화된 상태
 */
export const Disabled: Story = {
  render: (args) => <RegionSelectorWrapper {...args} />,
  args: {
    disabled: true,
    size: 'md',
  },
};

/**
 * 커스텀 Placeholder
 */
export const CustomPlaceholder: Story = {
  render: (args) => <RegionSelectorWrapper {...args} />,
  args: {
    provincePlaceholder: '시/도를 선택해주세요',
    districtPlaceholder: '구/군을 선택해주세요',
    size: 'md',
  },
};


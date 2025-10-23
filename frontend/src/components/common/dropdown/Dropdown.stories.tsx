import type { Meta, StoryObj } from "@storybook/react-vite";
import { VStack, HStack } from "@chakra-ui/react";
import Dropdown, { type DropdownOption } from "./Dropdown";

const meta: Meta<typeof Dropdown> = {
  title: "Components/Dropdown",
  component: Dropdown,
  tags: ["autodocs"],
  argTypes: {
    size: {
      control: "select",
      options: ["xs", "sm", "md", "lg"],
      description: "드롭다운 크기",
    },
    variant: {
      control: "select",
      options: ["outline", "subtle"],
      description: "드롭다운 변형 스타일",
    },
    disabled: {
      control: "boolean",
      description: "비활성화 상태",
    },
    required: {
      control: "boolean",
      description: "필수 입력 여부",
    },
    fullWidth: {
      control: "boolean",
      description: "전체 너비 사용 여부",
    },
  },
};

export default meta;
type Story = StoryObj<typeof Dropdown>;

// 기본 프레임워크 옵션
const frameworkOptions: DropdownOption[] = [
  { label: "React.js", value: "react" },
  { label: "Vue.js", value: "vue" },
  { label: "Angular", value: "angular" },
  { label: "Svelte", value: "svelte" },
];

// 국가 옵션
const countryOptions: DropdownOption[] = [
  { label: "대한민국", value: "kr" },
  { label: "미국", value: "us" },
  { label: "일본", value: "jp" },
  { label: "중국", value: "cn" },
  { label: "영국", value: "uk" },
];

// 기본 드롭다운
export const Default: Story = {
  args: {
    options: frameworkOptions,
    label: "프레임워크 선택",
    placeholder: "프레임워크를 선택하세요",
  },
};

// 크기 예제
export const Sizes: Story = {
  render: () => (
    <VStack gap={4} align="stretch" maxW="400px">
      <Dropdown
        options={frameworkOptions}
        label="Extra Small"
        size="xs"
        placeholder="선택하세요"
      />
      <Dropdown
        options={frameworkOptions}
        label="Small"
        size="sm"
        placeholder="선택하세요"
      />
      <Dropdown
        options={frameworkOptions}
        label="Medium"
        size="md"
        placeholder="선택하세요"
      />
      <Dropdown
        options={frameworkOptions}
        label="Large"
        size="lg"
        placeholder="선택하세요"
      />
    </VStack>
  ),
};

// 변형 스타일
export const Variants: Story = {
  render: () => (
    <VStack gap={4} align="stretch" maxW="400px">
      <Dropdown
        options={frameworkOptions}
        label="Outline (기본)"
        variant="outline"
        placeholder="선택하세요"
      />
      <Dropdown
        options={frameworkOptions}
        label="Subtle"
        variant="subtle"
        placeholder="선택하세요"
      />
    </VStack>
  ),
};

// 전체 너비
export const FullWidth: Story = {
  args: {
    options: countryOptions,
    label: "국가 선택",
    placeholder: "국가를 선택하세요",
    fullWidth: true,
  },
};

// 비활성화
export const Disabled: Story = {
  args: {
    options: frameworkOptions,
    label: "프레임워크 선택",
    placeholder: "선택할 수 없습니다",
    disabled: true,
  },
};

// 비활성화된 옵션 포함
export const WithDisabledOptions: Story = {
  args: {
    options: [
      { label: "React.js", value: "react" },
      { label: "Vue.js", value: "vue", disabled: true },
      { label: "Angular", value: "angular" },
      { label: "Svelte", value: "svelte", disabled: true },
    ],
    label: "프레임워크 선택",
    placeholder: "일부 옵션은 비활성화되어 있습니다",
  },
};

// 기본값 설정
export const WithDefaultValue: Story = {
  args: {
    options: frameworkOptions,
    label: "프레임워크 선택",
    placeholder: "프레임워크를 선택하세요",
    defaultValue: ["react"],
  },
};

// 필수 입력
export const Required: Story = {
  args: {
    options: countryOptions,
    label: "국가 선택 (필수)",
    placeholder: "국가를 선택하세요",
    required: true,
  },
};

// 실제 사용 예제
export const RealWorldExample: Story = {
  render: () => (
    <VStack gap={6} align="stretch" maxW="500px">
      <Dropdown
        options={[
          { label: "10개씩 보기", value: "10" },
          { label: "20개씩 보기", value: "20" },
          { label: "50개씩 보기", value: "50" },
          { label: "100개씩 보기", value: "100" },
        ]}
        label="페이지당 항목 수"
        size="sm"
        defaultValue={["20"]}
      />

      <Dropdown
        options={[
          { label: "최신순", value: "latest" },
          { label: "오래된순", value: "oldest" },
          { label: "인기순", value: "popular" },
          { label: "이름순", value: "name" },
        ]}
        label="정렬 기준"
        defaultValue={["latest"]}
      />

      <Dropdown
        options={[
          { label: "서울", value: "seoul" },
          { label: "부산", value: "busan" },
          { label: "대구", value: "daegu" },
          { label: "인천", value: "incheon" },
          { label: "광주", value: "gwangju" },
          { label: "대전", value: "daejeon" },
        ]}
        label="지역 선택"
        placeholder="거주 지역을 선택하세요"
        required
        fullWidth
      />

      <HStack gap={4}>
        <Dropdown
          options={[
            { label: "1990", value: "1990" },
            { label: "1991", value: "1991" },
            { label: "1992", value: "1992" },
            { label: "1993", value: "1993" },
            { label: "1994", value: "1994" },
            { label: "1995", value: "1995" },
          ]}
          label="출생 연도"
          placeholder="년"
          fullWidth
        />
        <Dropdown
          options={Array.from({ length: 12 }, (_, i) => ({
            label: `${i + 1}월`,
            value: String(i + 1),
          }))}
          label="출생 월"
          placeholder="월"
          fullWidth
        />
      </HStack>
    </VStack>
  ),
};

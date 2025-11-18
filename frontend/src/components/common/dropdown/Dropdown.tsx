import { forwardRef } from 'react';
import {
  Select as ChakraSelect,
  Portal,
  createListCollection,
} from '@chakra-ui/react';
import type { RefObject } from 'react';

export interface DropdownOption {
  label: string;
  value: string;
  disabled?: boolean;
}

export interface DropdownProps {
  /**
   * 드롭다운 옵션 목록
   */
  options: DropdownOption[];
  /**
   * 라벨 텍스트
   */
  label?: string;
  /**
   * placeholder 텍스트
   * @default "선택하세요"
   */
  placeholder?: string;
  /**
   * 크기
   * @default "md"
   */
  size?: 'xs' | 'sm' | 'md' | 'lg';
  /**
   * 변형 스타일
   * @default "outline"
   */
  variant?: 'outline' | 'subtle';
  /**
   * 비활성화 여부
   * @default false
   */
  disabled?: boolean;
  /**
   * 필수 입력 여부
   * @default false
   */
  required?: boolean;
  /**
   * 전체 너비 사용 여부
   * @default false
   */
  fullWidth?: boolean;
  /**
   * 선택된 값
   */
  value?: string[];
  /**
   * 기본 선택 값
   */
  defaultValue?: string[];
  /**
   * 값 변경 핸들러
   */
  onValueChange?: (details: { value: string[] }) => void;
  /**
   * name 속성 (form 제출용)
   */
  name?: string;
  /**
   * Portal container (모달 내부에서 사용할 때 필요)
   */
  portalContainer?: RefObject<HTMLElement | null>;
  /**
   * 내부 Control에 적용할 스타일/속성 (bg, borderColor, h 등)
   */
  controlProps?: Record<string, unknown>;
}

const Dropdown = forwardRef<HTMLDivElement, DropdownProps>(
  (
    {
      options,
      label,
      placeholder = '선택하세요',
      size = 'md',
      variant = 'outline',
      disabled = false,
      required = false,
      fullWidth = false,
      value,
      defaultValue,
      onValueChange,
      name,
      portalContainer,
      controlProps,
    },
    ref
  ) => {
    const collection = createListCollection({
      items: options,
    });

    return (
      <ChakraSelect.Root
        ref={ref}
        collection={collection}
        size={size}
        variant={variant}
        disabled={disabled}
        required={required}
        width={fullWidth ? 'full' : undefined}
        value={value}
        defaultValue={defaultValue}
        onValueChange={onValueChange}
        name={name}
        positioning={{ sameWidth: true }}
      >
        <ChakraSelect.HiddenSelect />
        {label && <ChakraSelect.Label>{label}</ChakraSelect.Label>}
        <ChakraSelect.Control {...controlProps}>
          <ChakraSelect.Trigger {...controlProps}>
            <ChakraSelect.ValueText placeholder={placeholder} />
          </ChakraSelect.Trigger>
          <ChakraSelect.IndicatorGroup gap={controlProps?.indicatorGap || undefined}>
            <ChakraSelect.Indicator
              css={{
                '[data-state=open] &': { transform: 'rotate(180deg)' },
              }}
              color={(controlProps?.indicatorColor as string) || 'gray.600'}
            />
          </ChakraSelect.IndicatorGroup>
        </ChakraSelect.Control>
        <Portal container={portalContainer}>
          <ChakraSelect.Positioner style={{ zIndex: 9999 }}>
            <ChakraSelect.Content
              maxH="300px"
              overflowY="auto"
              style={{
                scrollbarWidth: 'thin',
                scrollbarColor: '#cbd5e0 #f7fafc',
              }}
              css={{
                '&::-webkit-scrollbar': {
                  width: '8px',
                },
                '&::-webkit-scrollbar-track': {
                  background: '#f7fafc',
                  borderRadius: '4px',
                },
                '&::-webkit-scrollbar-thumb': {
                  background: '#cbd5e0',
                  borderRadius: '4px',
                },
                '&::-webkit-scrollbar-thumb:hover': {
                  background: '#a0aec0',
                },
              }}
            >
              {options.map((option) => (
                <ChakraSelect.Item key={option.value} item={option}>
                  {option.label}
                  <ChakraSelect.ItemIndicator />
                </ChakraSelect.Item>
              ))}
            </ChakraSelect.Content>
          </ChakraSelect.Positioner>
        </Portal>
      </ChakraSelect.Root>
    );
  }
);

Dropdown.displayName = 'Dropdown';

export default Dropdown;

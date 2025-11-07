import { useEffect, useState, useRef, type RefObject } from 'react';
import { VStack, Text } from '@chakra-ui/react';
import Dropdown, {
  type DropdownOption,
} from '@/components/common/dropdown/Dropdown';
import { PROVINCES, DISTRICTS } from '@/constants/regions';

export interface RegionSelectorProps {
  /** 선택된 시/도 값 (배열) */
  province: string[];
  /** 선택된 구/군 값 (배열) */
  district: string[];
  /** 시/도 변경 콜백 */
  onProvinceChange: (value: string[]) => void;
  /** 구/군 변경 콜백 */
  onDistrictChange: (value: string[]) => void;
  /** 비활성화 여부 */
  disabled?: boolean;
  /** Dropdown 크기 */
  size?: 'sm' | 'md' | 'lg';
  /** 시/도 placeholder */
  provincePlaceholder?: string;
  /** 구/군 placeholder */
  districtPlaceholder?: string;
  /** Portal container (모달 내부에서 사용할 때 필요) */
  portalContainer?: RefObject<HTMLElement | null>;
}

/**
 * 관심 지역 선택 컴포넌트
 * 시/도와 구/군을 선택할 수 있는 Dropdown 컴포넌트
 * 시/도 선택 시 자동으로 구/군 목록이 업데이트됨
 */
const RegionSelector = ({
  province,
  district,
  onProvinceChange,
  onDistrictChange,
  disabled = false,
  size = 'md',
  provincePlaceholder = '시/도 선택',
  districtPlaceholder = '시/군/구 선택',
  portalContainer,
}: RegionSelectorProps) => {
  const [availableDistricts, setAvailableDistricts] = useState<
    DropdownOption[]
  >([]);
  const prevProvinceRef = useRef<string[]>([]);

  // 시/도 변경 시 구/군 목록 업데이트
  useEffect(() => {
    const currentProvinceValue = province.length > 0 ? province[0] : '';
    const prevProvinceValue =
      prevProvinceRef.current.length > 0 ? prevProvinceRef.current[0] : '';

    if (province.length > 0) {
      const provinceValue = province[0];
      setAvailableDistricts(DISTRICTS[provinceValue] || []);

      // 시/도가 실제로 변경된 경우에만 구/군 선택 초기화
      if (
        currentProvinceValue !== prevProvinceValue &&
        prevProvinceValue !== ''
      ) {
        onDistrictChange([]);
      }
    } else {
      setAvailableDistricts([]);
      if (prevProvinceValue !== '') {
        onDistrictChange([]);
      }
    }

    prevProvinceRef.current = province;
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [province]);

  return (
    <VStack align="stretch" gap={3}>
      <Dropdown
        options={PROVINCES}
        placeholder={provincePlaceholder}
        value={province}
        onValueChange={(details) => onProvinceChange(details.value)}
        fullWidth
        size={size}
        disabled={disabled}
        portalContainer={portalContainer}
      />
      <Dropdown
        options={availableDistricts}
        placeholder={districtPlaceholder}
        value={district}
        onValueChange={(details) => onDistrictChange(details.value)}
        fullWidth
        size={size}
        disabled={disabled || availableDistricts.length === 0}
        portalContainer={portalContainer}
      />
      <Text fontSize="xs" color="gray.500">
        현재 MVP 지역만 포함하고 있습니다
      </Text>
    </VStack>
  );
};

export default RegionSelector;

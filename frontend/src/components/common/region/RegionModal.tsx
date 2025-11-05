import { useRef } from 'react';
import { Dialog, Portal, Text, VStack, IconButton } from '@chakra-ui/react';
import { FiX } from 'react-icons/fi';
import BaseButton from '@/components/common/basebutton/BaseButton';
import RegionSelector from '@/components/common/region/RegionSelector';

export interface RegionModalProps {
  /** 모달 열림/닫힘 상태 */
  open: boolean;
  /** 모달 상태 변경 핸들러 */
  onOpenChange: (details: { open: boolean }) => void;
  /** 선택된 시/도 값 */
  province: string[];
  /** 선택된 구/군 값 */
  district: string[];
  /** 시/도 변경 콜백 */
  onProvinceChange: (value: string[]) => void;
  /** 구/군 변경 콜백 */
  onDistrictChange: (value: string[]) => void;
  /** 확인 버튼 클릭 핸들러 */
  onConfirm?: () => void;
}

/**
 * 지역 선택 모달 컴포넌트
 */
const RegionModal = ({
  open,
  onOpenChange,
  province,
  district,
  onProvinceChange,
  onDistrictChange,
  onConfirm,
}: RegionModalProps) => {
  const dialogContentRef = useRef<HTMLDivElement>(null);

  const handleConfirm = () => {
    if (onConfirm) {
      onConfirm();
    }
    onOpenChange({ open: false });
  };

  return (
    <Dialog.Root
      open={open}
      onOpenChange={onOpenChange}
      placement="center"
      size="md"
    >
      <Portal>
        <Dialog.Backdrop />
        <Dialog.Positioner>
          <Dialog.Content overflow="visible" ref={dialogContentRef}>
            <Dialog.Header>
              <Dialog.Title>
                <Text fontSize="xl" fontWeight="bold">
                  지역 선택
                </Text>
              </Dialog.Title>
              <Dialog.CloseTrigger asChild>
                <IconButton
                  variant="ghost"
                  aria-label="닫기"
                  position="absolute"
                  top="4"
                  right="4"
                >
                  <FiX />
                </IconButton>
              </Dialog.CloseTrigger>
            </Dialog.Header>
            <Dialog.Body py="6" overflow="visible">
              <VStack gap="4" align="stretch">
                <Text fontSize="sm" color="gray.600">
                  관심 지역을 선택해주세요.
                </Text>
                <RegionSelector
                  province={province}
                  district={district}
                  onProvinceChange={onProvinceChange}
                  onDistrictChange={onDistrictChange}
                  size="md"
                  portalContainer={dialogContentRef}
                />
              </VStack>
            </Dialog.Body>
            <Dialog.Footer>
              <BaseButton onClick={handleConfirm} w="full">
                확인
              </BaseButton>
            </Dialog.Footer>
          </Dialog.Content>
        </Dialog.Positioner>
      </Portal>
    </Dialog.Root>
  );
};

export default RegionModal;

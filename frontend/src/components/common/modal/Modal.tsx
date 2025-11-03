import React from "react";
import { Dialog, HStack, Text, Portal, IconButton } from "@chakra-ui/react";
import { LuX } from "react-icons/lu";
import BaseButton from "@/components/common/basebutton/BaseButton";

export interface ModalProps {
  /**
   * 모달 열림/닫힘 상태
   */
  open: boolean;

  /**
   * 모달 상태 변경 핸들러
   */
  onOpenChange: (details: { open: boolean }) => void;

  /**
   * 모달 제목
   */
  title: string;

  /**
   * 모달 본문 내용
   */
  children: React.ReactNode;

  /**
   * 모달 크기 (기본값: "xl")
   */
  size?: "xs" | "sm" | "md" | "lg" | "xl" | "cover" | "full";

  /**
   * 확인 버튼 텍스트 (기본값: "확인")
   */
  confirmText?: string;

  /**
   * 취소 버튼 텍스트 (기본값: "취소")
   */
  cancelText?: string;

  /**
   * 확인 버튼 클릭 핸들러 (제공 시 확인 버튼 표시)
   */
  onConfirm?: () => void;

  /**
   * 취소 버튼 클릭 핸들러 (제공 시 취소 버튼 표시, 미제공 시 기본 onOpenChange 호출)
   */
  onCancel?: () => void;

  /**
   * 확인 버튼 색상 (기본값: "black")
   */
  confirmColor?: "black" | "gray";

  /**
   * 취소 버튼 색상 (기본값: "gray")
   */
  cancelColor?: "black" | "gray";

  /**
   * 커스텀 푸터 영역 (제공 시 기본 버튼 대신 사용)
   */
  footer?: React.ReactNode;

  /**
   * 모달 내용 영역 최대 높이 (기본값: "90vh")
   */
  maxHeight?: string;

  /**
   * 모달 내용이 넘칠 때 스크롤 가능 여부 (기본값: true)
   */
  scrollable?: boolean;
}

const Modal: React.FC<ModalProps> = ({
  open,
  onOpenChange,
  title,
  children,
  size = "xl",
  confirmText = "확인",
  cancelText = "취소",
  onConfirm,
  onCancel,
  confirmColor = "black",
  cancelColor = "gray",
  footer,
  maxHeight = "90vh",
  scrollable = true,
}) => {
  const handleCancel = () => {
    if (onCancel) {
      onCancel();
    } else {
      onOpenChange({ open: false });
    }
  };

  const handleConfirm = () => {
    if (onConfirm) {
      onConfirm();
    }
    // onConfirm 실행 후 모달 닫기
    onOpenChange({ open: false });
  };

  return (
    <Dialog.Root
      open={open}
      onOpenChange={onOpenChange}
      placement="center"
      size={size}
    >
      <Portal>
        <Dialog.Backdrop />
        <Dialog.Positioner>
          <Dialog.Content maxH={maxHeight}>
            <Dialog.Header
              borderBottom="1px"
              borderColor="gray.200"
              pb="4"
              position="relative"
            >
              <Dialog.Title>
                <Text fontSize="2xl" fontWeight="bold">
                  {title}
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
                  <LuX />
                </IconButton>
              </Dialog.CloseTrigger>
            </Dialog.Header>

            <Dialog.Body overflowY={scrollable ? "auto" : "visible"} py="6">
              {children}
            </Dialog.Body>

            {(onConfirm || onCancel || footer) && (
              <Dialog.Footer borderTop="1px" borderColor="gray.200" pt="4">
                {footer ? (
                  footer
                ) : onConfirm && onCancel ? (
                  <HStack gap="3" w="full">
                    <BaseButton
                      type="button"
                      onClick={handleConfirm}
                      flex="1"
                      color={confirmColor}
                    >
                      {confirmText}
                    </BaseButton>
                    <BaseButton
                      type="button"
                      onClick={handleCancel}
                      flex="1"
                      color={cancelColor}
                    >
                      {cancelText}
                    </BaseButton>
                  </HStack>
                ) : onConfirm ? (
                  <BaseButton
                    type="button"
                    onClick={handleConfirm}
                    w="full"
                    color={confirmColor}
                  >
                    {confirmText}
                  </BaseButton>
                ) : onCancel ? (
                  <BaseButton
                    type="button"
                    onClick={handleCancel}
                    w="full"
                    color={cancelColor}
                  >
                    {cancelText}
                  </BaseButton>
                ) : null}
              </Dialog.Footer>
            )}
          </Dialog.Content>
        </Dialog.Positioner>
      </Portal>
    </Dialog.Root>
  );
};

export default Modal;

import { Dialog, Portal, Button, Text, HStack } from '@chakra-ui/react';

export interface DeleteConfirmModalProps {
  /**
   * 모달 열림/닫힘 상태
   */
  isOpen: boolean;

  /**
   * 모달 상태 변경 핸들러
   */
  onClose: () => void;

  /**
   * 삭제 확인 핸들러
   */
  onConfirm: () => void;

  /**
   * 삭제 중 상태
   */
  isDeleting?: boolean;

  /**
   * 모달 제목 (기본값: "삭제")
   */
  title?: string;

  /**
   * 모달 본문 메시지 (기본값: "정말 삭제하시겠습니까?")
   */
  message?: string;

  /**
   * 경고 메시지 (기본값: "삭제된 항목은 복구할 수 없습니다.")
   */
  warningMessage?: string | null;
}

const DeleteConfirmModal = ({
  isOpen,
  onClose,
  onConfirm,
  isDeleting = false,
  title = '삭제',
  message = '정말 삭제하시겠습니까?',
  warningMessage = null,
}: DeleteConfirmModalProps) => {
  return (
    <Dialog.Root open={isOpen} onOpenChange={(e) => !e.open && onClose()}>
      <Portal>
        <Dialog.Backdrop />
        <Dialog.Positioner>
          <Dialog.Content>
            <Dialog.Header>
              <Dialog.Title>{title}</Dialog.Title>
            </Dialog.Header>
            <Dialog.Body>
              <Text>{message}</Text>
              {warningMessage && (
                <Text textStyle="body-sm" color="gray.500" mt={2}>
                  {warningMessage}
                </Text>
              )}
            </Dialog.Body>
            <Dialog.Footer>
              <HStack gap={2}>
                <Button variant="outline" onClick={onClose}>
                  취소
                </Button>
                <Button
                  variant="solid"
                  bg="gray.900"
                  color="white"
                  _hover={{ bg: 'gray.800' }}
                  _active={{ bg: 'gray.700' }}
                  onClick={onConfirm}
                  disabled={isDeleting}
                >
                  {isDeleting ? '삭제 중...' : '삭제'}
                </Button>
              </HStack>
            </Dialog.Footer>
          </Dialog.Content>
        </Dialog.Positioner>
      </Portal>
    </Dialog.Root>
  );
};

export default DeleteConfirmModal;

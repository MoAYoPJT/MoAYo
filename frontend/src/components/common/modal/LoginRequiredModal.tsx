import { Dialog, Portal, Button, Text } from '@chakra-ui/react';
import { useNavigate } from 'react-router-dom';

export interface LoginRequiredModalProps {
  /**
   * 모달 열림/닫힘 상태
   */
  isOpen: boolean;

  /**
   * 모달 상태 변경 핸들러
   */
  onClose: () => void;

  /**
   * 모달 본문 메시지 (기본값: "이 기능을 사용하려면 로그인해주세요.")
   */
  message?: string;
}

const LoginRequiredModal = ({
  isOpen,
  onClose,
  message = '이 기능을 사용하려면 로그인해주세요.',
}: LoginRequiredModalProps) => {
  const navigate = useNavigate();

  const handleConfirm = () => {
    onClose();
    navigate('/login');
  };

  return (
    <Dialog.Root open={isOpen} onOpenChange={(e) => !e.open && onClose()}>
      <Portal>
        <Dialog.Backdrop />
        <Dialog.Positioner>
          <Dialog.Content>
            <Dialog.Header>
              <Dialog.Title>로그인이 필요합니다</Dialog.Title>
            </Dialog.Header>
            <Dialog.Body>
              <Text>{message}</Text>
            </Dialog.Body>
            <Dialog.Footer>
              <Button variant="outline" onClick={onClose}>
                취소
              </Button>
              <Button
                variant="solid"
                bg="orange.500"
                color="white"
                _hover={{ bg: 'orange.600' }}
                _active={{ bg: 'orange.700' }}
                onClick={handleConfirm}
              >
                확인
              </Button>
            </Dialog.Footer>
          </Dialog.Content>
        </Dialog.Positioner>
      </Portal>
    </Dialog.Root>
  );
};

export default LoginRequiredModal;


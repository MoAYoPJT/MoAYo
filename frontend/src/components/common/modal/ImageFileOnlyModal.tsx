import { Dialog, Portal, Button, Text, VStack, Box } from '@chakra-ui/react';

export interface ImageFileOnlyModalProps {
  /**
   * 모달 열림/닫힘 상태
   */
  isOpen: boolean;

  /**
   * 모달 닫기 핸들러
   */
  onClose: () => void;

  /**
   * 선택할 수 없는 파일 목록
   */
  invalidFiles: string[];
}

const ImageFileOnlyModal = ({
  isOpen,
  onClose,
  invalidFiles,
}: ImageFileOnlyModalProps) => {
  return (
    <Dialog.Root open={isOpen} onOpenChange={(e) => !e.open && onClose()}>
      <Portal>
        <Dialog.Backdrop />
        <Dialog.Positioner>
          <Dialog.Content>
            <Dialog.Header>
              <Dialog.Title>이미지 파일만 선택 가능</Dialog.Title>
            </Dialog.Header>
            <Dialog.Body>
              <VStack align="stretch" gap={2}>
                <Text>이미지 파일만 선택할 수 있습니다.</Text>
                {invalidFiles.length > 0 && (
                  <Text textStyle="body-sm" color="gray.600">
                    선택할 수 없는 파일:
                  </Text>
                )}
                {invalidFiles.length > 0 && (
                  <Box
                    bg="gray.50"
                    p={3}
                    rounded="md"
                    maxH="200px"
                    overflowY="auto"
                  >
                    <VStack align="stretch" gap={1}>
                      {invalidFiles.map((fileName, index) => (
                        <Text key={index} textStyle="body-sm" color="gray.700">
                          • {fileName}
                        </Text>
                      ))}
                    </VStack>
                  </Box>
                )}
              </VStack>
            </Dialog.Body>
            <Dialog.Footer>
              <Button
                variant="solid"
                bg="gray.900"
                color="white"
                _hover={{ bg: 'gray.800' }}
                _active={{ bg: 'gray.700' }}
                onClick={onClose}
                w="full"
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

export default ImageFileOnlyModal;


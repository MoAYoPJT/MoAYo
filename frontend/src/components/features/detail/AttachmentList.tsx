import { Box, HStack, Text, VStack, Icon, Separator } from '@chakra-ui/react';
import { LuDownload, LuFileText } from 'react-icons/lu';
import type { Attachment } from '@/mocks/api';

export interface AttachmentListProps {
  attachments: Attachment[];
}

const AttachmentList = ({ attachments }: AttachmentListProps) => {
  if (!attachments || attachments.length === 0) {
    return null;
  }

  return (
    <Box mt={6}>
      <Separator borderColor="gray.300" mb={4} />

      <VStack align="stretch" gap={0}>
        {/* 헤더 */}
        <HStack
          py={2}
          px={3}
          bg="gray.50"
          borderRadius="md"
          borderBottom="1px solid"
          borderColor="gray.200"
        >
          <Icon as={LuFileText} boxSize={4} color="gray.600" />
          <Text fontSize="sm" fontWeight="semibold" color="gray.700">
            첨부파일 ({attachments.length})
          </Text>
        </HStack>

        {/* 파일 목록 */}
        <VStack align="stretch" gap={0} bg="white">
          {attachments.map((attachment, index) => (
            <Box key={`${attachment.file_name}-${index}`}>
              <HStack
                py={3}
                px={3}
                justify="space-between"
                _hover={{
                  bg: 'gray.50',
                  cursor: 'pointer',
                }}
                transition="background 0.2s"
                onClick={() => window.open(attachment.file_url, '_blank')}
              >
                <HStack flex={1} gap={3}>
                  <Icon as={LuFileText} boxSize={5} color="gray.500" />
                  <Text
                    fontSize="sm"
                    fontWeight="medium"
                    color="gray.800"
                    wordBreak="break-all"
                  >
                    {attachment.file_name}
                  </Text>
                </HStack>
                <Icon
                  as={LuDownload}
                  boxSize={5}
                  color="gray.400"
                  _groupHover={{ color: 'brand.500' }}
                />
              </HStack>
              {index < attachments.length - 1 && (
                <Separator borderColor="gray.100" />
              )}
            </Box>
          ))}
        </VStack>
      </VStack>
    </Box>
  );
};

export default AttachmentList;

import { VStack, Text, chakra } from '@chakra-ui/react';
import { Link as RouterLink } from 'react-router-dom';

const AnnouncementLink = chakra(RouterLink);

export interface AnnouncementEmbedProps {
  announcementId: number;
  announcementTitle: string;
  announcementSummary?: string | null;
  onClick?: (announcementId: number) => void;
  disableLink?: boolean; // 목록에서 사용 시 링크 비활성화
}

const AnnouncementEmbed = ({
  announcementId,
  announcementTitle,
  announcementSummary,
  onClick,
  disableLink = false,
}: AnnouncementEmbedProps) => {
  if (onClick) {
    return (
      <chakra.button
        type="button"
        onClick={() => onClick(announcementId)}
        bg="white"
        borderRadius="lg"
        borderWidth="1px"
        borderColor="gray.200"
        textAlign="left"
        px="4"
        py="3"
        _hover={{ bg: 'gray.50' }}
        transition="background-color 0.2s ease"
        width="100%"
      >
        <VStack align="stretch" gap="1">
          <Text fontSize="sm" fontWeight="semibold" color="gray.800">
            {announcementTitle}
          </Text>
          {announcementSummary ? (
            <Text fontSize="xs" color="gray.600" lineClamp={2}>
              {announcementSummary}
            </Text>
          ) : null}
        </VStack>
      </chakra.button>
    );
  }

  return (
    <AnnouncementLink
      to={`/notice/${announcementId}`}
      bg="white"
      borderRadius="lg"
      borderWidth="1px"
      borderColor="gray.200"
      textAlign="left"
      px="4"
      py="3"
      _hover={disableLink ? {} : { bg: 'gray.50' }}
      transition="background-color 0.2s ease"
      display="block"
      pointerEvents={disableLink ? "none" : "auto"}
      cursor={disableLink ? "default" : "pointer"}
    >
      <VStack align="stretch" gap="1">
        <Text fontSize="sm" fontWeight="semibold" color="gray.800">
          {announcementTitle}
        </Text>
        {announcementSummary ? (
          <Text fontSize="xs" color="gray.600" lineClamp={2}>
            {announcementSummary}
          </Text>
        ) : null}
      </VStack>
    </AnnouncementLink>
  );
};

export default AnnouncementEmbed;


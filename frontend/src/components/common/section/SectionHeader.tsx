import { Box, Text } from '@chakra-ui/react';

interface SectionHeaderProps {
  title: string;
  sub: string;
  color?: string;
  subColor?: string;
}

const SectionHeader: React.FC<SectionHeaderProps> = ({
  title,
  sub,
  color,
  subColor,
}) => {
  return (
    <Box pt={4} pb={4} minHeight="124px">
      <Text textStyle="heading-xl" color={color}>
        {title}
      </Text>
      <Text textStyle="caption_sm" color={subColor || 'gray.500'}>
        {sub}
      </Text>
    </Box>
  );
};

export default SectionHeader;

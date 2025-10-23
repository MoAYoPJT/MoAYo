import { VStack, HStack, Box, Text, Icon, Progress } from "@chakra-ui/react";
import { LuUserPlus } from "react-icons/lu";

interface SignupHeaderProps {
  currentStep: number;
  totalSteps?: number;
}

const SignupHeader = ({ currentStep, totalSteps = 3 }: SignupHeaderProps) => {
  const progressValue = (currentStep / totalSteps) * 100;

  return (
    <VStack gap={4} align="stretch">
      {/* 아이콘과 단계 텍스트 */}
      <HStack justify="space-between" align="start">
        <Box
          bg="brand.500"
          borderRadius="lg"
          p={3}
          display="flex"
          alignItems="center"
          justifyContent="center"
        >
          <Icon as={LuUserPlus} color="white" boxSize={6} />
        </Box>
        <Text textStyle="body-sm" color="gray.500" fontWeight="medium">
          {currentStep}/{totalSteps}
        </Text>
      </HStack>

      {/* 진행률 표시기 */}
      <Progress.Root
        value={progressValue}
        w="full"
        colorPalette="brand"
        size="xs"
      >
        <Progress.Track bg="gray.200" borderRadius="full" h="6px">
          <Progress.Range borderRadius="full" />
        </Progress.Track>
      </Progress.Root>

      {/* 제목 */}
      <Text textStyle="heading-md" color="gray.800">
        회원가입
      </Text>
    </VStack>
  );
};

export default SignupHeader;

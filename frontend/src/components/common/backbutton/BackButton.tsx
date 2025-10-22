import { Button, Flex, Icon } from "@chakra-ui/react";
import { ArrowLeft } from "lucide-react";

export interface BackButtonProps {
  onBack?: () => void;
}

const BackButton = ({ onBack }: BackButtonProps) => {
  return (
    <Flex>
      <Button variant="ghost" onClick={onBack} alignSelf="flex-start">
        <Icon as={ArrowLeft} />
        뒤로가기
      </Button>
    </Flex>
  );
};

export default BackButton;

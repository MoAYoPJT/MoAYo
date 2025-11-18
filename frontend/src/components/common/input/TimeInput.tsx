import { HStack, VStack, IconButton, Text, Input, Box } from '@chakra-ui/react';
import { forwardRef, useState, useRef, useEffect } from 'react';
import { LuChevronUp, LuChevronDown } from 'react-icons/lu';

export interface TimeInputProps {
  hour: number;
  minute: number;
  onHourChange: (hour: number) => void;
  onMinuteChange: (minute: number) => void;
  size?: 'xs' | 'sm' | 'md' | 'lg';
  disabled?: boolean;
}

const TimeInput = forwardRef<HTMLDivElement, TimeInputProps>(
  ({ hour, minute, onHourChange, onMinuteChange, disabled }, ref) => {
    const [isEditingHour, setIsEditingHour] = useState(false);
    const [isEditingMinute, setIsEditingMinute] = useState(false);
    const [hourInput, setHourInput] = useState(
      hour.toString().padStart(2, '0')
    );
    const [minuteInput, setMinuteInput] = useState(
      minute.toString().padStart(2, '0')
    );
    const hourInputRef = useRef<HTMLInputElement>(null);
    const minuteInputRef = useRef<HTMLInputElement>(null);

    useEffect(() => {
      setHourInput(hour.toString().padStart(2, '0'));
    }, [hour]);

    useEffect(() => {
      setMinuteInput(minute.toString().padStart(2, '0'));
    }, [minute]);

    useEffect(() => {
      if (isEditingHour && hourInputRef.current) {
        hourInputRef.current.focus();
        hourInputRef.current.select();
      }
    }, [isEditingHour]);

    useEffect(() => {
      if (isEditingMinute && minuteInputRef.current) {
        minuteInputRef.current.focus();
        minuteInputRef.current.select();
      }
    }, [isEditingMinute]);
    const handleHourIncrement = () => {
      const newHour = (hour + 1) % 24;
      onHourChange(newHour);
    };

    const handleHourDecrement = () => {
      const newHour = hour === 0 ? 23 : hour - 1;
      onHourChange(newHour);
    };

    const handleMinuteIncrement = () => {
      const newMinute = (minute + 1) % 60;
      onMinuteChange(newMinute);
    };

    const handleMinuteDecrement = () => {
      const newMinute = minute === 0 ? 59 : minute - 1;
      onMinuteChange(newMinute);
    };

    const handleHourDoubleClick = () => {
      if (!disabled) {
        setIsEditingHour(true);
      }
    };

    const handleMinuteDoubleClick = () => {
      if (!disabled) {
        setIsEditingMinute(true);
      }
    };

    const handleHourInputChange = (e: React.ChangeEvent<HTMLInputElement>) => {
      const value = e.target.value.replace(/\D/g, ''); // 숫자만 허용
      if (value.length <= 2) {
        setHourInput(value);
      }
    };

    const handleHourInputBlur = () => {
      const numValue = parseInt(hourInput, 10);
      if (!isNaN(numValue) && numValue >= 0 && numValue <= 23) {
        onHourChange(numValue);
      } else {
        setHourInput(hour.toString().padStart(2, '0'));
      }
      setIsEditingHour(false);
    };

    const handleHourInputKeyDown = (
      e: React.KeyboardEvent<HTMLInputElement>
    ) => {
      if (e.key === 'Enter') {
        handleHourInputBlur();
      } else if (e.key === 'Escape') {
        setHourInput(hour.toString().padStart(2, '0'));
        setIsEditingHour(false);
      }
    };

    const handleMinuteInputChange = (
      e: React.ChangeEvent<HTMLInputElement>
    ) => {
      const value = e.target.value.replace(/\D/g, ''); // 숫자만 허용
      if (value.length <= 2) {
        setMinuteInput(value);
      }
    };

    const handleMinuteInputBlur = () => {
      const numValue = parseInt(minuteInput, 10);
      if (!isNaN(numValue) && numValue >= 0 && numValue <= 59) {
        onMinuteChange(numValue);
      } else {
        setMinuteInput(minute.toString().padStart(2, '0'));
      }
      setIsEditingMinute(false);
    };

    const handleMinuteInputKeyDown = (
      e: React.KeyboardEvent<HTMLInputElement>
    ) => {
      if (e.key === 'Enter') {
        handleMinuteInputBlur();
      } else if (e.key === 'Escape') {
        setMinuteInput(minute.toString().padStart(2, '0'));
        setIsEditingMinute(false);
      }
    };

    return (
      <Box
        ref={ref}
        display="flex"
        alignItems="center"
        justifyContent="center"
        w="full"
      >
        <HStack gap={4} align="center" justify="center">
          {/* 시간 선택 */}
          <VStack gap={1} align="center">
            <IconButton
              aria-label="시간 증가"
              size="xs"
              variant="ghost"
              onClick={handleHourIncrement}
              disabled={disabled || isEditingMinute}
              bg="transparent"
              color="gray.600"
              _hover={{ bg: 'gray.100', color: 'brand.500' }}
              _active={{ bg: 'gray.200' }}
              transition="all 0.2s"
            >
              <LuChevronUp />
            </IconButton>
            <Box
              w="2.5ch"
              h="28px"
              display="flex"
              alignItems="center"
              justifyContent="center"
              position="relative"
              py={1}
            >
              {isEditingHour ? (
                <Input
                  ref={hourInputRef}
                  value={hourInput}
                  onChange={handleHourInputChange}
                  onBlur={handleHourInputBlur}
                  onKeyDown={handleHourInputKeyDown}
                  w="2.5ch"
                  h="28px"
                  textAlign="center"
                  fontSize="xl"
                  fontWeight="bold"
                  p={0}
                  m={0}
                  border="none"
                  bg="transparent"
                  position="absolute"
                  _focus={{
                    border: 'none',
                    boxShadow: 'none',
                    outline: 'none',
                  }}
                />
              ) : (
                <Text
                  fontSize="xl"
                  fontWeight="bold"
                  w="2.5ch"
                  textAlign="center"
                  color="gray.800"
                  cursor="pointer"
                  onDoubleClick={handleHourDoubleClick}
                  _hover={{ color: 'brand.500' }}
                  lineHeight="28px"
                  position="absolute"
                  transition="color 0.2s"
                >
                  {hour.toString().padStart(2, '0')}
                </Text>
              )}
            </Box>
            <IconButton
              aria-label="시간 감소"
              size="xs"
              variant="ghost"
              onClick={handleHourDecrement}
              disabled={disabled || isEditingMinute}
              bg="transparent"
              color="gray.600"
              _hover={{ bg: 'gray.100', color: 'brand.500' }}
              _active={{ bg: 'gray.200' }}
              transition="all 0.2s"
            >
              <LuChevronDown />
            </IconButton>
          </VStack>

          {/* 구분자 */}
          <Box
            display="flex"
            alignItems="center"
            justifyContent="center"
            h="full"
            w="fit-content"
            px={1}
          >
            <Text
              fontSize="2xl"
              fontWeight="bold"
              color="gray.500"
              lineHeight="1"
              textAlign="center"
            >
              :
            </Text>
          </Box>

          {/* 분 선택 */}
          <VStack gap={1} align="center">
            <IconButton
              aria-label="분 증가"
              size="xs"
              variant="ghost"
              onClick={handleMinuteIncrement}
              disabled={disabled || isEditingHour}
              bg="transparent"
              color="gray.600"
              _hover={{ bg: 'gray.100', color: 'brand.500' }}
              _active={{ bg: 'gray.200' }}
              transition="all 0.2s"
            >
              <LuChevronUp />
            </IconButton>
            <Box
              w="2.5ch"
              h="28px"
              display="flex"
              alignItems="center"
              justifyContent="center"
              position="relative"
              py={1}
            >
              {isEditingMinute ? (
                <Input
                  ref={minuteInputRef}
                  value={minuteInput}
                  onChange={handleMinuteInputChange}
                  onBlur={handleMinuteInputBlur}
                  onKeyDown={handleMinuteInputKeyDown}
                  w="2.5ch"
                  h="28px"
                  textAlign="center"
                  fontSize="xl"
                  fontWeight="bold"
                  p={0}
                  m={0}
                  border="none"
                  bg="transparent"
                  position="absolute"
                  _focus={{
                    border: 'none',
                    boxShadow: 'none',
                    outline: 'none',
                  }}
                />
              ) : (
                <Text
                  fontSize="xl"
                  fontWeight="bold"
                  w="2.5ch"
                  textAlign="center"
                  color="gray.800"
                  cursor="pointer"
                  onDoubleClick={handleMinuteDoubleClick}
                  _hover={{ color: 'brand.500' }}
                  lineHeight="28px"
                  position="absolute"
                  transition="color 0.2s"
                >
                  {minute.toString().padStart(2, '0')}
                </Text>
              )}
            </Box>
            <IconButton
              aria-label="분 감소"
              size="xs"
              variant="ghost"
              onClick={handleMinuteDecrement}
              disabled={disabled || isEditingHour}
              bg="transparent"
              color="gray.600"
              _hover={{ bg: 'gray.100', color: 'brand.500' }}
              _active={{ bg: 'gray.200' }}
              transition="all 0.2s"
            >
              <LuChevronDown />
            </IconButton>
          </VStack>
        </HStack>
      </Box>
    );
  }
);

TimeInput.displayName = 'TimeInput';

export default TimeInput;

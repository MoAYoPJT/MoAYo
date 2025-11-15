import {
  Input,
  InputGroup,
  IconButton,
  Field,
  HStack,
  Button,
  Box,
  type InputProps,
} from "@chakra-ui/react";
import * as React from "react";
import { LuEye, LuEyeOff } from "react-icons/lu";

interface TextInputProps extends InputProps {
  value: string;
  onChange: (e: React.ChangeEvent<HTMLInputElement>) => void;
  type?: "text" | "password" | "email" | "number" | "tel" | "url";
  label?: string;
  errorText?: string;
  successText?: string;
  helperText?: string;
  required?: boolean;
  showDuplicateCheck?: boolean;
  onDuplicateCheck?: () => void;
  duplicateCheckDisabled?: boolean;
  showEmailVerification?: boolean;
  onEmailVerification?: () => void;
  emailVerificationDisabled?: boolean;
  emailVerificationLoading?: boolean;
  emailVerificationText?: string;
  emailVerificationColorPalette?: string;
}

const TextInput = React.forwardRef<HTMLInputElement, TextInputProps>(
  (
    {
      value,
      onChange,
      placeholder,
      type = "text",
      label,
      errorText,
      successText,
      helperText,
      required,
      showDuplicateCheck = false,
      onDuplicateCheck,
      duplicateCheckDisabled = false,
      showEmailVerification = false,
      onEmailVerification,
      emailVerificationDisabled = false,
      emailVerificationLoading = false,
      emailVerificationText = "인증",
      emailVerificationColorPalette = "brand",
      ...rest
    },
    ref
  ) => {
    const [showPassword, setShowPassword] = React.useState(false);

    const renderInput = () => {
      // type이 password일 때만 InputGroup 사용
      if (type === "password") {
        return (
          <InputGroup
            endElement={
              <IconButton
                tabIndex={-1}
                me="-2"
                aspectRatio="square"
                size="sm"
                variant="ghost"
                height="calc(100% - 4px)"
                aria-label="Toggle password visibility"
                _hover={{ bg: "transparent" }}
                onPointerDown={(e) => {
                  if (rest.disabled) return;
                  if (e.button !== 0) return;
                  e.preventDefault();
                  setShowPassword(!showPassword);
                }}
              >
                {showPassword ? <LuEyeOff /> : <LuEye />}
              </IconButton>
            }
            w="full"
          >
            <Input
              ref={ref}
              type={showPassword ? "text" : "password"}
              value={value}
              onChange={onChange}
              placeholder={placeholder}
              w="full"
              h="36px"
              bg="white"
              borderRadius="md"
              borderColor="gray.300"
              textStyle="body_md"
              _placeholder={{ color: "gray.400" }}
              _focus={{
                borderColor: "blue.300",
                boxShadow: "0 0 0 1px #A4B8FB",
              }}
              _invalid={{
                borderColor: "red.500",
                _focus: {
                  borderColor: "red.500",
                  boxShadow: "0 0 0 1px #F56565",
                },
              }}
              {...rest}
            />
          </InputGroup>
        );
      }

      // 일반 Input
      return (
        <Input
          ref={ref}
          type={type}
          value={value}
          onChange={onChange}
          placeholder={placeholder}
          w="full"
          h="36px"
          bg="white"
          borderRadius="md"
          borderColor="gray.300"
          textStyle="body_md"
          _placeholder={{ color: "gray.400" }}
          _focus={{
            borderColor: "blue.300",
            boxShadow: "0 0 0 1px #A4B8FB",
          }}
          _invalid={{
            borderColor: "red.500",
            _focus: {
              borderColor: "red.500",
              boxShadow: "0 0 0 1px #F56565",
            },
          }}
          {...rest}
        />
      );
    };

    // label이나 errorText, successText, helperText가 있으면 Field로 감싸기
    if (label || errorText || successText || helperText) {
      return (
        <Field.Root required={required} invalid={!!errorText} minH="85px">
          {label && (
            <Field.Label>
              {label}
              {required && <Field.RequiredIndicator />}
            </Field.Label>
          )}
          {showDuplicateCheck ? (
            <HStack gap={2} align="center" w="full">
              <Box flex={1}>{renderInput()}</Box>
              <Button
                size="sm"
                variant="outline"
                colorPalette="gray"
                onClick={onDuplicateCheck}
                disabled={duplicateCheckDisabled}
                minW="80px"
                h="36px"
                alignSelf="flex-end"
              >
                중복확인
              </Button>
            </HStack>
          ) : showEmailVerification ? (
            <HStack gap={2} align="center" w="full">
              <Box flex={1}>{renderInput()}</Box>
              <Button
                size="sm"
                variant="outline"
                colorPalette={emailVerificationColorPalette}
                onClick={onEmailVerification}
                disabled={emailVerificationDisabled}
                loading={emailVerificationLoading}
                minW="80px"
                h="36px"
                alignSelf="flex-end"
              >
                {emailVerificationText}
              </Button>
            </HStack>
          ) : (
            renderInput()
          )}
          {helperText && <Field.HelperText>{helperText}</Field.HelperText>}
          {errorText && <Field.ErrorText>{errorText}</Field.ErrorText>}
          {successText && !errorText && (
            <Field.HelperText color="green.500">{successText}</Field.HelperText>
          )}
        </Field.Root>
      );
    }

    // label 등이 없으면 Input만 반환
    return renderInput();
  }
);

export default TextInput;

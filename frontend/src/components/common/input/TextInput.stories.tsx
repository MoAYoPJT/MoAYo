import type { Meta, StoryObj } from "@storybook/react-vite";
import TextInput from "./TextInput";
import React, { useState } from "react";

const meta: Meta<typeof TextInput> = {
  title: "Components/TextInput",
  component: TextInput,
  tags: ["autodocs"],
  argTypes: {
    value: { control: "text" },
    placeholder: { control: "text" },
    type: {
      control: "select",
      options: ["text", "password", "email", "number", "tel"],
    },
  },
};

export default meta;

type Story = StoryObj<typeof TextInput>;

/**
 * Storybook Controls에서 value prop을 조절하면
 * onChange가 정상 동작하지 않으므로, 필요한 경우에는
 * 아래처럼 StateWrapper를 추가하여 구현할 수도 있습니다.
 */
const StateWrapper = (
  props: Omit<React.ComponentProps<typeof TextInput>, "value" | "onChange">
) => {
  const [value, setValue] = useState("");
  return (
    <TextInput
      {...props}
      value={value}
      onChange={(e) => setValue(e.target.value)}
    />
  );
};

export const Default: Story = {
  args: {
    value: "",
    placeholder: "내용을 입력하세요",
    onChange: () => {},
  },
};

export const WithValue: Story = {
  args: {
    value: "입력값 예시",
    placeholder: "내용을 입력하세요",
    onChange: () => {},
  },
};

export const Playground: Story = {
  render: (args) => <StateWrapper {...args} />,
  args: {
    placeholder: "직접 입력해보세요",
  },
};

/**
 * 비밀번호 입력 필드
 * type="password"를 사용하면 자동으로 눈 아이콘이 표시되어 입력 내용을 표시/숨김 할 수 있습니다.
 */
export const PasswordInput: Story = {
  render: () => (
    <StateWrapper type="password" placeholder="비밀번호를 입력하세요" />
  ),
};

/**
 * 이메일 입력 필드
 * type="email"을 사용하여 이메일 형식 검증을 지원합니다.
 */
export const EmailInput: Story = {
  render: () => <StateWrapper type="email" placeholder="이메일을 입력하세요" />,
};

/**
 * 숫자 입력 필드
 * type="number"를 사용하여 숫자만 입력 가능합니다.
 */
export const NumberInput: Story = {
  render: () => <StateWrapper type="number" placeholder="숫자를 입력하세요" />,
};

/**
 * 전화번호 입력 필드
 * type="tel"을 사용하여 전화번호 입력에 최적화됩니다.
 */
export const TelInput: Story = {
  render: () => <StateWrapper type="tel" placeholder="전화번호를 입력하세요" />,
};

const LoginFormExample = () => {
  const [id, setId] = useState("");
  const [password, setPassword] = useState("");

  return (
    <div
      style={{
        display: "flex",
        flexDirection: "column",
        gap: "16px",
        maxWidth: "400px",
      }}
    >
      <TextInput
        type="text"
        value={id}
        onChange={(e) => setId(e.target.value)}
        placeholder="아이디를 입력하세요"
      />
      <TextInput
        type="password"
        value={password}
        onChange={(e) => setPassword(e.target.value)}
        placeholder="비밀번호를 입력하세요"
      />
    </div>
  );
};

/**
 * 로그인 폼 예시
 * 아이디와 비밀번호 입력 필드를 함께 사용하는 예시입니다.
 * 비밀번호 필드는 type="password"를 사용하면 자동으로 눈 아이콘이 표시됩니다.
 */
export const LoginForm: Story = {
  render: () => <LoginFormExample />,
};

/**
 * 에러 상태 표시
 * errorText prop을 사용하여 에러 상태를 간단하게 표시합니다.
 */
export const WithError: Story = {
  render: () => (
    <TextInput
      label="이메일"
      type="email"
      value="invalid-email"
      onChange={() => {}}
      placeholder="이메일을 입력하세요"
      errorText="올바른 이메일 형식이 아닙니다"
    />
  ),
};

/**
 * 헬퍼 텍스트 표시
 * helperText prop을 사용하여 추가 정보를 제공합니다.
 */
export const WithHelperText: Story = {
  render: () => (
    <TextInput
      label="비밀번호"
      type="password"
      value=""
      onChange={() => {}}
      placeholder="비밀번호를 입력하세요"
      helperText="비밀번호는 8자 이상이어야 합니다"
    />
  ),
};

/**
 * 필수 입력 필드
 * required prop을 사용하여 필수 입력을 표시합니다.
 */
export const WithRequired: Story = {
  render: () => (
    <TextInput
      label="이름"
      type="text"
      value=""
      onChange={() => {}}
      placeholder="이름을 입력하세요"
      required
    />
  ),
};

const ValidationFormExample = () => {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [emailError, setEmailError] = useState("");
  const [passwordError, setPasswordError] = useState("");

  const validateEmail = (value: string) => {
    if (!value) {
      setEmailError("이메일을 입력해주세요");
    } else if (!/\S+@\S+\.\S+/.test(value)) {
      setEmailError("올바른 이메일 형식이 아닙니다");
    } else {
      setEmailError("");
    }
  };

  const validatePassword = (value: string) => {
    if (!value) {
      setPasswordError("비밀번호를 입력해주세요");
    } else if (value.length < 8) {
      setPasswordError("비밀번호는 8자 이상이어야 합니다");
    } else {
      setPasswordError("");
    }
  };

  return (
    <div
      style={{
        display: "flex",
        flexDirection: "column",
        gap: "20px",
        maxWidth: "400px",
      }}
    >
      <TextInput
        label="이메일"
        type="email"
        value={email}
        onChange={(e) => {
          setEmail(e.target.value);
          validateEmail(e.target.value);
        }}
        placeholder="example@email.com"
        required
        errorText={emailError}
      />

      <TextInput
        label="비밀번호"
        type="password"
        value={password}
        onChange={(e) => {
          setPassword(e.target.value);
          validatePassword(e.target.value);
        }}
        placeholder="비밀번호를 입력하세요"
        required
        helperText="8자 이상 입력해주세요"
        errorText={passwordError}
      />
    </div>
  );
};

/**
 * 유효성 검사 폼 예시
 * 이메일과 비밀번호의 유효성을 실시간으로 검사하는 예시입니다.
 */
export const ValidationForm: Story = {
  render: () => <ValidationFormExample />,
};

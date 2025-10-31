import type { Meta, StoryObj } from "@storybook/react-vite";
import Modal from "./Modal";
import React, { useState } from "react";
import { Text, VStack, Box, Button } from "@chakra-ui/react";
import TextInput from "@/components/common/input/TextInput";

const meta: Meta<typeof Modal> = {
  title: "Components/Modal",
  component: Modal,
  tags: ["autodocs"],
  argTypes: {
    size: {
      control: "select",
      options: ["xs", "sm", "md", "lg", "xl", "cover", "full"],
    },
    confirmColor: {
      control: "select",
      options: ["black", "gray"],
    },
    cancelColor: {
      control: "select",
      options: ["black", "gray"],
    },
  },
};

export default meta;
type Story = StoryObj<typeof Modal>;

/**
 * 상태 관리를 위한 Wrapper 컴포넌트
 */
const StateWrapper = (
  props: Omit<
    React.ComponentProps<typeof Modal>,
    "open" | "onOpenChange"
  > & {
    defaultOpen?: boolean;
  }
) => {
  const [open, setOpen] = useState(props.defaultOpen ?? false);

  return (
    <>
      <Button onClick={() => setOpen(true)}>모달 열기</Button>
      <Modal
        {...props}
        open={open}
        onOpenChange={(details) => setOpen(details.open)}
      />
    </>
  );
};

/**
 * 기본 모달
 * 제목과 본문 내용만 있는 간단한 모달입니다.
 */
export const Default: Story = {
  render: () => (
    <StateWrapper
      title="기본 모달"
      defaultOpen={true}
      onConfirm={() => alert("확인 버튼 클릭")}
    >
      <Text>모달 내용입니다. 여기에 원하는 내용을 입력할 수 있습니다.</Text>
    </StateWrapper>
  ),
};

/**
 * 확인 버튼만 있는 모달
 * onConfirm만 제공하면 확인 버튼만 표시됩니다.
 */
export const WithConfirmOnly: Story = {
  render: () => (
    <StateWrapper
      title="확인 버튼만"
      defaultOpen={true}
      onConfirm={() => alert("확인됨")}
      confirmText="확인"
    >
      <Text>확인 버튼만 있는 모달입니다.</Text>
    </StateWrapper>
  ),
};

/**
 * 확인/취소 버튼 모두 있는 모달
 * onConfirm과 onCancel을 모두 제공하면 두 버튼이 모두 표시됩니다.
 */
export const WithConfirmAndCancel: Story = {
  render: () => (
    <StateWrapper
      title="확인/취소 버튼"
      defaultOpen={true}
      onConfirm={() => alert("확인됨")}
      onCancel={() => alert("취소됨")}
      confirmText="저장"
      cancelText="닫기"
    >
      <Text>확인과 취소 버튼이 모두 있는 모달입니다.</Text>
    </StateWrapper>
  ),
};

/**
 * 다양한 크기의 모달
 */
export const Sizes: Story = {
  render: () => (
    <VStack gap="4">
      <StateWrapper
        title="작은 모달 (xs)"
        size="xs"
        defaultOpen={false}
        onConfirm={() => {}}
      >
        <Text>가장 작은 크기의 모달입니다.</Text>
      </StateWrapper>

      <StateWrapper
        title="중간 모달 (md)"
        size="md"
        defaultOpen={false}
        onConfirm={() => {}}
      >
        <Text>중간 크기의 모달입니다.</Text>
      </StateWrapper>

      <StateWrapper
        title="큰 모달 (xl)"
        size="xl"
        defaultOpen={false}
        onConfirm={() => {}}
      >
        <Text>큰 크기의 모달입니다.</Text>
      </StateWrapper>

      <StateWrapper
        title="전체 화면 모달 (full)"
        size="full"
        defaultOpen={false}
        onConfirm={() => {}}
      >
        <Text>전체 화면을 차지하는 모달입니다.</Text>
      </StateWrapper>
    </VStack>
  ),
};

/**
 * 스크롤이 필요한 모달
 * 내용이 많을 때 자동으로 스크롤이 생성됩니다.
 */
export const WithScroll: Story = {
  render: () => (
    <StateWrapper
      title="스크롤 모달"
      size="md"
      defaultOpen={true}
      onConfirm={() => {}}
      maxHeight="60vh"
    >
      <VStack gap="4">
        {Array.from({ length: 20 }, (_, i) => (
          <Box key={i} p="4" bg="gray.50" rounded="md" w="full">
            <Text>항목 {i + 1}</Text>
            <Text fontSize="sm" color="gray.600">
              이것은 스크롤 가능한 모달의 예시입니다. 내용이 많을 때 자동으로
              스크롤이 생성됩니다.
            </Text>
          </Box>
        ))}
      </VStack>
    </StateWrapper>
  ),
};

/**
 * 폼이 있는 모달
 * 실제 사용 예시로, 입력 필드가 있는 모달입니다.
 */
const FormModalExample = () => {
  const [open, setOpen] = useState(false);
  const [name, setName] = useState("");
  const [email, setEmail] = useState("");

  const handleSubmit = () => {
    alert(`이름: ${name}\n이메일: ${email}`);
    setName("");
    setEmail("");
    setOpen(false);
  };

  return (
    <>
      <Button onClick={() => setOpen(true)}>사용자 추가</Button>
      <Modal
        open={open}
        onOpenChange={(details) => setOpen(details.open)}
        title="사용자 추가"
        size="md"
        onConfirm={handleSubmit}
        confirmText="추가하기"
        onCancel={() => {
          setName("");
          setEmail("");
          setOpen(false);
        }}
      >
        <VStack gap="4">
          <Box w="full">
            <Text fontSize="sm" fontWeight="medium" mb="1">
              이름 *
            </Text>
            <TextInput
              required
              value={name}
              onChange={(e) => setName(e.target.value)}
              placeholder="이름을 입력하세요"
            />
          </Box>

          <Box w="full">
            <Text fontSize="sm" fontWeight="medium" mb="1">
              이메일 *
            </Text>
            <TextInput
              type="email"
              required
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              placeholder="이메일을 입력하세요"
            />
          </Box>
        </VStack>
      </Modal>
    </>
  );
};

export const WithForm: Story = {
  render: () => <FormModalExample />,
};

/**
 * 커스텀 푸터가 있는 모달
 * footer prop을 사용하여 커스텀 버튼을 만들 수 있습니다.
 */
export const WithCustomFooter: Story = {
  render: () => (
    <StateWrapper
      title="커스텀 푸터"
      size="md"
      defaultOpen={true}
      footer={
        <VStack gap="2" w="full">
          <Button w="full" colorPalette="blue">
            주요 액션
          </Button>
          <Button w="full" variant="outline">
            보조 액션
          </Button>
          <Button w="full" variant="ghost" onClick={() => alert("닫기")}>
            닫기
          </Button>
        </VStack>
      }
    >
      <Text>커스텀 푸터를 사용하는 모달입니다.</Text>
    </StateWrapper>
  ),
};

/**
 * 확인 버튼 색상 변경
 */
export const ConfirmButtonColors: Story = {
  render: () => (
    <VStack gap="4">
      <StateWrapper
        title="검은색 확인 버튼"
        defaultOpen={false}
        confirmColor="black"
        onConfirm={() => {}}
      >
        <Text>검은색 확인 버튼입니다.</Text>
      </StateWrapper>

      <StateWrapper
        title="회색 확인 버튼"
        defaultOpen={false}
        confirmColor="gray"
        onConfirm={() => {}}
      >
        <Text>회색 확인 버튼입니다.</Text>
      </StateWrapper>
    </VStack>
  ),
};

/**
 * 경고 모달 예시
 * 삭제 확인 등 중요한 액션을 확인하는 모달입니다.
 */
const DeleteConfirmModalExample = () => {
  const [open, setOpen] = useState(false);

  const handleDelete = () => {
    alert("삭제되었습니다!");
    setOpen(false);
  };

  return (
    <>
      <Button onClick={() => setOpen(true)} colorPalette="red">
        삭제하기
      </Button>
      <Modal
        open={open}
        onOpenChange={(details) => setOpen(details.open)}
        title="삭제 확인"
        size="sm"
        onConfirm={handleDelete}
        confirmText="삭제"
        confirmColor="black"
        onCancel={() => setOpen(false)}
      >
        <VStack gap="2" align="start">
          <Text fontWeight="medium">정말 삭제하시겠습니까?</Text>
          <Text fontSize="sm" color="gray.600">
            이 작업은 되돌릴 수 없습니다.
          </Text>
        </VStack>
      </Modal>
    </>
  );
};

export const DeleteConfirm: Story = {
  render: () => <DeleteConfirmModalExample />,
};

/**
 * 정보 모달 예시
 * 단순히 정보를 표시하는 모달입니다.
 */
export const InfoModal: Story = {
  render: () => (
    <StateWrapper
      title="정보"
      size="sm"
      defaultOpen={true}
      onConfirm={() => {}}
      confirmText="확인"
    >
      <VStack gap="2" align="start">
        <Text>작업이 완료되었습니다.</Text>
        <Text fontSize="sm" color="gray.600">
          모든 변경사항이 저장되었습니다.
        </Text>
      </VStack>
    </StateWrapper>
  ),
};


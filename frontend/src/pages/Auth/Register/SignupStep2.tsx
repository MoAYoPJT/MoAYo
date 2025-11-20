import { useState } from 'react';
import {
  Box,
  VStack,
  HStack,
  Text,
  Link,
  Icon,
  IconButton,
  Textarea,
  Spinner,
  Avatar,
  Checkbox,
} from '@chakra-ui/react';
import {
  LuUserPlus,
  LuCamera,
  LuArrowLeft,
  LuArrowRight,
  LuX,
} from 'react-icons/lu';
import BaseButton from '@/components/common/basebutton/BaseButton';
import SignupHeader from '@/components/features/signup/SignupHeader';
import SignupLayout from '@/components/features/signup/SignupLayout';

interface SignupStep2Props {
  onNext: (data: {
    bio: string;
    emailAlarm: boolean;
    profileImageFile: File | null;
    profileImagePreview: string | null;
  }) => void;
  onPrevious: () => void;
  onSkip: () => void;
  initialData?: {
    bio: string;
    emailAlarm: boolean;
    profileImageFile: File | null;
    profileImagePreview: string | null;
  };
}

const SignupStep2 = ({
  onNext,
  onPrevious,
  onSkip,
  initialData,
}: SignupStep2Props) => {
  // 프로필 이미지 미리보기용 (Base64 문자열)
  const [profileImage, setProfileImage] = useState<string | null>(
    initialData?.profileImagePreview ?? null
  );
  // 서버 전송용 파일 객체
  const [profileImageFile, setProfileImageFile] = useState<File | null>(
    initialData?.profileImageFile ?? null
  );
  const [introduction, setIntroduction] = useState(initialData?.bio ?? '');
  const [emailNotification, setEmailNotification] = useState(
    initialData?.emailAlarm ?? true
  );
  const [isUploading, setIsUploading] = useState(false);

  const handleImageUpload = (event: React.ChangeEvent<HTMLInputElement>) => {
    const file = event.target.files?.[0];
    if (file) {
      // 파일 크기 검증 (5MB 제한)
      if (file.size > 5 * 1024 * 1024) {
        alert('파일 크기는 5MB 이하여야 합니다.');
        return;
      }

      // 파일 타입 검증
      if (!file.type.startsWith('image/')) {
        alert('이미지 파일만 업로드 가능합니다.');
        return;
      }

      // 파일 객체 저장
      setProfileImageFile(file);

      // 미리보기용 Base64 변환
      setIsUploading(true);
      const reader = new FileReader();
      reader.onload = (e) => {
        setProfileImage(e.target?.result as string);
        setIsUploading(false);
      };
      reader.onerror = () => {
        alert('이미지 미리보기 생성에 실패했습니다.');
        setIsUploading(false);
      };
      reader.readAsDataURL(file);
    }
  };

  const handleRemoveImage = () => {
    setProfileImage(null);
    setProfileImageFile(null);
    // 파일 입력 초기화
    const fileInput = document.getElementById(
      'profile-image-upload'
    ) as HTMLInputElement;
    if (fileInput) {
      fileInput.value = '';
    }
  };

  const handleIntroductionChange = (
    e: React.ChangeEvent<HTMLTextAreaElement>
  ) => {
    const value = e.target.value;
    if (value.length <= 200) {
      setIntroduction(value);
    }
  };

  const handleNext = () => {
    console.log('Step2 데이터 전달:', {
      bio: introduction,
      emailAlarm: emailNotification,
      profileImageFile: profileImageFile,
    });
    // ✅ 데이터를 부모에 전달
    onNext({
      bio: introduction,
      emailAlarm: emailNotification,
      profileImageFile: profileImageFile,
      profileImagePreview: profileImage,
    });
  };

  return (
    <SignupLayout>
      <SignupHeader currentStep={2} />

      {/* 프로필 설정 섹션 */}
      <VStack gap={6} align="stretch">
        {/* 프로필 설정 */}
        <VStack gap={4} align="stretch">
          <Text textStyle="heading-sm" color="gray.800">
            프로필 설정
          </Text>

          {/* 프로필 이미지 */}
          <VStack gap={2}>
            <Box position="relative" display="inline-block">
              <Avatar.Root size="2xl" bg="gray.200" width="90px" height="90px">
                <Avatar.Image src={profileImage || undefined} />
                <Avatar.Fallback>
                  <Icon as={LuUserPlus} boxSize={10} color="gray.400" />
                </Avatar.Fallback>
              </Avatar.Root>

              {/* 카메라 버튼 - 프로필 이미지 위에 오버레이 */}
              <input
                type="file"
                accept="image/*"
                onChange={handleImageUpload}
                style={{ display: 'none' }}
                id="profile-image-upload"
                disabled={isUploading}
              />
              <label htmlFor="profile-image-upload">
                <IconButton
                  as="span"
                  position="absolute"
                  bottom="0px"
                  right="0px"
                  size="md"
                  colorPalette="brand"
                  variant="solid"
                  aria-label="프로필 이미지 업로드"
                  cursor="pointer"
                  disabled={isUploading}
                  borderRadius="full"
                  boxSize="25px"
                  minW="25px"
                  boxShadow="0 2px 4px rgba(0, 0, 0, 0.1)"
                >
                  <Icon as={LuCamera} boxSize={4} />
                </IconButton>
              </label>

              {/* 이미지 삭제 버튼 - 프로필 이미지가 있을 때만 표시 */}
              {profileImage && (
                <IconButton
                  position="absolute"
                  top="-11px"
                  right="-11px"
                  size="sm"
                  colorPalette="gray"
                  variant="ghost"
                  aria-label="이미지 삭제"
                  onClick={handleRemoveImage}
                  borderRadius="full"
                  boxSize="28px"
                  minW="28px"
                  bg="white"
                >
                  <Icon as={LuX} boxSize={4} color="gray.600" />
                </IconButton>
              )}

              {/* 업로드 중 스피너 */}
              {isUploading && (
                <Box
                  position="absolute"
                  top="50%"
                  left="50%"
                  transform="translate(-50%, -50%)"
                  bg="blackAlpha.600"
                  borderRadius="full"
                  p={2}
                >
                  <Spinner size="sm" color="white" />
                </Box>
              )}
            </Box>

            <VStack gap={0.5}>
              <Text textStyle="body-sm" color="gray.500">
                프로필을 꾸며보세요 (선택사항)
              </Text>
              <Text textStyle="caption-sm" color="gray.400">
                최대 5MB, JPG, PNG, GIF 지원
              </Text>
            </VStack>
          </VStack>
        </VStack>

        {/* 프로필 소개 */}
        <VStack gap={2} align="stretch">
          <Text textStyle="heading-sm" color="gray.800">
            프로필 소개
          </Text>
          <Box position="relative">
            <Textarea
              value={introduction}
              onChange={handleIntroductionChange}
              placeholder="자기소개를 입력하세요"
              minH="100px"
              resize="none"
              textStyle="body-sm"
              borderColor="gray.300"
              _focus={{
                borderColor: 'blue.300',
                boxShadow: '0 0 0 1px #A4B8FB',
              }}
            />
            <Text
              position="absolute"
              bottom="8px"
              right="12px"
              textStyle="caption-sm"
              color="gray.400"
            >
              {introduction.length}/200
            </Text>
          </Box>
        </VStack>

        {/* 이메일 알림 설정 */}
        <Box
          bg="gray.50"
          p={4}
          borderRadius="md"
          border="1px solid"
          borderColor="gray.200"
        >
          <VStack gap={1} align="stretch">
            <Checkbox.Root
              checked={emailNotification}
              onCheckedChange={(e) => setEmailNotification(!!e.checked)}
              colorPalette="brand"
              alignItems="flex-start"
            >
              <Checkbox.HiddenInput />
              <Checkbox.Control mt="1px" />
              <Checkbox.Label>
                <VStack gap={1} align="stretch">
                  <Text textStyle="body-sm" color="gray.700">
                    이메일 알림 허용
                  </Text>
                  <Text textStyle="caption-sm" color="gray.500">
                    관심 키워드와 관련된 소식을 이메일로 받아보세요
                  </Text>
                </VStack>
              </Checkbox.Label>
            </Checkbox.Root>
          </VStack>
        </Box>
      </VStack>

      {/* 네비게이션 */}
      <VStack gap={4} align="stretch">
        {/* 건너뛰기 링크 */}
        <HStack justify="end">
          <Link
            onClick={onSkip}
            color="gray.500"
            fontSize="sm"
            _hover={{ textDecoration: 'underline' }}
            cursor="pointer"
          >
            건너뛰기 &gt;
          </Link>
        </HStack>

        {/* 버튼들 */}
        <HStack gap={3}>
          <BaseButton
            variant="outline"
            colorPalette="gray"
            onClick={onPrevious}
            w="50%"
          >
            <HStack gap={1}>
              <Icon as={LuArrowLeft} />
              <Text>이전</Text>
            </HStack>
          </BaseButton>
          <BaseButton onClick={handleNext} w="50%">
            <HStack gap={1}>
              <Text>다음</Text>
              <Icon as={LuArrowRight} />
            </HStack>
          </BaseButton>
        </HStack>
      </VStack>
    </SignupLayout>
  );
};

export default SignupStep2;

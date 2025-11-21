import { useState, useEffect } from 'react';
import {
  Box,
  Flex,
  Text,
  Input,
  Textarea,
  Avatar,
  Switch,
  VStack,
  HStack,
  Separator,
  IconButton,
  Icon,
  Spinner,
  Image,
  Dialog,
  Portal,
} from '@chakra-ui/react';
import { LuCamera, LuX, LuChevronRight } from 'react-icons/lu';
import { Info } from 'lucide-react';
import carrot1 from '@/assets/imgs/carrot/carrot1.webp';
import carrot2 from '@/assets/imgs/carrot/carrot2.webp';
import carrot3 from '@/assets/imgs/carrot/carrot3.webp';
import carrot4 from '@/assets/imgs/carrot/carrot4.webp';
import carrot5 from '@/assets/imgs/carrot/carrot5.webp';
import carrot6 from '@/assets/imgs/carrot/carrot6.webp';
import MyPageSidebar from '@/components/features/mypage/MyPageSidebar';
import BaseButton from '@/components/common/basebutton/BaseButton';
import RegionSelector from '@/components/common/region/RegionSelector';
import {
  getUserProfile,
  updateUserProfile,
  type UpdateProfilePayload,
} from '@/api/users';
import { parseRegionFromAPI, formatRegionForAPI } from '@/utils/region';
import { useAuthStore } from '@/stores/authStore';

interface ProfileData {
  name: string;
  email: string;
  introduction: string;
  province: string[];
  district: string[];
  emailNotification: boolean;
  profileUrl: string | null;
}

const MyPageHome = () => {
  const updateAuthUser = useAuthStore((state) => state.updateUser);

  const [profile, setProfile] = useState<ProfileData>({
    name: '',
    email: '',
    introduction: '',
    province: [],
    district: [],
    emailNotification: false,
    profileUrl: null,
  });

  const [originalProfile, setOriginalProfile] = useState<ProfileData | null>(
    null
  );
  const [isLoading, setIsLoading] = useState(true);
  // 프로필 이미지 미리보기용 (Base64 문자열)
  const [profileImagePreview, setProfileImagePreview] = useState<string | null>(
    null
  );
  // 서버 전송용 파일 객체
  const [profileImageFile, setProfileImageFile] = useState<File | null>(null);
  const [isUploading, setIsUploading] = useState(false);
  const [shouldDeleteProfileImage, setShouldDeleteProfileImage] =
    useState(false);
  const [reliabilityScore, setReliabilityScore] = useState<number | null>(null);
  const [isReliabilityModalOpen, setIsReliabilityModalOpen] = useState(false);

  // 프로필 정보 조회
  useEffect(() => {
    const fetchProfile = async () => {
      try {
        setIsLoading(true);
        const userProfile = await getUserProfile();

        // location 파싱 (format: "province district" 또는 "province-district")
        const { province: parsedProvince, district: parsedDistrict } =
          userProfile.location
            ? parseRegionFromAPI(userProfile.location, ' ')
            : { province: [], district: [] };

        const profileData: ProfileData = {
          name: userProfile.username || '',
          email: userProfile.email || '',
          introduction: userProfile.bio || '',
          province: parsedProvince,
          district: parsedDistrict,
          emailNotification: userProfile.email_opt_in || false,
          profileUrl: userProfile.profile_url,
        };

        setProfile(profileData);
        setOriginalProfile(profileData);
        // 프로필 이미지가 있으면 미리보기 초기화
        setProfileImagePreview(profileData.profileUrl);
        setProfileImageFile(null);
        setShouldDeleteProfileImage(false);

        // 신선도 정보 설정
        setReliabilityScore(
          typeof userProfile.reliability_score === 'number'
            ? userProfile.reliability_score
            : null
        );
      } catch (error) {
        console.error('프로필 정보 조회 실패:', error);
      } finally {
        setIsLoading(false);
      }
    };

    fetchProfile();
  }, []);

  // 이미지 업로드 핸들러
  const handleImageUpload = async (
    event: React.ChangeEvent<HTMLInputElement>
  ) => {
    const file = event.target.files?.[0];
    if (!file) return;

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
    setShouldDeleteProfileImage(false);

    // 미리보기용 Base64 변환
    setIsUploading(true);
    const reader = new FileReader();
    reader.onload = (e) => {
      const previewUrl = e.target?.result as string;
      setProfileImagePreview(previewUrl);
      setProfile((prev) => ({ ...prev, profileUrl: previewUrl }));
      setIsUploading(false);
    };
    reader.onerror = () => {
      alert('이미지 미리보기 생성에 실패했습니다.');
      setIsUploading(false);
    };
    reader.readAsDataURL(file);
  };

  // 이미지 삭제 핸들러
  const handleRemoveImage = () => {
    setProfileImagePreview(null);
    setProfileImageFile(null);
    setProfile((prev) => ({ ...prev, profileUrl: null }));
    setShouldDeleteProfileImage(true);

    // 파일 입력 초기화
    const fileInput = document.getElementById(
      'profile-image-upload'
    ) as HTMLInputElement;
    if (fileInput) {
      fileInput.value = '';
    }
  };

  // 원본 프로필과 현재 입력값 비교하여 수정 여부 확인
  const hasChanges = (): boolean => {
    if (!originalProfile) return false;

    // 프로필 이미지 변경 체크
    const imageChanged =
      profileImageFile !== null ||
      (profile.profileUrl === null && originalProfile.profileUrl !== null) ||
      (profile.profileUrl !== null &&
        originalProfile.profileUrl !== null &&
        profile.profileUrl !== originalProfile.profileUrl);

    return (
      profile.name !== originalProfile.name ||
      profile.introduction !== originalProfile.introduction ||
      profile.emailNotification !== originalProfile.emailNotification ||
      profile.province.length !== originalProfile.province.length ||
      profile.district.length !== originalProfile.district.length ||
      (profile.province.length > 0 &&
        profile.province[0] !== originalProfile.province[0]) ||
      (profile.district.length > 0 &&
        profile.district[0] !== originalProfile.district[0]) ||
      imageChanged
    );
  };

  return (
    <Flex minH="100vh" bg="white">
      {/* Sidebar */}
      <MyPageSidebar />

      {/* Main Content */}
      <Box flex={1} py={8} px={12} bg="white">
        <Box maxW="960px" mx="auto">
          <Text fontSize="2xl" fontWeight="bold" mb={0} whiteSpace="nowrap">
            {isLoading ? '로딩 중...' : profile.name || '사용자'}
            <Text fontSize="2xl" fontWeight="medium" mb={0} as="span">
              님, 반갑습니다
            </Text>
          </Text>
          <Separator mt={2} mb={8} borderColor="gray.400" borderWidth="1px" />
          {/* Profile Section */}
          <Flex gap={12} align="start" mb={8}>
            <Box flexShrink={0} minW="120px" w="120px" position="relative">
              <Avatar.Root width="120px" height="120px">
                <Avatar.Image
                  src={profileImagePreview || profile.profileUrl || undefined}
                />
                <Avatar.Fallback name={profile.name || 'User'} />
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
                  boxSize="30px"
                  minW="30px"
                  boxShadow="0 2px 4px rgba(0, 0, 0, 0.1)"
                >
                  <Icon as={LuCamera} boxSize={4} />
                </IconButton>
              </label>

              {/* 이미지 삭제 버튼 - 프로필 이미지가 있을 때만 표시 */}
              {(profileImagePreview || profile.profileUrl) && (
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

            {/* 신선도와 닉네임+이메일을 하나의 박스에 */}
            <VStack align="flex-start" gap={4} flex={1}>
              {/* 신선도 Section */}
              <VStack align="flex-start" gap={2} w="full">
                <HStack align="center" justify="space-between" gap={2} w="full">
                  <HStack align="center" gap={2}>
                    <Text fontSize="lg" fontWeight="semibold" color="gray.600">
                      신선도
                    </Text>
                    <IconButton
                      variant="ghost"
                      size="sm"
                      aria-label="신선도 정보"
                      onClick={() => setIsReliabilityModalOpen(true)}
                      colorPalette="gray"
                      cursor="pointer"
                      bg="transparent"
                      _hover={{ bg: 'transparent', opacity: 0.7 }}
                    >
                      <Icon as={Info} boxSize={4} color="gray.400" />
                    </IconButton>
                  </HStack>
                  <HStack gap={1} align="baseline">
                    <Text
                      fontSize="2xl"
                      fontWeight="semibold"
                      color="brand.500"
                    >
                      {reliabilityScore !== null &&
                      !Number.isNaN(reliabilityScore)
                        ? reliabilityScore
                        : '--'}
                    </Text>
                    <Text fontSize="md" color="gray.700" fontWeight="semibold">
                      /100
                    </Text>
                  </HStack>
                </HStack>
                <Box position="relative" w="full" py={2}>
                  <Box
                    h="3"
                    bg="gray.100"
                    borderRadius="full"
                    position="relative"
                  >
                    <Box
                      h="full"
                      w={`${Math.min(
                        Math.max(reliabilityScore ?? 0, 0),
                        100
                      )}%`}
                      bg="brand.500"
                      borderRadius="full"
                    />
                    {/* 현재 단계에 맞는 당근 이미지 */}
                    {reliabilityScore !== null &&
                      !Number.isNaN(reliabilityScore) && (
                        <Box
                          position="absolute"
                          right={`${
                            100 -
                            Math.min(Math.max(reliabilityScore ?? 0, 0), 100)
                          }%`}
                          top="5%"
                          transform="translate(50%, -50%)"
                          w="50px"
                          h="50px"
                        >
                          <Image
                            src={
                              reliabilityScore >= 96
                                ? carrot6
                                : reliabilityScore >= 81
                                ? carrot5
                                : reliabilityScore >= 61
                                ? carrot4
                                : reliabilityScore >= 41
                                ? carrot3
                                : reliabilityScore >= 21
                                ? carrot2
                                : carrot1
                            }
                            alt="현재 당근 단계"
                            w="full"
                            h="full"
                            objectFit="contain"
                          />
                        </Box>
                      )}
                  </Box>
                </Box>
              </VStack>

              {/* 닉네임과 이메일 */}
              <HStack align="center" gap={4} w="full">
                <Text
                  fontSize="sm"
                  color="gray.600"
                  fontWeight="medium"
                  minW="60px"
                >
                  닉네임
                </Text>
                <Input
                  value={profile.name}
                  onChange={(e) =>
                    setProfile({ ...profile, name: e.target.value })
                  }
                  fontSize="md"
                  bg="white"
                  borderColor="gray.300"
                  flex={1}
                  mr={4}
                  _hover={{ borderColor: 'gray.400' }}
                  _focus={{
                    borderColor: 'blue.500',
                    boxShadow: '0 0 0 1px #3182ce',
                  }}
                />
                <Text
                  fontSize="sm"
                  color="gray.600"
                  fontWeight="medium"
                  minW="60px"
                >
                  이메일
                </Text>
                <Text fontSize="md" color="gray.400" flex={1}>
                  {profile.email || '-'}
                </Text>
              </HStack>
            </VStack>
          </Flex>

          <Separator my={8} borderColor="gray.200" />

          {/* Profile Introduction */}
          <Box mb={8}>
            <Text fontSize="lg" fontWeight="bold" mb={2}>
              프로필 소개
            </Text>
            <Text fontSize="sm" color="gray.600" mb={4}>
              간단한 자기소개를 작성해 두면 다른 사용자들이 나를 더 잘 이해할 수
              있습니다.
            </Text>
            <Textarea
              value={profile.introduction}
              onChange={(e) => {
                const value = e.target.value;
                if (value.length <= 200) {
                  setProfile({ ...profile, introduction: value });
                }
              }}
              placeholder="나를 잘 나타낼 수 있는 소개글을 작성해주세요."
              rows={4}
              bg="white"
              borderColor="gray.300"
              maxLength={200}
              _hover={{ borderColor: 'gray.400' }}
              _focus={{
                borderColor: 'blue.500',
                boxShadow: '0 0 0 1px #3182ce',
              }}
            />
            <Text fontSize="xs" color="gray.500" mt={2} textAlign="right">
              {profile.introduction.length}/200
            </Text>
          </Box>

          {/* Location Section */}
          <Box mb={8}>
            <Text fontSize="lg" fontWeight="bold" mb={2}>
              관심 지역
            </Text>
            <Text fontSize="sm" color="gray.600" mb={4}>
              관심 있는 지역을 등록해두면 해당 지역의 공지사항과 행사를 빠르게
              확인할 수 있습니다.
            </Text>
            <RegionSelector
              province={profile.province}
              district={profile.district}
              onProvinceChange={(value) =>
                setProfile({ ...profile, province: value })
              }
              onDistrictChange={(value) =>
                setProfile({ ...profile, district: value })
              }
              size="md"
            />
          </Box>

          {/* Email Notification */}
          <Box
            bg="white"
            p={4}
            borderRadius="md"
            border="1px"
            borderColor="gray.200"
          >
            <HStack justify="space-between" align="start">
              <HStack align="start" gap={3}>
                <Box as="span" fontSize="xl" color="gray.600" mt={1}>
                  ✉️
                </Box>
                <VStack align="start" gap={1}>
                  <Text fontSize="md" fontWeight="medium">
                    이메일 알림 설정
                  </Text>
                  <Text fontSize="sm" color="gray.600">
                    관심 있는 지역이나 카테고리의 새 공지사항이 등록될 때,
                    이메일로 신속하게 소식을 받아볼 수 있습니다.
                  </Text>
                </VStack>
              </HStack>
              <Switch.Root
                checked={profile.emailNotification}
                onCheckedChange={(details) =>
                  setProfile({
                    ...profile,
                    emailNotification: !!details.checked,
                  })
                }
                colorPalette="brand"
              >
                <Switch.HiddenInput />
                <Switch.Control>
                  <Switch.Thumb />
                </Switch.Control>
              </Switch.Root>
            </HStack>
          </Box>

          {/* 확인 버튼 */}
          <Box mt={8} display="flex" justifyContent="flex-end">
            <BaseButton
              size="lg"
              w="auto"
              disabled={!hasChanges() || isLoading}
              onClick={async () => {
                try {
                  setIsLoading(true);
                  // 지역 정보를 문자열로 변환
                  const locationString = formatRegionForAPI(
                    profile.province,
                    profile.district,
                    ' '
                  );

                  const payload: UpdateProfilePayload = {
                    username: profile.name,
                    bio: profile.introduction,
                    email_opt_in: profile.emailNotification,
                    location: locationString || null,
                  };

                  if (profileImageFile) {
                    payload.image = profileImageFile;
                  } else if (shouldDeleteProfileImage) {
                    payload.delete_profile_image = true;
                  }

                  const updatedUserResponse = await updateUserProfile(payload);

                  const parsedRegion = updatedUserResponse.location
                    ? parseRegionFromAPI(updatedUserResponse.location, ' ')
                    : { province: [], district: [] };

                  const updatedProfile: ProfileData = {
                    name: updatedUserResponse.username || '',
                    email: updatedUserResponse.email || profile.email,
                    introduction: updatedUserResponse.bio || '',
                    province: parsedRegion.province,
                    district: parsedRegion.district,
                    emailNotification:
                      updatedUserResponse.email_opt_in ?? false,
                    profileUrl: updatedUserResponse.profile_url,
                  };

                  setOriginalProfile(updatedProfile);
                  setProfile(updatedProfile);
                  setProfileImagePreview(updatedUserResponse.profile_url);
                  setProfileImageFile(null);
                  setShouldDeleteProfileImage(false);

                  updateAuthUser({
                    username: updatedUserResponse.username,
                    profile_url: updatedUserResponse.profile_url,
                    bio: updatedUserResponse.bio,
                    email_opt_in: updatedUserResponse.email_opt_in,
                    location: updatedUserResponse.location,
                  });
                } catch (error) {
                  console.error('프로필 수정 실패:', error);
                  alert('프로필 수정에 실패했습니다.');
                } finally {
                  setIsLoading(false);
                }
              }}
            >
              확인
            </BaseButton>
          </Box>
        </Box>
      </Box>

      {/* 신선도 설명 모달 */}
      <Dialog.Root
        open={isReliabilityModalOpen}
        onOpenChange={(details) => setIsReliabilityModalOpen(details.open)}
        placement="center"
        size="lg"
      >
        <Portal>
          <Dialog.Backdrop />
          <Dialog.Positioner>
            <Dialog.Content p={0} borderRadius="xl" overflow="hidden">
              <VStack align="stretch" gap={0}>
                {/* 오렌지색 헤더 */}
                <Box bg="brand.500" p={8} color="white" position="relative">
                  <Dialog.CloseTrigger asChild>
                    <IconButton
                      variant="ghost"
                      aria-label="닫기"
                      position="absolute"
                      top={4}
                      right={4}
                      color="white"
                      bg="transparent"
                      _hover={{ bg: 'transparent', opacity: 0.7 }}
                    >
                      <Icon as={LuX} boxSize={5} />
                    </IconButton>
                  </Dialog.CloseTrigger>
                  <Text fontSize="2xl" fontWeight="bold" mb={5}>
                    신선도
                  </Text>
                  <Box w="20px" h="0.5px" bg="white" mb={4} />
                  <Text fontSize="sm" lineHeight="1.6">
                    신선도는 유저가 얼마나 유용한 정보를 나누고, 이웃과 활발히
                    소통하는가를 보여주는 지표예요.
                    <br />
                    활동을 통해 신선도를 올려 당근을 진화시켜 보세요
                  </Text>
                </Box>

                {/* 당근 진화 단계 */}
                <Box p={8} bg="white">
                  <HStack
                    align="center"
                    justify="center"
                    gap={2}
                    flexWrap="wrap"
                    w="full"
                  >
                    <VStack align="center" gap={2} flex="0 0 auto">
                      <Image
                        src={carrot1}
                        alt="못먹는 당근"
                        w="60px"
                        h="60px"
                        objectFit="contain"
                      />
                      <Text
                        fontSize="sm"
                        fontWeight="medium"
                        textAlign="center"
                        color="gray.700"
                      >
                        못먹는 당근
                      </Text>
                    </VStack>
                    <Icon as={LuChevronRight} boxSize={5} color="gray.400" />
                    <VStack align="center" gap={2} flex="0 0 auto">
                      <Image
                        src={carrot2}
                        alt="흙묻은 당근"
                        w="60px"
                        h="60px"
                        objectFit="contain"
                      />
                      <Text
                        fontSize="sm"
                        fontWeight="medium"
                        textAlign="center"
                        color="brown.600"
                      >
                        흙묻은 당근
                      </Text>
                    </VStack>
                    <Icon as={LuChevronRight} boxSize={5} color="gray.400" />
                    <VStack align="center" gap={2} flex="0 0 auto">
                      <Image
                        src={carrot3}
                        alt="세척 당근"
                        w="60px"
                        h="60px"
                        objectFit="contain"
                      />
                      <Text
                        fontSize="sm"
                        fontWeight="medium"
                        textAlign="center"
                        color="orange.400"
                      >
                        세척 당근
                      </Text>
                    </VStack>
                    <Icon as={LuChevronRight} boxSize={5} color="gray.400" />
                    <VStack align="center" gap={2} flex="0 0 auto">
                      <Image
                        src={carrot4}
                        alt="유기농 당근"
                        w="60px"
                        h="60px"
                        objectFit="contain"
                      />
                      <Text
                        fontSize="sm"
                        fontWeight="medium"
                        textAlign="center"
                        color="orange.500"
                      >
                        유기농 당근
                      </Text>
                    </VStack>
                    <Icon as={LuChevronRight} boxSize={5} color="gray.400" />
                    <VStack align="center" gap={2} flex="0 0 auto">
                      <Image
                        src={carrot5}
                        alt="황금 당근"
                        w="60px"
                        h="60px"
                        objectFit="contain"
                      />
                      <Text
                        fontSize="sm"
                        fontWeight="medium"
                        textAlign="center"
                        color="yellow.500"
                      >
                        황금 당근
                      </Text>
                    </VStack>
                    <Icon as={LuChevronRight} boxSize={5} color="gray.400" />
                    <VStack align="center" gap={2} flex="0 0 auto">
                      <Image
                        src={carrot6}
                        alt="유니콘 당근"
                        w="60px"
                        h="60px"
                        objectFit="contain"
                      />
                      <Text
                        fontSize="sm"
                        fontWeight="medium"
                        textAlign="center"
                        color="cyan.500"
                      >
                        유니콘 당근
                      </Text>
                    </VStack>
                  </HStack>
                </Box>
              </VStack>
            </Dialog.Content>
          </Dialog.Positioner>
        </Portal>
      </Dialog.Root>
    </Flex>
  );
};

export default MyPageHome;

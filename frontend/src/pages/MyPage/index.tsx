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
} from '@chakra-ui/react';
import { LuCamera, LuX } from 'react-icons/lu';
import MyPageSidebar from '@/components/features/mypage/MyPageSidebar';
import BaseButton from '@/components/common/basebutton/BaseButton';
import RegionSelector from '@/components/common/region/RegionSelector';
import {
  getUserProfile,
  uploadProfileImage,
  updateUserProfile,
  deleteProfileImage,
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

    // 미리보기용 Base64 변환
    setIsUploading(true);
    const reader = new FileReader();
    reader.onload = (e) => {
      const previewUrl = e.target?.result as string;
      setProfileImagePreview(previewUrl);
      setIsUploading(false);
    };
    reader.onerror = () => {
      alert('이미지 미리보기 생성에 실패했습니다.');
      setIsUploading(false);
    };
    reader.readAsDataURL(file);
  };

  // 이미지 삭제 핸들러
  const handleRemoveImage = async () => {
    try {
      // 서버에 이미지가 있는 경우에만 삭제 API 호출
      if (originalProfile?.profileUrl) {
        await deleteProfileImage();
      }

      // 로컬 상태 업데이트
      setProfileImagePreview(null);
      setProfileImageFile(null);
      setProfile((prev) => ({ ...prev, profileUrl: null }));

      // 파일 입력 초기화
      const fileInput = document.getElementById(
        'profile-image-upload'
      ) as HTMLInputElement;
      if (fileInput) {
        fileInput.value = '';
      }
    } catch (error) {
      console.error('프로필 이미지 삭제 실패:', error);
      alert('프로필 이미지 삭제에 실패했습니다.');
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
          <Flex gap={4} mb={8} align="start">
            <Box flexShrink={0} minW="120px" w="10%" position="relative">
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
            <VStack align="stretch" gap={1} flex={1}>
              <Text fontSize="sm" color="gray.600" fontWeight="medium">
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
                _hover={{ borderColor: 'gray.400' }}
                _focus={{
                  borderColor: 'blue.500',
                  boxShadow: '0 0 0 1px #3182ce',
                }}
              />
            </VStack>
            <VStack align="stretch" gap={1} flex={1}>
              <Text fontSize="sm" color="gray.600" fontWeight="medium">
                이메일
              </Text>
              <Text fontSize="md" color="gray.400">
                {profile.email || '-'}
              </Text>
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

                  // 프로필 이미지가 있으면 먼저 업로드
                  let finalProfileUrl = profile.profileUrl;
                  if (profileImageFile) {
                    try {
                      const result = await uploadProfileImage(profileImageFile);
                      // 업로드 성공 후 프로필 상태 업데이트
                      finalProfileUrl = result.profile_url;
                      setProfile((prev) => ({
                        ...prev,
                        profileUrl: finalProfileUrl,
                      }));
                      setProfileImagePreview(finalProfileUrl);
                      setProfileImageFile(null);
                    } catch (error) {
                      console.error('프로필 이미지 업로드 실패:', error);
                      alert('프로필 이미지 업로드에 실패했습니다.');
                      setIsLoading(false);
                      return;
                    }
                  } else if (
                    profileImagePreview === null &&
                    originalProfile?.profileUrl !== null
                  ) {
                    // 이미지가 삭제된 경우 (이미지 삭제 처리)
                    finalProfileUrl = null;
                    setProfile((prev) => ({ ...prev, profileUrl: null }));
                  }

                  // 지역 정보를 문자열로 변환
                  const locationString = formatRegionForAPI(
                    profile.province,
                    profile.district,
                    ' '
                  );

                  // 프로필 수정 API 호출
                  const updateData = {
                    username: profile.name,
                    bio: profile.introduction,
                    email_opt_in: profile.emailNotification,
                    location: locationString || null,
                  };

                  const updatedUserResponse = await updateUserProfile(
                    updateData
                  );
                  if (updatedUserResponse?.profile_url) {
                    finalProfileUrl = updatedUserResponse.profile_url;
                  }

                  // 업데이트 성공 후 원본 프로필 업데이트
                  const updatedProfile = {
                    ...profile,
                    profileUrl: finalProfileUrl,
                  };
                  setOriginalProfile(updatedProfile);
                  setProfile(updatedProfile);
                  setProfileImagePreview(finalProfileUrl ?? null);

                  updateAuthUser({
                    username: updatedProfile.name,
                    profile_url: finalProfileUrl ?? null,
                    bio: updatedProfile.introduction,
                    email_opt_in: updatedProfile.emailNotification,
                    location: locationString || null,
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
    </Flex>
  );
};

export default MyPageHome;

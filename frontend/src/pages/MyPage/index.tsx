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
} from '@chakra-ui/react';
import MyPageSidebar from '@/components/features/mypage/MyPageSidebar';
import Dropdown, {
  type DropdownOption,
} from '@/components/common/dropdown/Dropdown';
import BaseButton from '@/components/common/basebutton/BaseButton';
import { PROVINCES, DISTRICTS } from '@/constants/regions';
import { getUserProfile } from '@/api/users';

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
  const [availableDistricts, setAvailableDistricts] = useState<
    DropdownOption[]
  >([]);
  const [isLoading, setIsLoading] = useState(true);

  // 프로필 정보 조회
  useEffect(() => {
    const fetchProfile = async () => {
      try {
        setIsLoading(true);
        const userProfile = await getUserProfile();

        // location 파싱 (format: "province-district")
        let parsedProvince: string[] = [];
        let parsedDistrict: string[] = [];
        if (userProfile.location) {
          const [province, district] = userProfile.location.split('-');
          if (province) {
            parsedProvince = [province];
          }
          if (district) {
            parsedDistrict = [district];
          }
        }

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
      } catch (error) {
        console.error('프로필 정보 조회 실패:', error);
      } finally {
        setIsLoading(false);
      }
    };

    fetchProfile();
  }, []);

  // 시/도 변경 시 구/군 목록 업데이트 및 초기 로드 시 지역 정보 설정
  useEffect(() => {
    if (profile.province.length > 0) {
      const provinceValue = profile.province[0];
      const districts = DISTRICTS[provinceValue] || [];
      setAvailableDistricts(districts);
    } else {
      setAvailableDistricts([]);
    }
  }, [profile.province]);

  // 원본 프로필과 현재 입력값 비교하여 수정 여부 확인
  const hasChanges = (): boolean => {
    if (!originalProfile) return false;

    return (
      profile.name !== originalProfile.name ||
      profile.introduction !== originalProfile.introduction ||
      profile.emailNotification !== originalProfile.emailNotification ||
      profile.province.length !== originalProfile.province.length ||
      profile.district.length !== originalProfile.district.length ||
      (profile.province.length > 0 &&
        profile.province[0] !== originalProfile.province[0]) ||
      (profile.district.length > 0 &&
        profile.district[0] !== originalProfile.district[0])
    );
  };

  return (
    <Flex minH="100vh" bg="gray.50">
      {/* Sidebar */}
      <MyPageSidebar />

      {/* Main Content */}
      <Box flex={1} p={8}>
        <Box maxW="800px" mx="auto">
          <Text fontSize="2xl" fontWeight="bold" mb={0} whiteSpace="nowrap">
            {isLoading ? '로딩 중...' : profile.name || '사용자'}
            <Text fontSize="2xl" fontWeight="medium" mb={0} as="span">
              님, 반갑습니다
            </Text>
          </Text>
          <Separator mt={2} mb={8} borderColor="gray.400" borderWidth="1px" />
          {/* Profile Section */}
          <Flex gap={4} mb={8} align="start">
            <Box flexShrink={0} minW="120px" w="10%">
              <Avatar.Root width="120px" height="120px">
                <Avatar.Image src={profile.profileUrl || undefined} />
                <Avatar.Fallback name={profile.name || 'User'} />
              </Avatar.Root>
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
            <VStack align="stretch" gap={3}>
              <Dropdown
                options={PROVINCES}
                placeholder="시/도 선택"
                value={profile.province}
                onValueChange={(details) =>
                  setProfile({ ...profile, province: details.value })
                }
                fullWidth
                size="md"
              />
              <Dropdown
                options={availableDistricts}
                placeholder="시/군/구 선택"
                value={profile.district}
                onValueChange={(details) =>
                  setProfile({ ...profile, district: details.value })
                }
                fullWidth
                size="md"
                disabled={availableDistricts.length === 0}
              />
            </VStack>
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
              onClick={() => {
                // TODO: 프로필 수정 API 호출
                console.log('프로필 수정:', profile);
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

import { useState, useEffect } from 'react';
import {
  Box,
  Flex,
  Text,
  Input,
  Textarea,
  Avatar,
  Checkbox,
  VStack,
  HStack,
  Separator,
  Button,
} from '@chakra-ui/react';
import MyPageSidebar from '@/components/features/mypage/MyPageSidebar';
import Dropdown, {
  type DropdownOption,
} from '@/components/common/dropdown/Dropdown';

// 시/도 목록
const PROVINCES: DropdownOption[] = [
  { label: '서울특별시', value: 'seoul' },
  { label: '부산광역시', value: 'busan' },
  { label: '대구광역시', value: 'daegu' },
  { label: '인천광역시', value: 'incheon' },
  { label: '광주광역시', value: 'gwangju' },
  { label: '대전광역시', value: 'daejeon' },
  { label: '울산광역시', value: 'ulsan' },
  { label: '세종특별자치시', value: 'sejong' },
  { label: '경기도', value: 'gyeonggi' },
  { label: '강원도', value: 'gangwon' },
  { label: '충청북도', value: 'chungbuk' },
  { label: '충청남도', value: 'chungnam' },
  { label: '전라북도', value: 'jeonbuk' },
  { label: '전라남도', value: 'jeonnam' },
  { label: '경상북도', value: 'gyeongbuk' },
  { label: '경상남도', value: 'gyeongnam' },
  { label: '제주특별자치도', value: 'jeju' },
];

// 구/군 목록 (시/도별)
const DISTRICTS: Record<string, DropdownOption[]> = {
  seoul: [
    { label: '강남구', value: 'gangnam' },
    { label: '강동구', value: 'gangdong' },
    { label: '강북구', value: 'gangbuk' },
    { label: '강서구', value: 'gangseo' },
    { label: '관악구', value: 'gwanak' },
    { label: '광진구', value: 'gwangjin' },
    { label: '구로구', value: 'guro' },
    { label: '금천구', value: 'geumcheon' },
    { label: '노원구', value: 'nowon' },
    { label: '도봉구', value: 'dobong' },
    { label: '동대문구', value: 'dongdaemun' },
    { label: '동작구', value: 'dongjak' },
    { label: '마포구', value: 'mapo' },
    { label: '서대문구', value: 'seodaemun' },
    { label: '서초구', value: 'seocho' },
    { label: '성동구', value: 'seongdong' },
    { label: '성북구', value: 'seongbuk' },
    { label: '송파구', value: 'songpa' },
    { label: '양천구', value: 'yangcheon' },
    { label: '영등포구', value: 'yeongdeungpo' },
    { label: '용산구', value: 'yongsan' },
    { label: '은평구', value: 'eunpyeong' },
    { label: '종로구', value: 'jongno' },
    { label: '중구', value: 'jung' },
    { label: '중랑구', value: 'jungnang' },
  ],
  busan: [
    { label: '강서구', value: 'gangseo' },
    { label: '금정구', value: 'geumjeong' },
    { label: '남구', value: 'nam' },
    { label: '동구', value: 'dong' },
    { label: '동래구', value: 'dongnae' },
    { label: '부산진구', value: 'busanjin' },
    { label: '북구', value: 'buk' },
    { label: '사상구', value: 'sasang' },
    { label: '사하구', value: 'saha' },
    { label: '서구', value: 'seo' },
    { label: '수영구', value: 'suyeong' },
    { label: '연제구', value: 'yeonje' },
    { label: '영도구', value: 'yeongdo' },
    { label: '중구', value: 'jung' },
    { label: '해운대구', value: 'haeundae' },
    { label: '기장군', value: 'gijang' },
  ],
  gyeongnam: [
    { label: '거제시', value: 'geoje' },
    { label: '거창군', value: 'geochang' },
    { label: '고성군', value: 'goseong' },
    { label: '김해시', value: 'gimhae' },
    { label: '남해군', value: 'namhae' },
    { label: '밀양시', value: 'miryang' },
    { label: '사천시', value: 'sacheon' },
    { label: '산청군', value: 'sancheong' },
    { label: '양산시', value: 'yangsan' },
    { label: '의령군', value: 'uiryeong' },
    { label: '진주시', value: 'jinju' },
    { label: '창녕군', value: 'changnyeong' },
    { label: '창원시', value: 'changwon' },
    { label: '통영시', value: 'tongyeong' },
    { label: '하동군', value: 'hadong' },
    { label: '함안군', value: 'haman' },
    { label: '함양군', value: 'hamyang' },
    { label: '합천군', value: 'hapcheon' },
  ],
};

const MyPageHome = () => {
  const [profile, setProfile] = useState({
    name: '김상수',
    introduction: '안녕하세요 김가빈입법담당수석 입니다~!',
    province: [] as string[],
    district: [] as string[],
    emailNotification: false,
  });

  const [availableDistricts, setAvailableDistricts] = useState<
    DropdownOption[]
  >([]);

  // 시/도 변경 시 구/군 목록 업데이트
  useEffect(() => {
    if (profile.province.length > 0) {
      const provinceValue = profile.province[0];
      setAvailableDistricts(DISTRICTS[provinceValue] || []);
      setProfile((prev) => ({ ...prev, district: [] })); // 구/군 선택 초기화
    } else {
      setAvailableDistricts([]);
      setProfile((prev) => ({ ...prev, district: [] }));
    }
  }, [profile.province]);

  return (
    <Flex minH="100vh" bg="gray.50">
      {/* Sidebar */}
      <MyPageSidebar />

      {/* Main Content */}
      <Box flex={1} p={8}>
        <Box maxW="800px" mx="auto">
          <Text fontSize="2xl" fontWeight="bold" mb={0} whiteSpace="nowrap">
            김수진
            <Text fontSize="2xl" fontWeight="medium" mb={0} as="span">
              님, 반갑습니다
            </Text>
          </Text>
          <Separator mt={2} mb={8} borderColor="gray.400" borderWidth="1px" />
          {/* Profile Section */}
          <Flex gap={4} mb={8} align="start">
            <Box flexShrink={0} minW="120px" w="10%">
              <Avatar.Root width="120px" height="120px">
                <Avatar.Image src="https://images.unsplash.com/photo-1472099645785-5658abf4ff4e?w=400" />
                <Avatar.Fallback name={profile.name} />
              </Avatar.Root>
            </Box>
            <VStack align="stretch" gap={1} flex={1}>
              <Text fontSize="sm" color="gray.600" fontWeight="medium">
                닉네임
              </Text>
              <HStack gap={2} align="center">
                <Input
                  value={profile.name}
                  onChange={(e) =>
                    setProfile({ ...profile, name: e.target.value })
                  }
                  fontSize="md"
                  bg="white"
                  borderColor="gray.300"
                  flex={1}
                  _hover={{ borderColor: 'gray.400' }}
                  _focus={{
                    borderColor: 'blue.500',
                    boxShadow: '0 0 0 1px #3182ce',
                  }}
                />
                <Button
                  variant="ghost"
                  size="md"
                  px={3}
                  border="none"
                  bg="transparent"
                  color="gray.700"
                  fontWeight="medium"
                  _hover={{ bg: 'transparent', color: 'gray.900' }}
                  _active={{ bg: 'transparent' }}
                  boxShadow="none"
                  onClick={() => {
                    // TODO: 닉네임 변경 API 호출
                    console.log('닉네임 변경:', profile.name);
                  }}
                >
                  확인
                </Button>
              </HStack>
            </VStack>
            <VStack align="stretch" gap={1} flex={1}>
              <Text fontSize="sm" color="gray.600" fontWeight="medium">
                이메일
              </Text>
              <Text fontSize="md" color="gray.400">
                pizzayum@naver.com
              </Text>
            </VStack>
          </Flex>

          <Separator my={8} borderColor="gray.200" />

          {/* Profile Introduction */}
          <Box mb={8}>
            <Text fontSize="lg" fontWeight="bold" mb={2}>
              프로필소개
            </Text>
            <Text fontSize="sm" color="gray.600" mb={4}>
              간단한 자기소개를 작성할 수도 다른 사용자들의 내를 더 잘 이해할 수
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
              placeholder="안녕하세요 김가빈입법담당수석 입니다~!"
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
              관심 있는 지역을 등록하면주, 해당 지역과 관련있었던 정사를 빠르게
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
                    중요한 알림 자이어니 커뮤니티와 보 로메디어 운영뉴스 및,
                    이벤트와 업데이트 소식을 받아볼 수 있습니다.
                  </Text>
                </VStack>
              </HStack>
              <Checkbox.Root
                checked={profile.emailNotification}
                onCheckedChange={(details) =>
                  setProfile({
                    ...profile,
                    emailNotification: !!details.checked,
                  })
                }
                colorPalette="blue"
              >
                <Checkbox.HiddenInput />
                <Checkbox.Control />
              </Checkbox.Root>
            </HStack>
          </Box>
        </Box>
      </Box>
    </Flex>
  );
};

export default MyPageHome;

import { useState } from 'react';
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
} from '@chakra-ui/react';
import MyPageSidebar from '@/components/features/mypage/MyPageSidebar';

const MyPageHome = () => {
  const [profile, setProfile] = useState({
    name: '김상수',
    introduction: '안녕하세요 김가빈입법담당수석 입니다~!',
    location: '',
    city: '',
    district: '',
    emailNotification: false,
  });

  return (
    <Flex minH="100vh" bg="gray.50">
      {/* Sidebar */}
      <MyPageSidebar />

      {/* Main Content */}
      <Box flex={1} p={8}>
        <Box maxW="800px" mx="auto">
          <Text fontSize="2xl" fontWeight="bold" mb={8}>
            김수진님, 반갑습니다
          </Text>

          {/* Profile Section */}
          <Flex gap={8} mb={8}>
            <Box>
              <Avatar.Root size="xl">
                <Avatar.Image src="https://images.unsplash.com/photo-1472099645785-5658abf4ff4e?w=400" />
                <Avatar.Fallback name={profile.name} />
              </Avatar.Root>
            </Box>
            <VStack align="stretch" gap={1} flex={1}>
              <Text fontSize="sm" color="gray.600" fontWeight="medium">
                닉네임
              </Text>
              <Text fontSize="md" fontWeight="medium">
                {profile.name}
              </Text>
              <Text fontSize="sm" color="gray.600" fontWeight="medium" mt={4}>
                이메일
              </Text>
              <Text fontSize="md">pizzayum@naver.com</Text>
            </VStack>
          </Flex>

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
              onChange={(e) =>
                setProfile({ ...profile, introduction: e.target.value })
              }
              placeholder="안녕하세요 김가빈입법담당수석 입니다~!"
              rows={4}
              bg="white"
              borderColor="gray.300"
              _hover={{ borderColor: 'gray.400' }}
              _focus={{
                borderColor: 'blue.500',
                boxShadow: '0 0 0 1px #3182ce',
              }}
            />
            <Text fontSize="xs" color="gray.500" mt={2} textAlign="right">
              {profile.introduction.length}/0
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
              <Input
                placeholder="경상남도"
                value={profile.location}
                onChange={(e) =>
                  setProfile({ ...profile, location: e.target.value })
                }
                bg="white"
                borderColor="gray.300"
                _hover={{ borderColor: 'gray.400' }}
                _focus={{
                  borderColor: 'blue.500',
                  boxShadow: '0 0 0 1px #3182ce',
                }}
              />
              <Input
                placeholder="진주시"
                value={profile.city}
                onChange={(e) =>
                  setProfile({ ...profile, city: e.target.value })
                }
                bg="white"
                borderColor="gray.300"
                _hover={{ borderColor: 'gray.400' }}
                _focus={{
                  borderColor: 'blue.500',
                  boxShadow: '0 0 0 1px #3182ce',
                }}
              />
              <Input
                placeholder="반곡"
                value={profile.district}
                onChange={(e) =>
                  setProfile({ ...profile, district: e.target.value })
                }
                bg="white"
                borderColor="gray.300"
                _hover={{ borderColor: 'gray.400' }}
                _focus={{
                  borderColor: 'blue.500',
                  boxShadow: '0 0 0 1px #3182ce',
                }}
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

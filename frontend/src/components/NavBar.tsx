import {
  Box,
  Flex,
  Text,
  HStack,
  Image,
  useBreakpointValue,
  Drawer,
  IconButton,
} from '@chakra-ui/react';
import { Link, useNavigate, useLocation } from 'react-router-dom';
import BaseButton from './common/basebutton/BaseButton';
import { FiMapPin, FiMenu } from 'react-icons/fi';
import { useState, useEffect } from 'react';
import { useAuthStore } from '@/stores/authStore';
import ProfileMenu from '@/components/features/profile/ProfileMenu';
import { logout as logoutAPI } from '@/api/logout';
import RegionModal from '@/components/common/region/RegionModal';
import { parseRegionFromAPI } from '@/utils/region';
import { useRegionStore } from '@/stores/regionStore';

const NavBar = () => {
  const isMobile = useBreakpointValue({ base: true, md: false });
  const [isDrawerOpen, setIsDrawerOpen] = useState(false);
  const [isRegionModalOpen, setIsRegionModalOpen] = useState(false);
  const [selectedProvince, setSelectedProvince] = useState<string[]>([]);
  const [selectedDistrict, setSelectedDistrict] = useState<string[]>([]);
  const location = useLocation();
  const navigate = useNavigate();

  const user = useAuthStore((s) => s.user);
  const doLogout = useAuthStore((s) => s.logout);
  const username = user?.username || null;
  const setRegion = useRegionStore((s) => s.setRegion);
  const regionStoreProvince = useRegionStore((s) => s.province);
  const regionStoreDistrict = useRegionStore((s) => s.district);

  // 관리자 페이지에서는 NavBar를 숨김
  const isAdminPage = location.pathname.startsWith('/admin');

  // 사용자 정보에서 지역 정보 초기화 및 기본값 설정
  useEffect(() => {
    if (user?.location) {
      const { province, district } = parseRegionFromAPI(user.location, ' ');
      // 파싱된 지역이 유효하면 설정
      if (province.length > 0 && district.length > 0) {
        setSelectedProvince(province);
        setSelectedDistrict(district);
        setRegion(province, district);
        return;
      }
    }
    // 지역이 없거나 유효하지 않으면 기본값으로 성동구 설정
    const defaultProvince = ['서울특별시'];
    const defaultDistrict = ['성동구'];
    setSelectedProvince(defaultProvince);
    setSelectedDistrict(defaultDistrict);
    setRegion(defaultProvince, defaultDistrict);
  }, [user?.location, setRegion]);

  // 지역 store와 동기화 (초기 마운트 시)
  useEffect(() => {
    if (regionStoreProvince.length > 0 && regionStoreDistrict.length > 0) {
      setSelectedProvince(regionStoreProvince);
      setSelectedDistrict(regionStoreDistrict);
    }
  }, [regionStoreProvince, regionStoreDistrict]);

  const handleLogout = async () => {
    try {
      await logoutAPI();
    } finally {
      doLogout();
      navigate('/login');
    }
  };

  // 지역 표시 텍스트 생성
  const getRegionDisplayText = () => {
    if (selectedDistrict.length > 0) {
      return selectedDistrict[0];
    }
    if (selectedProvince.length > 0) {
      return selectedProvince[0];
    }
    // 사용자 정보에 지역이 있으면 사용
    if (user?.location) {
      const parts = user.location.split(' ');
      return parts.length > 1 ? parts[1] : parts[0];
    }
    // 지역이 선택되지 않았을 때
    return '지역을 선택해주세요';
  };

  // 관리자 네비게이션
  if (isAdminPage) {
    return null; // 어드민 페이지에서는 NavBar를 렌더링하지 않음
  }

  return (
    <Box
      position="sticky"
      top="0"
      zIndex="1000"
      bg="white"
      borderBottom="1px solid"
      borderColor="gray.200"
      px="pageX"
      py="4"
    >
      <Flex justify="space-between" align="center">
        {/* 왼쪽 섹션 - 로고 + 메뉴 */}
        <HStack gap={{ base: '4', md: '8' }} align="center">
          <Link to="/" style={{ textDecoration: 'none' }}>
            <HStack
              gap="2"
              cursor="pointer"
              _hover={{ opacity: 0.8 }}
              transition="opacity 0.2s"
            >
              <Image
                src="/logo.svg"
                alt="모아요 로고"
                h={{ base: '32px', md: '40px' }}
                objectFit="contain"
              />
              <Text
                fontSize={{ base: 'lg', md: 'xl' }}
                fontWeight="bold"
                color="gray.800"
              >
                모아요
              </Text>
            </HStack>
          </Link>

          {/* 메뉴 */}
          {!isMobile && (
            <HStack gap="6">
              <Link to="/notice" style={{ textDecoration: 'none' }}>
                <Text
                  fontSize="md"
                  fontWeight={
                    location.pathname.startsWith('/notice') ? 'bold' : 'medium'
                  }
                  color={
                    location.pathname.startsWith('/notice')
                      ? 'gray.800'
                      : 'gray.500'
                  }
                  cursor="pointer"
                  _hover={{ color: 'gray.700' }}
                  transition="color 0.2s"
                >
                  공지사항
                </Text>
              </Link>
              <Link to="/festival" style={{ textDecoration: 'none' }}>
                <Text
                  fontSize="md"
                  fontWeight={
                    location.pathname.startsWith('/festival')
                      ? 'bold'
                      : 'medium'
                  }
                  color={
                    location.pathname.startsWith('/festival')
                      ? 'gray.800'
                      : 'gray.500'
                  }
                  cursor="pointer"
                  _hover={{ color: 'gray.700' }}
                  transition="color 0.2s"
                >
                  축제
                </Text>
              </Link>
            </HStack>
          )}
        </HStack>

        {/* 오른쪽 섹션 - 위치 + 로그인 */}
        <HStack gap="4">
          {/* 위치 버튼 */}
          <BaseButton
            bg="gray.100"
            color="gray.700"
            borderRadius="full"
            fontWeight="medium"
            _hover={{ bg: 'gray.200' }}
            size={{ base: 'sm', md: 'md' }}
            w="auto"
            border="none"
            boxShadow="none"
            _active={{ bg: 'gray.300' }}
            _disabled={{ opacity: 1 }}
            onClick={() => setIsRegionModalOpen(true)}
          >
            <FiMapPin style={{ marginRight: '8px' }} />
            {getRegionDisplayText()}
          </BaseButton>

          {/* 모바일에서는 햄버거 메뉴, 데스크톱에서는 로그인/프로필 메뉴 */}
          {isMobile ? (
            <>
              <IconButton
                variant="ghost"
                aria-label="메뉴"
                onClick={() => setIsDrawerOpen(true)}
              >
                <FiMenu />
              </IconButton>

              <Drawer.Root
                open={isDrawerOpen}
                onOpenChange={(details) => setIsDrawerOpen(details.open)}
              >
                <Drawer.Backdrop />
                <Drawer.Positioner>
                  <Drawer.Content>
                    <Drawer.Header>
                      <Text fontSize="lg" fontWeight="bold">
                        메뉴
                      </Text>
                    </Drawer.Header>
                    <Drawer.Body>
                      <Flex direction="column" gap="4">
                        {/* 공지사항 및 축제 메뉴 */}
                        <BaseButton
                          onClick={() => {
                            navigate('/notice');
                            setIsDrawerOpen(false);
                          }}
                          w="full"
                          bg="transparent"
                          border="none"
                          boxShadow="none"
                          _hover={{ bg: 'gray.50' }}
                          justifyContent="flex-start"
                          color={
                            location.pathname.startsWith('/notice')
                              ? 'gray.800'
                              : 'gray.700'
                          }
                          fontWeight={
                            location.pathname.startsWith('/notice')
                              ? 'bold'
                              : 'medium'
                          }
                        >
                          공지사항
                        </BaseButton>
                        <BaseButton
                          onClick={() => {
                            navigate('/festival');
                            setIsDrawerOpen(false);
                          }}
                          w="full"
                          bg="transparent"
                          border="none"
                          boxShadow="none"
                          _hover={{ bg: 'gray.50' }}
                          justifyContent="flex-start"
                          color={
                            location.pathname.startsWith('/festival')
                              ? 'gray.800'
                              : 'gray.700'
                          }
                          fontWeight={
                            location.pathname.startsWith('/festival')
                              ? 'bold'
                              : 'medium'
                          }
                        >
                          축제
                        </BaseButton>

                        {/* 구분선 */}
                        <Box
                          borderTop="1px solid"
                          borderColor="gray.200"
                          my="2"
                        />

                        {username ? (
                          <>
                            <BaseButton
                              onClick={() => {
                                navigate('/mypage');
                                setIsDrawerOpen(false);
                              }}
                              w="full"
                              bg="transparent"
                              border="none"
                              boxShadow="none"
                              _hover={{ bg: 'gray.50' }}
                              justifyContent="flex-start"
                            >
                              마이페이지
                            </BaseButton>
                            <BaseButton
                              onClick={() => {
                                handleLogout();
                                setIsDrawerOpen(false);
                              }}
                              color="red.500"
                              w="full"
                              bg="transparent"
                              border="none"
                              boxShadow="none"
                              _hover={{ bg: 'gray.50' }}
                              justifyContent="flex-start"
                            >
                              로그아웃
                            </BaseButton>
                          </>
                        ) : (
                          <BaseButton
                            onClick={() => {
                              navigate('/login');
                              setIsDrawerOpen(false);
                            }}
                            color="gray.700"
                            fontWeight="medium"
                            _hover={{ bg: 'gray.50' }}
                            w="full"
                            bg="transparent"
                            border="none"
                            boxShadow="none"
                            _active={{ bg: 'gray.100' }}
                            _disabled={{ opacity: 1 }}
                            justifyContent="flex-start"
                          >
                            로그인/회원가입
                          </BaseButton>
                        )}
                      </Flex>
                    </Drawer.Body>
                  </Drawer.Content>
                </Drawer.Positioner>
              </Drawer.Root>
            </>
          ) : username ? (
            <ProfileMenu
              username={username}
              onClickMyPage={() => navigate('/mypage')}
              onClickBookmark={() => navigate('/mypage/bookmark')}
              onClickKeyword={() => navigate('/mypage/keyword')}
              onLogout={handleLogout}
            />
          ) : (
            <BaseButton
              onClick={() => navigate('/login')}
              color="gray.700"
              fontWeight="medium"
              _hover={{ bg: 'gray.50' }}
              w="auto"
              bg="transparent"
              border="none"
              boxShadow="none"
              _active={{ bg: 'gray.100' }}
              _disabled={{ opacity: 1 }}
            >
              로그인/회원가입
            </BaseButton>
          )}
        </HStack>

        {/* 지역 선택 모달 */}
        <RegionModal
          open={isRegionModalOpen}
          onOpenChange={(details) => setIsRegionModalOpen(details.open)}
          province={selectedProvince}
          district={selectedDistrict}
          onProvinceChange={(value) => {
            setSelectedProvince(value);
          }}
          onDistrictChange={(value) => {
            setSelectedDistrict(value);
          }}
          onConfirm={() => {
            // 지역 변경 시 store 업데이트
            // locationString이 변경되면 Notice/Festival 페이지의 useEffect가 자동으로 재실행됨
            setRegion(selectedProvince, selectedDistrict);
          }}
        />
      </Flex>
    </Box>
  );
};

export default NavBar;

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
import { FiMapPin, FiMenu, FiBell } from 'react-icons/fi';
import { useState, useEffect } from 'react';
import { useAuthStore } from '@/stores/authStore';
import { useRegionStore } from '@/stores/regionStore';
import ProfileMenu from '@/components/features/profile/ProfileMenu';
import { logout as logoutAPI } from '@/api/logout';
import RegionModal from '@/components/common/region/RegionModal';
import { parseRegionFromAPI } from '@/utils/region';
import { getMainAnnouncements } from '@/api/announcements';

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
  const isAdmin = useAuthStore((s) => s.isAdmin());
  const username = user?.username || null;

  // 지역 전역 상태
  const regionProvince = useRegionStore((s) => s.province);
  const regionDistrict = useRegionStore((s) => s.district);
  const setRegion = useRegionStore((s) => s.setRegion);

  // 관리자 페이지에서는 NavBar를 숨김
  const isAdminPage = location.pathname.startsWith('/admin');

  // 지역 전역 상태를 로컬 상태와 동기화
  useEffect(() => {
    setSelectedProvince(regionProvince);
    setSelectedDistrict(regionDistrict);
  }, [regionProvince, regionDistrict]);

  // 사용자 정보에서 지역 정보 초기화 (로그인 시)
  useEffect(() => {
    if (user?.location) {
      const { province, district } = parseRegionFromAPI(user.location, ' ');
      // 전역 상태에 저장
      setRegion(province, district);
    }
  }, [user?.location, setRegion]);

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
                htmlWidth="200"
                htmlHeight="50"
                w="100%"
                objectFit="contain"
              />
              <Text
                fontSize={{ base: 'lg', md: 'xl' }}
                fontWeight="bold"
                color="gray.800"
                whiteSpace="nowrap"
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
              <Link to="/community" style={{ textDecoration: 'none' }}>
                <Text
                  fontSize="md"
                  fontWeight={
                    location.pathname.startsWith('/community')
                      ? 'bold'
                      : 'medium'
                  }
                  color={
                    location.pathname.startsWith('/community')
                      ? 'gray.800'
                      : 'gray.500'
                  }
                  cursor="pointer"
                  _hover={{ color: 'gray.700' }}
                  transition="color 0.2s"
                >
                  커뮤니티
                </Text>
              </Link>
            </HStack>
          )}
        </HStack>

        {/* 오른쪽 섹션 - 위치 + 로그인 */}
        <HStack gap="4" align="center">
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

          {/* 알림 아이콘 - 로그인 사용자에게만 표시 */}
          {username && (
            <Box
              role="button"
              tabIndex={-1}
              onMouseDown={(event) => event.preventDefault()}
              onClick={() => {
                navigate('/notifications');
                requestAnimationFrame(() => {
                  if (document.activeElement instanceof HTMLElement) {
                    document.activeElement.blur();
                  }
                });
              }}
              display="inline-flex"
              alignItems="center"
              justifyContent="center"
              borderRadius="full"
              p={0}
              bg="transparent"
              color="gray.700"
              _hover={{ bg: 'transparent' }}
              _active={{ bg: 'transparent' }}
              css={{
                outline: '0px solid transparent !important',
                '&:focus': {
                  outline: '0px solid transparent !important',
                  boxShadow: '0 0 0 0 transparent !important',
                },
                '&:focus-visible': {
                  outline: '0px solid transparent !important',
                  boxShadow: '0 0 0 0 transparent !important',
                },
              }}
            >
              <FiBell size={20} />
            </Box>
          )}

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
                          color="gray.900"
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
                          color="gray.900"
                          fontWeight={
                            location.pathname.startsWith('/festival')
                              ? 'bold'
                              : 'medium'
                          }
                        >
                          축제
                        </BaseButton>
                        <BaseButton
                          onClick={() => {
                            navigate('/community');
                            setIsDrawerOpen(false);
                          }}
                          w="full"
                          bg="transparent"
                          border="none"
                          boxShadow="none"
                          _hover={{ bg: 'gray.50' }}
                          justifyContent="flex-start"
                          color="gray.900"
                          fontWeight={
                            location.pathname.startsWith('/community')
                              ? 'bold'
                              : 'medium'
                          }
                        >
                          커뮤니티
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
                                navigate('/notifications');
                                setIsDrawerOpen(false);
                              }}
                              w="full"
                              bg="transparent"
                              border="none"
                              boxShadow="none"
                              _hover={{ bg: 'gray.50' }}
                              justifyContent="flex-start"
                              color="gray.900"
                              fontWeight="medium"
                            >
                              알림
                            </BaseButton>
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
                              color="gray.900"
                              fontWeight="medium"
                            >
                              마이페이지
                            </BaseButton>
                            {isAdmin && (
                              <BaseButton
                                onClick={() => {
                                  navigate('/admin');
                                  setIsDrawerOpen(false);
                                }}
                                w="full"
                                bg="transparent"
                                border="none"
                                boxShadow="none"
                                _hover={{ bg: 'gray.50' }}
                                justifyContent="flex-start"
                                color="gray.900"
                                fontWeight="medium"
                              >
                                관리자
                              </BaseButton>
                            )}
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
              onClickAdmin={isAdmin ? () => navigate('/admin') : undefined}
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
          onProvinceChange={setSelectedProvince}
          onDistrictChange={setSelectedDistrict}
          onConfirm={async () => {
            // 전역 상태 업데이트 (region은 "서울특별시 강남구" 형식으로 자동 생성됨)
            setRegion(selectedProvince, selectedDistrict);

            // 메인 API 호출 (지역 필터 적용)
            // region은 store에서 자동으로 "서울특별시 강남구" 형식으로 생성됨
            const regionString =
              selectedProvince.length > 0 && selectedDistrict.length > 0
                ? `${selectedProvince[0]} ${selectedDistrict[0]}`
                : null;

            try {
              await getMainAnnouncements(regionString);
            } catch (error) {
              console.error('메인 데이터 갱신 실패:', error);
            }
          }}
        />
      </Flex>
    </Box>
  );
};

export default NavBar;

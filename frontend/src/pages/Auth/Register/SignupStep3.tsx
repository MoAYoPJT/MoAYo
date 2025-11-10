import { useState } from 'react';
import { VStack, HStack, Text, Link, Icon } from '@chakra-ui/react';
import { LuArrowLeft, LuMapPin } from 'react-icons/lu';
import BaseButton from '@/components/common/basebutton/BaseButton';
import RegionSelector from '@/components/common/region/RegionSelector';
import SignupHeader from '@/components/features/signup/SignupHeader';
import SignupLayout from '@/components/features/signup/SignupLayout';

interface SignupStep3Props {
  onPrevious: () => void;
  onComplete: (data: { province: string[]; district: string[] }) => void;
  isLoading?: boolean;
  initialData?: {
    province: string[];
    district: string[];
  };
}

const SignupStep3 = ({
  onPrevious,
  onComplete,
  isLoading = false,
  initialData,
}: SignupStep3Props) => {
  const [selectedProvince, setSelectedProvince] = useState<string[]>(
    initialData?.province ?? []
  );
  const [selectedDistrict, setSelectedDistrict] = useState<string[]>(
    initialData?.district ?? []
  );

  // 현재 위치로 설정
  const handleCurrentLocation = () => {
    alert('현재 위치 설정 기능은 추후 추가 예정입니다.');
    // TODO: 실제로는 Geolocation API를 사용하여 현재 위치를 가져옴
    // 임시로 서울특별시 강남구로 설정
    // setSelectedProvince(['서울특별시']);
    // setTimeout(() => {
    //   setSelectedDistrict(['강남구']);
    // }, 100);
  };

  const handleComplete = () => {
    console.log('Step3 데이터 전달:', {
      province: selectedProvince,
      district: selectedDistrict,
    });
    // ✅ 데이터를 부모에 전달
    onComplete({
      province: selectedProvince,
      district: selectedDistrict,
    });
  };

  const isFormValid = () => {
    return selectedProvince.length > 0 && selectedDistrict.length > 0;
  };

  return (
    <SignupLayout>
      <SignupHeader currentStep={3} />

      {/* 관심 지역 선택 */}
      <VStack gap={3} align="stretch">
        {/* 라벨과 현재 위치 버튼 */}
        <HStack justify="space-between" align="center">
          <Text textStyle="body-sm" color="gray.700" fontWeight="medium">
            관심 지역{' '}
            <Text as="span" color="red.500">
              *
            </Text>
          </Text>
          <Link
            onClick={handleCurrentLocation}
            color="brand.500"
            fontSize="sm"
            _hover={{ textDecoration: 'underline' }}
            cursor="pointer"
            display="flex"
            alignItems="center"
            gap={1}
          >
            <Icon as={LuMapPin} boxSize={4} />
            <Text>현재 위치</Text>
          </Link>
        </HStack>

        {/* 지역 선택 */}
        <RegionSelector
          province={selectedProvince}
          district={selectedDistrict}
          onProvinceChange={setSelectedProvince}
          onDistrictChange={setSelectedDistrict}
          size="lg"
        />
      </VStack>

      {/* 네비게이션 */}
      <VStack gap={4} align="stretch">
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
          <BaseButton
            onClick={handleComplete}
            w="50%"
            disabled={!isFormValid() || isLoading}
          >
            <Text>{isLoading ? '가입 중...' : '가입완료'}</Text>
          </BaseButton>
        </HStack>
      </VStack>
    </SignupLayout>
  );
};

export default SignupStep3;

import { useState, useEffect } from "react";
import { VStack, HStack, Text, Link, Icon } from "@chakra-ui/react";
import { LuArrowLeft, LuMapPin } from "react-icons/lu";
import BaseButton from "@/components/common/basebutton/BaseButton";
import Dropdown from "@/components/common/dropdown/Dropdown";
import SignupHeader from "@/components/features/signup/SignupHeader";
import SignupLayout from "@/components/features/signup/SignupLayout";

interface SignupStep3Props {
  onPrevious: () => void;
  onComplete: (data: { province: string[]; district: string[] }) => void;
  isLoading?: boolean;
}

// 시/도 목록
const PROVINCES = [
  { label: "서울특별시", value: "seoul" },
  { label: "부산광역시", value: "busan" },
  { label: "대구광역시", value: "daegu" },
  { label: "인천광역시", value: "incheon" },
  { label: "광주광역시", value: "gwangju" },
  { label: "대전광역시", value: "daejeon" },
  { label: "울산광역시", value: "ulsan" },
  { label: "세종특별자치시", value: "sejong" },
  { label: "경기도", value: "gyeonggi" },
  { label: "강원도", value: "gangwon" },
  { label: "충청북도", value: "chungbuk" },
  { label: "충청남도", value: "chungnam" },
  { label: "전라북도", value: "jeonbuk" },
  { label: "전라남도", value: "jeonnam" },
  { label: "경상북도", value: "gyeongbuk" },
  { label: "경상남도", value: "gyeongnam" },
  { label: "제주특별자치도", value: "jeju" },
];

// 구/군 목록 (시/도별)
const DISTRICTS: Record<string, { label: string; value: string }[]> = {
  seoul: [
    { label: "강남구", value: "gangnam" },
    { label: "강동구", value: "gangdong" },
    { label: "강북구", value: "gangbuk" },
    { label: "강서구", value: "gangseo" },
    { label: "관악구", value: "gwanak" },
    { label: "광진구", value: "gwangjin" },
    { label: "구로구", value: "guro" },
    { label: "금천구", value: "geumcheon" },
    { label: "노원구", value: "nowon" },
    { label: "도봉구", value: "dobong" },
    { label: "동대문구", value: "dongdaemun" },
    { label: "동작구", value: "dongjak" },
    { label: "마포구", value: "mapo" },
    { label: "서대문구", value: "seodaemun" },
    { label: "서초구", value: "seocho" },
    { label: "성동구", value: "seongdong" },
    { label: "성북구", value: "seongbuk" },
    { label: "송파구", value: "songpa" },
    { label: "양천구", value: "yangcheon" },
    { label: "영등포구", value: "yeongdeungpo" },
    { label: "용산구", value: "yongsan" },
    { label: "은평구", value: "eunpyeong" },
    { label: "종로구", value: "jongno" },
    { label: "중구", value: "jung" },
    { label: "중랑구", value: "jungnang" },
  ],
  busan: [
    { label: "강서구", value: "gangseo" },
    { label: "금정구", value: "geumjeong" },
    { label: "남구", value: "nam" },
    { label: "동구", value: "dong" },
    { label: "동래구", value: "dongnae" },
    { label: "부산진구", value: "busanjin" },
    { label: "북구", value: "buk" },
    { label: "사상구", value: "sasang" },
    { label: "사하구", value: "saha" },
    { label: "서구", value: "seo" },
    { label: "수영구", value: "suyeong" },
    { label: "연제구", value: "yeonje" },
    { label: "영도구", value: "yeongdo" },
    { label: "중구", value: "jung" },
    { label: "해운대구", value: "haeundae" },
    { label: "기장군", value: "gijang" },
  ],
  // 다른 지역도 추가할 수 있지만, 예시로 서울과 부산만 상세하게 작성
};

const SignupStep3 = ({
  onPrevious,
  onComplete,
  isLoading = false,
}: SignupStep3Props) => {
  const [selectedProvince, setSelectedProvince] = useState<string[]>([]);
  const [selectedDistrict, setSelectedDistrict] = useState<string[]>([]);
  const [availableDistricts, setAvailableDistricts] = useState<
    { label: string; value: string }[]
  >([]);

  // 시/도 변경 시 구/군 목록 업데이트
  useEffect(() => {
    if (selectedProvince.length > 0) {
      const provinceValue = selectedProvince[0];
      setAvailableDistricts(DISTRICTS[provinceValue] || []);
      setSelectedDistrict([]); // 구/군 선택 초기화
    } else {
      setAvailableDistricts([]);
      setSelectedDistrict([]);
    }
  }, [selectedProvince]);

  // 현재 위치로 설정
  const handleCurrentLocation = () => {
    // TODO: 실제로는 Geolocation API를 사용하여 현재 위치를 가져옴
    // 임시로 서울특별시 강남구로 설정
    setSelectedProvince(["seoul"]);
    setTimeout(() => {
      setSelectedDistrict(["gangnam"]);
    }, 100);
  };

  const handleComplete = () => {
    console.log("Step3 데이터 전달:", {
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
            관심 지역{" "}
            <Text as="span" color="red.500">
              *
            </Text>
          </Text>
          <Link
            onClick={handleCurrentLocation}
            color="brand.500"
            fontSize="sm"
            _hover={{ textDecoration: "underline" }}
            cursor="pointer"
            display="flex"
            alignItems="center"
            gap={1}
          >
            <Icon as={LuMapPin} boxSize={4} />
            <Text>현재 위치</Text>
          </Link>
        </HStack>

        {/* 시/도 선택 */}
        <Dropdown
          options={PROVINCES}
          placeholder="시/도 선택"
          value={selectedProvince}
          onValueChange={(details) => setSelectedProvince(details.value)}
          fullWidth
          size="lg"
        />

        {/* 구/군 선택 */}
        <Dropdown
          options={availableDistricts}
          placeholder="시/군/구 선택"
          value={selectedDistrict}
          onValueChange={(details) => setSelectedDistrict(details.value)}
          fullWidth
          size="lg"
          disabled={availableDistricts.length === 0}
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
            <Text>{isLoading ? "가입 중..." : "가입완료"}</Text>
          </BaseButton>
        </HStack>
      </VStack>
    </SignupLayout>
  );
};

export default SignupStep3;

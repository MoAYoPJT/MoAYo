import topicYouthJobIcon from '@/assets/imgs/topic/youth_job.webp';
import topicFamilyIcon from '@/assets/imgs/topic/family.webp';
import topicHealthIcon from '@/assets/imgs/topic/health.webp';
import topicCultureFestivalIcon from '@/assets/imgs/topic/culture_festival.webp';
import topicHousingIcon from '@/assets/imgs/topic/housing.webp';
import topicTrafficIcon from '@/assets/imgs/topic/traffic.webp';
import topicPetsIcon from '@/assets/imgs/topic/pets.webp';
import topicEnvironmentIcon from '@/assets/imgs/topic/environment.webp';
import topicSmallBusinessIcon from '@/assets/imgs/topic/small_business.webp';
import topicVolunteerIcon from '@/assets/imgs/topic/volunteer.webp';
import topicGeneralInfoIcon from '@/assets/imgs/topic/general_info.webp';
import topicSportsIcon from '@/assets/imgs/topic/sports.webp';

export interface Topic {
  id: string;
  name: string;
  icon: string;
  postCount: number;
}

// 토픽 이름 매핑 (ID로 이름 찾기용)
export const TOPIC_NAMES: Record<string, string> = {
  YOUTH_JOB: '청년·취업',
  FAMILY: '가족·육아',
  HEALTH: '건강',
  CULTURE_FESTIVAL: '문화·여가',
  HOUSING: '주거·부동산',
  TRAFFIC: '교통·주차',
  ENVIRONMENT: '환경',
  SMALL_BUSINESS: '소상공인',
  VOLUNTEER: '봉사·나눔',
  GENERAL_INFO: '일상·소통',
  PETS: '반려동물',
  SPORTS: '스포츠',
} as const;

// 프론트엔드 토픽 ID를 백엔드 숫자 ID로 매핑
export const TOPIC_ID_MAP: Record<string, number> = {
  YOUTH_JOB: 1,
  FAMILY: 2,
  HEALTH: 3,
  CULTURE_FESTIVAL: 4,
  HOUSING: 5,
  TRAFFIC: 6,
  ENVIRONMENT: 7,
  SMALL_BUSINESS: 8,
  VOLUNTEER: 9,
  GENERAL_INFO: 10,
  PETS: 11,
  SPORTS: 12,
} as const;

const DEFAULT_TOPIC_ICON = '/images/topic_temp.webp';

const topicIconMap: Record<keyof typeof TOPIC_NAMES, string> = {
  YOUTH_JOB: topicYouthJobIcon,
  FAMILY: topicFamilyIcon,
  HEALTH: topicHealthIcon,
  CULTURE_FESTIVAL: topicCultureFestivalIcon,
  HOUSING: topicHousingIcon,
  TRAFFIC: topicTrafficIcon,
  ENVIRONMENT: topicEnvironmentIcon,
  SMALL_BUSINESS: topicSmallBusinessIcon,
  VOLUNTEER: topicVolunteerIcon,
  GENERAL_INFO: topicGeneralInfoIcon,
  PETS: topicPetsIcon,
  SPORTS: topicSportsIcon,
};

// 토픽 목록
export const COMMUNITY_TOPICS: Topic[] = [
  {
    id: 'YOUTH_JOB',
    name: TOPIC_NAMES['YOUTH_JOB'],
    icon: topicIconMap.YOUTH_JOB,
    postCount: 512,
  },
  {
    id: 'FAMILY',
    name: TOPIC_NAMES['FAMILY'],
    icon: topicIconMap.FAMILY,
    postCount: 1086,
  },
  {
    id: 'HEALTH',
    name: TOPIC_NAMES['HEALTH'],
    icon: topicIconMap.HEALTH,
    postCount: 164,
  },
  {
    id: 'CULTURE_FESTIVAL',
    name: TOPIC_NAMES['CULTURE_FESTIVAL'],
    icon: topicIconMap.CULTURE_FESTIVAL,
    postCount: 512,
  },
  {
    id: 'HOUSING',
    name: TOPIC_NAMES['HOUSING'],
    icon: topicIconMap.HOUSING,
    postCount: 1086,
  },
  {
    id: 'TRAFFIC',
    name: TOPIC_NAMES['TRAFFIC'],
    icon: topicIconMap.TRAFFIC,
    postCount: 164,
  },
  {
    id: 'ENVIRONMENT',
    name: TOPIC_NAMES['ENVIRONMENT'],
    icon: topicIconMap.ENVIRONMENT,
    postCount: 164,
  },
  {
    id: 'SMALL_BUSINESS',
    name: TOPIC_NAMES['SMALL_BUSINESS'],
    icon: topicIconMap.SMALL_BUSINESS,
    postCount: 164,
  },
  {
    id: 'VOLUNTEER',
    name: TOPIC_NAMES['VOLUNTEER'],
    icon: topicIconMap.VOLUNTEER,
    postCount: 512,
  },
  {
    id: 'GENERAL_INFO',
    name: TOPIC_NAMES['GENERAL_INFO'],
    icon: topicIconMap.GENERAL_INFO,
    postCount: 1086,
  },
  {
    id: 'PETS',
    name: TOPIC_NAMES['PETS'],
    icon: topicIconMap.PETS,
    postCount: 164,
  },
  {
    id: 'SPORTS',
    name: TOPIC_NAMES['SPORTS'],
    icon: topicIconMap.SPORTS,
    postCount: 512,
  },
];

export const getTopicNameById = (
  topicId: keyof typeof TOPIC_NAMES
): string | undefined => {
  return TOPIC_NAMES[topicId];
};

export const getTopicIconByName = (topicName: string): string => {
  const entry = Object.entries(TOPIC_NAMES).find(
    ([, name]) => name === topicName
  );
  if (!entry) {
    return DEFAULT_TOPIC_ICON;
  }
  const [topicId] = entry as [keyof typeof TOPIC_NAMES, string];
  return topicIconMap[topicId] ?? DEFAULT_TOPIC_ICON;
};

// 백엔드 숫자 ID로 토픽 아이콘 가져오기
export const getTopicIconById = (topicId: number): string => {
  // TOPIC_ID_MAP의 역매핑 생성
  const idToTopicId = Object.entries(TOPIC_ID_MAP).find(
    ([, id]) => id === topicId
  );
  if (!idToTopicId) {
    return DEFAULT_TOPIC_ICON;
  }
  const [topicKey] = idToTopicId as [keyof typeof TOPIC_NAMES, number];
  return topicIconMap[topicKey] ?? DEFAULT_TOPIC_ICON;
};

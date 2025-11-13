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
// 토픽 목록
export const COMMUNITY_TOPICS: Topic[] = [
  {
    id: 'YOUTH_JOB',
    name: TOPIC_NAMES['YOUTH_JOB'],
    icon: '/images/topic_temp.png',
    postCount: 512,
  },
  {
    id: 'FAMILY',
    name: TOPIC_NAMES['FAMILY'],
    icon: '/images/topic_temp.png',
    postCount: 1086,
  },
  {
    id: 'HEALTH',
    name: TOPIC_NAMES['HEALTH'],
    icon: '/images/topic_temp.png',
    postCount: 164,
  },
  {
    id: 'CULTURE_FESTIVAL',
    name: TOPIC_NAMES['CULTURE_FESTIVAL'],
    icon: '/images/topic_temp.png',
    postCount: 512,
  },
  {
    id: 'HOUSING',
    name: TOPIC_NAMES['HOUSING'],
    icon: '/images/topic_temp.png',
    postCount: 1086,
  },
  {
    id: 'TRAFFIC',
    name: TOPIC_NAMES['TRAFFIC'],
    icon: '/images/topic_temp.png',
    postCount: 164,
  },
  {
    id: 'ENVIRONMENT',
    name: TOPIC_NAMES['ENVIRONMENT'],
    icon: '/images/topic_temp.png',
    postCount: 164,
  },
  {
    id: 'SMALL_BUSINESS',
    name: TOPIC_NAMES['SMALL_BUSINESS'],
    icon: '/images/topic_temp.png',
    postCount: 164,
  },
  {
    id: 'VOLUNTEER',
    name: TOPIC_NAMES['VOLUNTEER'],
    icon: '/images/topic_temp.png',
    postCount: 512,
  },
  {
    id: 'GENERAL_INFO',
    name: TOPIC_NAMES['GENERAL_INFO'],
    icon: '/images/topic_temp.png',
    postCount: 1086,
  },
  {
    id: 'PETS',
    name: TOPIC_NAMES['PETS'],
    icon: '/images/topic_temp.png',
    postCount: 164,
  },
  {
    id: 'SPORTS',
    name: TOPIC_NAMES['SPORTS'],
    icon: '/images/topic_temp.png',
    postCount: 512,
  },
];

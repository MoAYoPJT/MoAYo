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
// 토픽 목록
export const COMMUNITY_TOPICS: Topic[] = [
  {
    id: 'youth-job',
    name: TOPIC_NAMES['YOUTH_JOB'],
    icon: '/images/topic_temp.png',
    postCount: 512,
  },
  {
    id: 'family',
    name: TOPIC_NAMES['FAMILY'],
    icon: '/images/topic_temp.png',
    postCount: 1086,
  },
  {
    id: 'health',
    name: TOPIC_NAMES['HEALTH'],
    icon: '/images/topic_temp.png',
    postCount: 164,
  },
  {
    id: 'culture-festival',
    name: TOPIC_NAMES['CULTURE_FESTIVAL'],
    icon: '/images/topic_temp.png',
    postCount: 512,
  },
  {
    id: 'housing',
    name: TOPIC_NAMES['HOUSING'],
    icon: '/images/topic_temp.png',
    postCount: 1086,
  },
  {
    id: 'traffic',
    name: TOPIC_NAMES['TRAFFIC'],
    icon: '/images/topic_temp.png',
    postCount: 164,
  },
  {
    id: 'environment',
    name: TOPIC_NAMES['ENVIRONMENT'],
    icon: '/images/topic_temp.png',
    postCount: 164,
  },
  {
    id: 'small-business',
    name: TOPIC_NAMES['SMALL_BUSINESS'],
    icon: '/images/topic_temp.png',
    postCount: 164,
  },
  {
    id: 'volunteer',
    name: TOPIC_NAMES['VOLUNTEER'],
    icon: '/images/topic_temp.png',
    postCount: 512,
  },
  {
    id: 'general-info',
    name: TOPIC_NAMES['GENERAL_INFO'],
    icon: '/images/topic_temp.png',
    postCount: 1086,
  },
  {
    id: 'pets',
    name: TOPIC_NAMES['PETS'],
    icon: '/images/topic_temp.png',
    postCount: 164,
  },
  {
    id: 'sports',
    name: TOPIC_NAMES['SPORTS'],
    icon: '/images/topic_temp.png',
    postCount: 512,
  },
];

export interface Topic {
  id: string;
  name: string;
  icon: string;
  postCount: number;
}

// 토픽 이름 매핑 (ID로 이름 찾기용)
export const TOPIC_NAMES: Record<string, string> = {
  'youth-job': '청년·취업',
  'family': '가족·육아',
  'health': '건강',
  'culture-festival': '문화·여가',
  'housing': '주거·부동산',
  'traffic': '교통·주차',
  'environment': '환경',
  'small-business': '소상공인',
  'volunteer': '봉사·나눔',
  'general-info': '일상·소통',
  'pets': '반려동물',
  'sports': '스포츠',
} as const;

// 토픽 목록
export const COMMUNITY_TOPICS: Topic[] = [
  {
    id: 'youth-job',
    name: TOPIC_NAMES['youth-job'],
    icon: '/images/topic_temp.png',
    postCount: 512,
  },
  {
    id: 'family',
    name: TOPIC_NAMES['family'],
    icon: '/images/topic_temp.png',
    postCount: 1086,
  },
  {
    id: 'health',
    name: TOPIC_NAMES['health'],
    icon: '/images/topic_temp.png',
    postCount: 164,
  },
  {
    id: 'culture-festival',
    name: TOPIC_NAMES['culture-festival'],
    icon: '/images/topic_temp.png',
    postCount: 512,
  },
  {
    id: 'housing',
    name: TOPIC_NAMES['housing'],
    icon: '/images/topic_temp.png',
    postCount: 1086,
  },
  {
    id: 'traffic',
    name: TOPIC_NAMES['traffic'],
    icon: '/images/topic_temp.png',
    postCount: 164,
  },
  {
    id: 'environment',
    name: TOPIC_NAMES['environment'],
    icon: '/images/topic_temp.png',
    postCount: 164,
  },
  {
    id: 'small-business',
    name: TOPIC_NAMES['small-business'],
    icon: '/images/topic_temp.png',
    postCount: 164,
  },
  {
    id: 'volunteer',
    name: TOPIC_NAMES['volunteer'],
    icon: '/images/topic_temp.png',
    postCount: 512,
  },
  {
    id: 'general-info',
    name: TOPIC_NAMES['general-info'],
    icon: '/images/topic_temp.png',
    postCount: 1086,
  },
  {
    id: 'pets',
    name: TOPIC_NAMES['pets'],
    icon: '/images/topic_temp.png',
    postCount: 164,
  },
  {
    id: 'sports',
    name: TOPIC_NAMES['sports'],
    icon: '/images/topic_temp.png',
    postCount: 512,
  },
];


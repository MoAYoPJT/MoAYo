# 지역 정보 공유 플랫폼, 모아요 - Frontend

> 지역 기반 공지사항과 축제 정보를 공유하고, 커뮤니티를 통해 소통할 수 있는 웹 플랫폼입니다.

## ✨ 주요 기능

- 🔔 **지역별 맞춤 공지사항 및 축제 정보** - 사용자 지역에 맞는 정보 제공
- 💬 **커뮤니티 게시판** - 공지사항/축제 임베드 기능 지원
- 🔖 **북마크 및 키워드 알림** - 관심 있는 정보 관리
- 👤 **마이페이지 및 프로필 관리** - 개인 정보 및 활동 관리
- 🛠️ **관리자 크롤링 관리 시스템** - 크롤링 사이트 및 스케줄 관리

## 🛠 기술 스택

![React](https://img.shields.io/badge/React-19-61DAFB?logo=react&logoColor=white)
![TypeScript](https://img.shields.io/badge/TypeScript-5.9-3178C6?logo=typescript&logoColor=white)
![Vite](https://img.shields.io/badge/Vite-7-646CFF?logo=vite&logoColor=white)
![Chakra UI](https://img.shields.io/badge/Chakra%20UI-3.27-319795?logo=chakraui&logoColor=white)
![Zustand](https://img.shields.io/badge/Zustand-5.0-443F48?logo=zustand&logoColor=white)
![React Router](https://img.shields.io/badge/React%20Router-7.9-CA4245?logo=react-router&logoColor=white)

- **Frontend**: React 19 + TypeScript
- **UI**: Chakra UI v3
- **상태관리**: Zustand
- **라우팅**: React Router v7
- **빌드**: Vite
- **HTTP 클라이언트**: Axios

## 시작하기

### 사전 요구사항

- **Node.js**: 18.x 이상
- **npm**: 9.x 이상 (또는 yarn)

### 설치

```bash
# 의존성 설치
npm install
```

### 환경 변수 설정

프로젝트 루트에 `.env` 파일을 생성하고 다음 변수를 설정하세요:

```env
# API Base URL
VITE_BASE_URL=http://localhost:8000

# Mock API 사용 여부 (선택사항)
VITE_USE_MOCK_API=false
```

## 실행 방법

### 개발 서버 실행

```bash
# 개발 서버 시작 (포트: 5173)
npm run dev
```

개발 서버가 실행되면 브라우저에서 `http://localhost:5173`으로 접속할 수 있습니다.

### 프로덕션 빌드

```bash
# 프로덕션 빌드
npm run build
```

빌드된 파일은 `dist` 디렉토리에 생성됩니다.

### 빌드 미리보기

```bash
# 프로덕션 빌드 미리보기
npm run preview
```

### 기타 명령어

```bash
# Chakra UI 타입 생성
npm run typegen

# 코드 린팅
npm run lint

# Storybook 실행
npm run storybook

# Storybook 빌드
npm run build-storybook
```

## 프로젝트 구조

```
frontend/
├── 📁 src/
│   ├── 📁 api/              # API 통신 모듈
│   │   ├── 📄 announcements.ts
│   │   ├── 📄 bookmark.ts
│   │   ├── 📄 community.ts
│   │   ├── 📄 login.ts
│   │   └── ...
│   ├── 📁 components/       # 재사용 가능한 컴포넌트
│   │   ├── 📁 common/       # 공통 컴포넌트
│   │   │   ├── 📁 button/
│   │   │   ├── 📁 card/
│   │   │   ├── 📁 modal/
│   │   │   ├── 📁 pagination/
│   │   │   └── ...
│   │   ├── 📁 features/     # 기능별 컴포넌트
│   │   │   ├── 📁 community/
│   │   │   ├── 📁 mypage/
│   │   │   └── ...
│   │   └── 📁 ui/           # UI 유틸리티
│   ├── 📁 pages/            # 페이지 컴포넌트
│   │   ├── 📁 Main/         # 메인 페이지
│   │   ├── 📁 Notice/       # 공지사항
│   │   ├── 📁 Festival/     # 축제
│   │   ├── 📁 Community/    # 커뮤니티
│   │   ├── 📁 MyPage/       # 마이페이지
│   │   ├── 📁 Auth/         # 인증 (로그인/회원가입)
│   │   └── 📁 Admin/        # 관리자 페이지
│   ├── 📁 routes/           # 라우팅 설정
│   ├── 📁 stores/           # Zustand 상태 관리
│   ├── 📁 constants/        # 상수 정의
│   ├── 📁 hooks/            # 커스텀 훅
│   ├── 📁 utils/            # 유틸리티 함수
│   ├── 📄 theme.ts          # Chakra UI 테마 설정
│   └── 📄 App.tsx           # 루트 컴포넌트
├── 📁 public/               # 정적 파일
├── 📁 stories/              # Storybook 스토리
└── 📄 package.json
```

## 개발 가이드

### API 통신

모든 API 통신은 `src/api/` 디렉토리의 모듈을 통해 이루어집니다.

- `requests.ts`: Axios 인스턴스 설정 및 인터셉터
- 각 기능별 API 모듈: `announcements.ts`, `community.ts`, `bookmark.ts` 등

**API Base URL 설정**

환경 변수 `VITE_BASE_URL`을 통해 API 서버 주소를 설정합니다. 기본값은 `http://localhost:8000`입니다.

### 상태 관리

Zustand를 사용하여 전역 상태를 관리합니다.

- `authStore.ts`: 인증 상태 (로그인 정보, 토큰)
- `regionStore.ts`: 지역 선택 상태

### 스타일링

- **Chakra UI**: 컴포넌트 스타일링
- **Pretendard**: 웹폰트 (Pretendard Variable)

테마 설정은 `src/theme.ts`에서 관리됩니다.

### 라우팅

React Router DOM을 사용하여 클라이언트 사이드 라우팅을 구현합니다.

**주요 라우트:**

- `/` - 메인 페이지
- `/notice` - 공지사항 목록
- `/notice/:id` - 공지사항 상세
- `/festival` - 축제 목록
- `/festival/:id` - 축제 상세
- `/community` - 커뮤니티 목록
- `/community/posts/:postId` - 게시글 상세
- `/mypage` - 마이페이지
- `/login` - 로그인
- `/register` - 회원가입

전체 라우트는 `src/routes/AppRouter.tsx`에서 확인할 수 있습니다.

### 컴포넌트 개발

**Storybook**

컴포넌트 문서화 및 테스트를 위해 Storybook을 사용합니다.

```bash
# Storybook 실행
npm run storybook
```

**컴포넌트 구조**

- `components/common/`: 재사용 가능한 공통 컴포넌트
- `components/features/`: 특정 기능에 특화된 컴포넌트
- `components/ui/`: UI 유틸리티 컴포넌트

### TypeScript

프로젝트 전반에 TypeScript를 사용하여 타입 안정성을 보장합니다.

- `tsconfig.json`: TypeScript 설정
- `tsconfig.app.json`: 애플리케이션 타입 설정
- `tsconfig.node.json`: Node.js 타입 설정

## 관리자 페이지

관리자 권한이 있는 사용자는 크롤링 관리 시스템에 접근할 수 있습니다.

### 접속 방법

1. **관리자 계정으로 로그인**

   - 관리자 권한(`role: 'admin'`)이 있는 계정으로 로그인하면 자동으로 관리자 대시보드(`/admin`)로 이동합니다.

2. **직접 URL 접속**
   - 관리자 계정으로 로그인한 상태에서 다음 URL로 직접 접속할 수 있습니다:
     - `/admin` - 관리자 대시보드
     - `/admin/crawling` - 크롤링 사이트 관리
     - `/admin/crawling-schedule` - 크롤링 스케줄 관리
     - `/admin/crawl-logs` - 크롤링 로그 조회

**주의**: 관리자 권한이 없는 일반 사용자는 관리자 페이지에 접근할 수 없습니다.

## FAQ

### 빌드 에러가 발생해요

타입 에러가 발생하면 먼저 타입 생성을 실행하세요:

```bash
npm run typegen
npm run build
```

## 라이선스

이 프로젝트는 팀 프로젝트의 일부입니다.

import type { Meta, StoryObj } from "@storybook/react-vite";
import { MemoryRouter } from "react-router-dom";
import LoginPage from "./index";

const meta: Meta<typeof LoginPage> = {
  title: "Pages/Login",
  component: LoginPage,
  tags: ["autodocs"],
  parameters: {
    layout: "fullscreen",
    docs: {
      description: {
        component:
          "로그인 페이지 컴포넌트입니다. 이메일과 비밀번호를 입력하여 로그인할 수 있습니다.",
      },
    },
  },
  decorators: [
    (Story) => (
      <MemoryRouter>
        <Story />
      </MemoryRouter>
    ),
  ],
};

export default meta;
type Story = StoryObj<typeof LoginPage>;

// 기본 로그인 페이지
export const Default: Story = {};

// 로그인 페이지 설명
export const LoginPageDescription: Story = {
  parameters: {
    docs: {
      description: {
        story: `
## 로그인 페이지 구성 요소

### 🎨 디자인 특징
- **배경**: 그라데이션 배경 (보라색-파란색)
- **카드**: 중앙 정렬된 흰색 카드 with 그림자
- **로고**: 파란색 배경의 화살표 아이콘
- **타이포그래피**: "날좋아하니? 당근" 메인 타이틀

### 📝 입력 필드
- **이메일**: 이메일 형식 입력 필드
- **비밀번호**: 비밀번호 입력 필드 (숨김/표시 토글)
- **이메일 저장**: 체크박스 옵션

### 🔗 링크 및 버튼
- **비밀번호 찾기**: 파란색 링크
- **로그인 버튼**: 파란색 풀위드 버튼
- **회원가입**: 하단 회원가입 링크

### 🛠️ 사용된 컴포넌트
- \`BaseButton\`: 로그인 버튼
- \`TextInput\`: 이메일/비밀번호 입력
- \`Checkbox\`: 이메일 저장 옵션
- \`Chakra UI\`: 레이아웃 및 스타일링
        `,
      },
    },
  },
};

// 반응형 디자인 예제
export const ResponsiveDesign: Story = {
  parameters: {
    docs: {
      description: {
        story: `
## 반응형 디자인

로그인 페이지는 다양한 화면 크기에 대응합니다:

- **데스크톱**: 중앙 정렬된 카드 레이아웃
- **태블릿**: 적절한 패딩과 크기 조정
- **모바일**: 전체 화면 활용 및 터치 친화적 UI

### 📱 모바일 최적화
- 터치 친화적인 버튼 크기
- 적절한 입력 필드 간격
- 가독성 좋은 폰트 크기
        `,
      },
    },
  },
};

// 접근성 가이드
export const AccessibilityGuide: Story = {
  parameters: {
    docs: {
      description: {
        story: `
## 접근성 (Accessibility)

### ♿ 키보드 네비게이션
- Tab 키로 모든 입력 필드와 버튼에 접근 가능
- Enter 키로 로그인 버튼 활성화
- 체크박스는 Space 키로 토글

### 🎯 ARIA 라벨링
- 모든 입력 필드에 적절한 라벨 제공
- 비밀번호 필드에 보안 관련 힌트 제공
- 버튼과 링크에 명확한 텍스트 제공

### 🎨 색상 대비
- 충분한 색상 대비로 가독성 확보
- 색상에만 의존하지 않는 정보 전달
        `,
      },
    },
  },
};

// 사용법 가이드
export const UsageGuide: Story = {
  parameters: {
    docs: {
      description: {
        story: `
## 사용법 가이드

### 🔧 Props 및 상태 관리

\`\`\`tsx
const LoginPage = () => {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [rememberEmail, setRememberEmail] = useState(false);

  const handleLogin = () => {
    // 로그인 로직 구현
    console.log("로그인 시도:", { email, password, rememberEmail });
  };

  return (
    // JSX 구현
  );
};
\`\`\`

### 📋 주요 기능
1. **이메일 입력**: 이메일 형식 검증
2. **비밀번호 입력**: 보안을 위한 숨김 처리
3. **이메일 저장**: 로컬 스토리지 활용 가능
4. **로그인 처리**: 실제 API 연동 필요

### 🔗 링크 처리
- 비밀번호 찾기: 비밀번호 재설정 페이지로 이동
- 회원가입: 회원가입 페이지로 이동
        `,
      },
    },
  },
};

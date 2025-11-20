import type { Meta, StoryObj } from '@storybook/react';
import { useEffect } from 'react';
import {
  MemoryRouter,
  Route,
  Routes,
  useInRouterContext,
  useNavigate,
} from 'react-router-dom';
import SignupSuccessPage from './SignupSuccess';

const meta: Meta<typeof SignupSuccessPage> = {
  title: 'Pages/Signup/SignupSuccess',
  component: SignupSuccessPage,
  parameters: {
    layout: 'fullscreen',
    docs: {
      description: {
        component:
          '회원가입 완료 후 노출되는 확인 페이지입니다. 가입 안내와 로그인 이동 버튼을 제공합니다.',
      },
    },
  },
};

export default meta;
type Story = StoryObj<typeof meta>;

interface StoryWrapperProps {
  email?: string;
}

const SignupSuccessStoryWrapper = ({ email }: StoryWrapperProps) => {
  const inRouter = useInRouterContext();

  if (!inRouter) {
    return (
      <MemoryRouter
        initialEntries={[
          {
            pathname: '/register/success',
            state: email ? { email } : undefined,
          },
        ]}
      >
        <Routes>
          <Route path="/register/success" element={<SignupSuccessPage />} />
        </Routes>
      </MemoryRouter>
    );
  }

  return <SignupSuccessStoryInner email={email} />;
};

const SignupSuccessStoryInner = ({ email }: StoryWrapperProps) => {
  const navigate = useNavigate();

  useEffect(() => {
    navigate('/register/success', {
      state: email ? { email } : undefined,
      replace: true,
    });
  }, [navigate, email]);

  return <SignupSuccessPage />;
};

export const Default: Story = {
  render: () => <SignupSuccessStoryWrapper email="festivallover@example.com" />,
};

export const WithoutEmailState: Story = {
  render: () => <SignupSuccessStoryWrapper />,
  parameters: {
    docs: {
      description: {
        story:
          '이메일 정보가 전달되지 않은 경우에도 페이지가 정상적으로 렌더링되는지 확인할 수 있습니다.',
      },
    },
  },
};

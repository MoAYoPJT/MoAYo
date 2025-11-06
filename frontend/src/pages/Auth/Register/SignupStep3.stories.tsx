import type { Meta, StoryObj } from '@storybook/react';
import { MemoryRouter } from 'react-router-dom';
import SignupStep3 from './SignupStep3';

const meta: Meta<typeof SignupStep3> = {
  title: 'Pages/Signup/Step3',
  component: SignupStep3,
  tags: ['autodocs'],
  parameters: {
    layout: 'fullscreen',
    docs: {
      description: {
        component: '회원가입 3단계 - 최종 확인 페이지입니다.',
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
  argTypes: {
    onPrevious: { action: 'previous clicked' },
    onComplete: { action: 'complete clicked' },
  },
};

export default meta;
type Story = StoryObj<typeof meta>;

export const Default: Story = {
  args: {},
};

export const WithPlaceholderContent: Story = {
  args: {},
  parameters: {
    docs: {
      description: {
        story: '3단계에서 지역선택을 할 수 있습니다.',
      },
    },
  },
};

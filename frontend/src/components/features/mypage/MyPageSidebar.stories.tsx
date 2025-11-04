import type { Meta, StoryObj } from '@storybook/react';
import { BrowserRouter } from 'react-router-dom';
import MyPageSidebar from './MyPageSidebar';

const meta = {
  title: 'Features/MyPage/MyPageSidebar',
  component: MyPageSidebar,
  parameters: {
    layout: 'padded',
  },
  decorators: [
    (Story) => (
      <BrowserRouter>
        <Story />
      </BrowserRouter>
    ),
  ],
  tags: ['autodocs'],
} satisfies Meta<typeof MyPageSidebar>;

export default meta;
type Story = StoryObj<typeof meta>;

export const Default: Story = {};


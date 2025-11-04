import type { Meta, StoryObj } from '@storybook/react';
import { Box } from '@chakra-ui/react';
import { MemoryRouter } from 'react-router-dom';
import NavBar from './NavBar';

const meta: Meta<typeof NavBar> = {
  title: 'Components/NavBar',
  component: NavBar,
  tags: ['autodocs'],
  parameters: {
    layout: 'fullscreen',
  },
  decorators: [
    (Story) => (
      <MemoryRouter>
        <Box w="100%" minH="100vh">
          <Story />
          <Box p={8} bg="gray.50" minH="100vh">
            <Box p={4} bg="white" borderRadius="md" mb={4}>
              스크롤 테스트를 위한 콘텐츠 1
            </Box>
            <Box p={4} bg="white" borderRadius="md" mb={4}>
              스크롤 테스트를 위한 콘텐츠 2
            </Box>
            <Box p={4} bg="white" borderRadius="md" mb={4}>
              스크롤 테스트를 위한 콘텐츠 3
            </Box>
            <Box p={4} bg="white" borderRadius="md" mb={4}>
              스크롤 테스트를 위한 콘텐츠 4
            </Box>
            <Box p={4} bg="white" borderRadius="md" mb={4}>
              스크롤 테스트를 위한 콘텐츠 5
            </Box>
          </Box>
        </Box>
      </MemoryRouter>
    ),
  ],
};

export default meta;
type Story = StoryObj<typeof NavBar>;

export const Default: Story = {};

export const Mobile: Story = {
  parameters: {
    viewport: {
      defaultViewport: 'mobile1',
      viewport: {
        width: 375,
        height: 667,
      },
    },
  },
};

export const Tablet: Story = {
  parameters: {
    viewport: {
      defaultViewport: 'tablet',
      viewport: {
        width: 768,
        height: 1024,
      },
    },
  },
};

export const Desktop: Story = {
  parameters: {
    viewport: {
      defaultViewport: 'desktop',
      viewport: {
        width: 1024,
        height: 768,
      },
    },
  },
};

export const LargeDesktop: Story = {
  parameters: {
    viewport: {
      defaultViewport: 'desktop',
      viewport: {
        width: 1920,
        height: 1080,
      },
    },
  },
};

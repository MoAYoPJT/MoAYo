/// <reference types="vitest/config" />
import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";
import tsconfigPaths from "vite-tsconfig-paths";
import viteCompression from 'vite-plugin-compression';
import { VitePWA } from 'vite-plugin-pwa';

// https://vite.dev/config/
import path from "node:path";
import { fileURLToPath } from "node:url";
import { storybookTest } from "@storybook/addon-vitest/vitest-plugin";

const dirname =
  typeof __dirname !== "undefined"
    ? __dirname
    : path.dirname(fileURLToPath(import.meta.url));

// More info at: https://storybook.js.org/docs/next/writing-tests/integrations/vitest-addon
export default defineConfig({
  plugins: [
    react(),
    tsconfigPaths(),
    viteCompression({
      verbose: true,
      disable: false,
      threshold: 10240,
      algorithm: 'gzip',
      ext: '.gz',
    }),
    VitePWA({
      strategies: 'injectManifest',
      srcDir: 'src',
      filename: 'sw.js',
      registerType: 'autoUpdate',
      injectRegister: false,
      manifest: false,
      devOptions: {
        enabled: true,
        type: 'module',
      },
    })
  ],
  resolve: {
    // [중요] React 중복 로딩 방지
    dedupe: ['react', 'react-dom'],
  },
  build: {
    rollupOptions: {
      output: {
        manualChunks(id) {
          // 1. 페이지별 분할 (이건 유지하는 게 성능에 좋습니다)
          if (id.includes('src/pages/Admin') || id.includes('src/components/features/admin')) {
            return 'admin-chunk';
          }
          if (id.includes('src/pages/Community') || id.includes('src/components/features/community')) {
            return 'community-chunk';
          }
          if (id.includes('src/pages/MyPage') || id.includes('src/components/features/mypage')) {
            return 'mypage-chunk';
          }
          if (id.includes('src/pages/Auth') || id.includes('src/components/features/signup')) {
            return 'auth-chunk';
          }
          if (id.includes('src/pages/Festival') || id.includes('src/components/features/festival')) {
            return 'festival-chunk';
          }
          if (id.includes('src/pages/Notice') || id.includes('src/components/features/notice')) {
            return 'notice-chunk';
          }

          // 2. [핵심 수정] 라이브러리 뭉치기 (Vendor Chunking)
          // React, Emotion, Chakra, Router 등 서로 의존성 있는 것들을 하나로 합쳐야 
          // 'AsyncMode' 에러나 'Initialization' 에러가 사라집니다.
          if (id.includes('node_modules')) {
            if (
              id.includes('react') ||
              id.includes('react-dom') ||
              id.includes('react-router') ||
              id.includes('@emotion') ||
              id.includes('@chakra-ui') ||
              id.includes('framer-motion') ||
              id.includes('axios') ||
              id.includes('zustand')
            ) {
              return 'vendor'; // 핵심 라이브러리는 모두 여기로!
            }

            // 그 외 나머지 라이브러리들
            return 'libs';
          }
        },
        // 파일명 패턴 설정
        chunkFileNames: 'assets/[name]-[hash].js',
        entryFileNames: 'assets/[name]-[hash].js',
        assetFileNames: 'assets/[name]-[hash].[ext]'
      },
      treeshake: 'recommended', // 트리쉐이킹 활성화
    },
    target: 'es2020',
    sourcemap: false, // 디버깅을 위해 true 추천 (배포 시 꺼도 됨)
    chunkSizeWarningLimit: 2000 // 청크 크기 경고 한도 늘림 (vendor가 커지므로)
  },
  test: {
    projects: [
      {
        extends: true,
        plugins: [
          // The plugin will run tests for the stories defined in your Storybook config
          // See options at: https://storybook.js.org/docs/next/writing-tests/integrations/vitest-addon#storybooktest
          storybookTest({
            configDir: path.join(dirname, ".storybook"),
          }),
        ],
        test: {
          name: "storybook",
          browser: {
            enabled: true,
            headless: true,
            provider: "playwright",
            instances: [{ browser: "chromium" }],
          },
          setupFiles: [".storybook/vitest.setup.ts"],
        },
      },
    ],
  },
});
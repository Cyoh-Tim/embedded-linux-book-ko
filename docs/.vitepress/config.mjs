import { defineConfig } from 'vitepress'
import { readFileSync } from 'node:fs'
import { fileURLToPath } from 'node:url'

const sidebarData = JSON.parse(
  readFileSync(fileURLToPath(new URL('../../sidebar_data.json', import.meta.url)), 'utf-8')
)

export default defineConfig({
  lang: 'ko-KR',
  title: '밑바닥부터 올라가는 임베디드 리눅스',
  description: 'ARM 임베디드 리눅스 — 107장 + 부록 A~K',
  // GitHub Pages 프로젝트 페이지 주소: https://cyoh-tim.github.io/embedded-linux-book-ko/
  // 커스텀 도메인을 연결하거나 <계정>.github.io 저장소(사용자 페이지)로 옮기면
  // 이 줄을 지우거나 '/'로 바꿔야 한다 (그때는 주소 루트에서 시작하므로).
  base: '/embedded-linux-book-ko/',
  outDir: '../dist-site',
  cleanUrls: true,
  lastUpdated: false,

  // 본문 중 "[예제 82-9](82.5절)", "[23:20](`COND`)" 처럼 인용/비트 표기가
  // 우연히 마크다운 링크 문법과 겹치는 곳들이 있다(책 원문은 건드리지 않는다).
  // 실제 사이트 내비게이션 링크는 전부 스크립트가 생성한 결정론적 링크라
  // 데드링크 검사를 꺼도 안전하다.
  ignoreDeadLinks: true,

  head: [
    ['meta', { name: 'theme-color', content: '#2b6cb0' }],
  ],

  markdown: {
    lineNumbers: false,
    theme: { light: 'github-light', dark: 'github-dark' },
  },

  vite: {
    build: {
      minify: false,
      chunkSizeWarningLimit: 5000,
    },
  },

  themeConfig: {
    siteTitle: '임베디드 리눅스',
    outline: { level: [2, 2], label: '이 장의 목차' },
    docFooter: { prev: false, next: false },

    nav: [
      { text: '표지', link: '/' },
      { text: '전체 목차', link: '/toc' },
      { text: '1장부터 시작', link: '/chapters/ch001' },
    ],

    sidebar: sidebarData,

    search: {
      provider: 'local',
      options: {
        locales: {
          root: {
            translations: {
              button: { buttonText: '검색', buttonAriaLabel: '검색' },
              modal: {
                displayDetails: '자세히 보기',
                resetButtonTitle: '검색 초기화',
                backButtonTitle: '뒤로',
                noResultsText: '검색 결과가 없습니다',
                footer: {
                  selectText: '선택',
                  navigateText: '이동',
                  closeText: '닫기',
                },
              },
            },
          },
        },
      },
    },

    socialLinks: [],

    // --- 광고 (Google AdSense) ---
    // 지금은 enabled: false라 모든 광고 자리가 점선 placeholder로만 보인다(빌드/배포에 지장 없음).
    // 1) 사이트를 먼저 배포해서 공개 URL을 만든다 (README '배포' 항목 참고).
    // 2) 그 URL로 https://www.google.com/adsense 에 가입 신청 → 승인.
    // 3) 승인 후 발급받는 client ID(ca-pub-로 시작)와, 만든 광고 단위마다의 slot ID를
    //    아래 client / slots 에 채워 넣고 enabled: true 로 바꾼다.
    // 4) public/ads.txt 파일도 애드센스가 알려주는 실제 한 줄로 바꾼다.
    // 5) npm run docs:build 후 다시 배포.
    adsense: {
      enabled: false,
      client: '', // 예: 'ca-pub-1234567890123456'
      slots: {
        chapterTop: '',    // 각 장 본문 상단
        chapterBottom: '', // 각 장 본문 하단 (다음 장 카드 위)
        sideRail: '',      // 아주 넓은 화면에서 사이드바 옆 여백
        home: '',          // 표지 페이지
        toc: '',           // 전체 목차 페이지
      },
    },

    returnToTopLabel: '맨 위로',
    sidebarMenuLabel: '메뉴',
    darkModeSwitchLabel: '테마',
    lightModeSwitchTitle: '라이트 모드로 전환',
    darkModeSwitchTitle: '다크 모드로 전환',
  },
})

# 밑바닥부터 올라가는 임베디드 리눅스 — 웹북

`『밑바닥부터 올라가는 임베디드 리눅스』` (107장 + 부록 A~K)를 VitePress로 만든
읽기용 웹사이트입니다.

## 윈도우에서 시작하기

1. [nodejs.org](https://nodejs.org)에서 Node.js **LTS** 버전을 설치합니다(설치
   마법사가 npm도 같이 깔아 줍니다).
2. 이 zip을 원하는 폴더에 풀고, 그 폴더에서 **PowerShell**(또는 명령 프롬프트)을
   엽니다 — 폴더 안 빈 곳에서 Shift+우클릭 → "여기에 PowerShell 창 열기".
3. 아래 명령을 그대로 입력합니다.

```powershell
npm install
npm run docs:dev
```

4. 처음 실행하면 검색 인덱스를 만드느라 **1분 정도** "dts is not loaded..."
   같은 메시지가 계속 뜨는데 정상입니다. `http://localhost:5173` 주소가
   뜨면 준비된 것이니 브라우저로 열면 됩니다(수정하면 자동 새로고침도 됩니다).
   `docs:dev`는 메모리를 1GB 안팎만 씁니다 — 그냥 읽어보기만 할 목적이면
   이 단계에서 끝내도 됩니다. 아래에서 설명하는 메모리 문제는
   `npm run docs:build`(배포용 정적 사이트 생성)에만 해당합니다.

macOS/Linux에서도 명령어는 동일합니다(터미널만 다름).

```bash
npm install
npm run docs:dev       # http://localhost:5173 개발 서버 (핫 리로드)
npm run docs:build     # dist-site/ 에 정적 사이트 빌드
npm run docs:preview   # 빌드 결과 미리보기
```

### 실제 배포용으로 정적 사이트를 만들 때 — 메모리 주의

`npm run docs:build`(118개 페이지, 총 30MB 가까운 마크다운을 한 번에 렌더링)는
**RAM 7~8GB 이상**을 씁니다. 이 프로젝트를 만든 샌드박스(RAM 7.8GB)도 스왑
8GB를 추가하고 나서야 빌드가 끝났습니다. 노트북 RAM이 8GB보다 적다면 로컬에서
`docs:build`가 중간에 멈추거나(에러 없이 창만 닫히는 것처럼 보일 수 있습니다)
"JavaScript heap out of memory" 비슷한 메시지와 함께 실패할 수 있습니다.

**가장 쉬운 해결책은 로컬 빌드를 아예 안 하는 것입니다.** GitHub Pages / Vercel /
Netlify에 이 프로젝트를 올리면 그쪽 서버에서 빌드해 주는데, 보통 8GB 이상의
빌드 메모리를 주기 때문에 문제가 없습니다. 아래 "배포" 항목을 참고하세요.

그래도 윈도우에서 직접 `docs:build`를 돌려야 한다면, 가상 메모리(페이지 파일)를
늘려서 부족한 RAM을 디스크로 메울 수 있습니다.

1. 시작 메뉴에서 "고급 시스템 설정 보기" 검색 → 실행
2. "고급" 탭 → "성능" 아래 **설정** → "고급" 탭 → "가상 메모리" 아래 **변경**
3. "모든 드라이브에 대해 자동으로 관리" 체크 해제
4. 사용할 드라이브 선택 → **사용자 지정 크기** → 초기 크기·최대 크기에
   `8192`(MB, 즉 8GB) 입력 → 설정 → 확인
5. 컴퓨터 재시작 후 다시 `npm run docs:build` 실행

(관리자 권한이 필요하고, 디스크에 8GB 이상 여유 공간이 있어야 합니다.)

## 광고 (Google 애드센스) 붙이기

광고를 넣을 자리가 이미 5곳 만들어져 있습니다. 지금은 애드센스를 아직 안 켜서
전부 아래처럼 점선 박스(placeholder)로만 보이고, 빌드/배포에는 전혀 지장이 없습니다.

- 각 장/부록 **본문 상단** (제목 카드 바로 아래)
- 각 장/부록 **본문 하단** (다음 장 카드 위)
- **표지** 페이지 (features 카드 아래)
- **전체 목차** 페이지 (제목 아래)
- 아주 넓은 화면(1600px 이상)에서만 보이는 **본문 오른쪽 여백** 세로 광고

### 켜는 순서

1. 사이트를 먼저 배포해서 공개 URL을 만듭니다 (아래 "배포" 참고). 애드센스
   심사는 실제로 접속되는 사이트가 있어야 신청할 수 있습니다.
2. [google.com/adsense](https://www.google.com/adsense) 에서 그 URL로 가입 신청 →
   심사를 기다립니다 (보통 며칠~몇 주 걸릴 수 있습니다).
3. 승인되면 애드센스 대시보드에서:
   - **publisher ID** 확인 (`ca-pub-`로 시작하는 코드, 계정 전체에 하나)
   - "광고 단위 만들기"로 위 5개 자리마다 하나씩 만들고, 각 **광고 단위 ID**(slot)를
     받습니다. 다 만들 필요 없이 원하는 자리만 만들어도 됩니다.
4. `docs/.vitepress/config.mjs`에서 `themeConfig.adsense` 부분을 채웁니다.
   ```js
   adsense: {
     enabled: true,
     client: 'ca-pub-1234567890123456',
     slots: {
       chapterTop: '1111111111',    // 비워두면 그 자리는 계속 placeholder로 남음
       chapterBottom: '2222222222',
       sideRail: '',                // 이 자리는 안 쓰고 싶다면 빈 문자열로 유지
       home: '4444444444',
       toc: '5555555555',
     },
   },
   ```
5. `docs/public/ads.txt` 파일 내용을, 애드센스가 "사이트" 메뉴에서 알려주는 실제
   한 줄(`google.com, pub-..., DIRECT, f08c47fec0942fa0` 형태)로 바꿔치기합니다.
6. `npm run docs:build`로 다시 빌드하고 재배포하면 실제 광고가 뜨기 시작합니다.

원본 책 마크다운(`chapters/*.md`)이나 `build_structure.py`를 다시 실행해도 이
설정은 `config.mjs`에만 있으므로 그대로 유지됩니다.

## 배포

`dist-site/`가 순수 정적 사이트입니다. Netlify/Vercel/GitHub Pages/Cloudflare Pages
아무 곳에나 그대로 올리면 됩니다.

### GitHub Pages로 배포하기 (가장 쉬운 무료 방법)

이 프로젝트는 `cyoh-tim` 계정의 `embedded-linux-book-ko` 저장소 기준으로 이미
설정이 끝나 있습니다 — `docs/.vitepress/config.mjs`의
`base: '/embedded-linux-book-ko/'`와 `.github/workflows/deploy.yml`이 이미
들어 있어서, 아래 순서만 그대로 따라 하면 됩니다. (저장소 이름을 바꾸고
싶다면 `base` 값도 같이 바꿔야 합니다.)

1. github.com에서 새 저장소를 만듭니다 — 이름 `embedded-linux-book-ko`,
   **Public**, README/`.gitignore`/license는 아무것도 체크하지 않고 생성
   ("Add a README file" 등 전부 체크 해제 — 이미 로컬에 파일이 있으므로).
2. 압축을 푼 폴더 안에서 아래 명령을 그대로 실행합니다.
   ```bash
   git init
   git add .
   git commit -m "웹북 초기 배포"
   git branch -M main
   git remote add origin https://github.com/cyoh-tim/embedded-linux-book-ko.git
   git push -u origin main
   ```
   (`node_modules/`, `dist-site/`, 캐시 폴더는 `.gitignore`에 이미 등록되어
   있어서 자동으로 제외됩니다.)
3. 저장소 페이지에서 **Settings → Pages → Build and deployment → Source**를
   "GitHub Actions"로 바꿉니다.
4. push가 끝나면 저장소의 **Actions** 탭에서 "Deploy VitePress site" 워크플로가
   자동으로 시작됩니다 (빌드는 GitHub 서버의 7GB+ 메모리에서 돌기 때문에
   로컬 메모리 걱정이 없습니다). 초록 체크가 뜨면 완료.
5. `https://cyoh-tim.github.io/embedded-linux-book-ko/`에서 사이트를 확인할
   수 있습니다.
6. 이후로는 `git add . && git commit -m "..." && git push`만 하면 몇 분 뒤
   자동으로 재배포됩니다.

### 다른 선택지

Vercel이나 Netlify, Cloudflare Pages는 GitHub 저장소만 연결하면 YAML 없이도
빌드 명령(`npm run docs:build`)과 출력 폴더(`dist-site`)만 지정해서 자동 배포해
줍니다 — 어느 쪽이든 "빌드 설정"에서 그 두 값만 넣으면 됩니다.

## 구조

```
docs/
  .vitepress/
    config.mjs        # 사이트 설정(제목/사이드바/검색/outline 등)
    theme/
      index.mjs        # 기본 테마 확장 (doc-before/doc-after/layout-top 슬롯에 컴포넌트 삽입)
      ChapterHero.vue   # 장 상단 배지+제목+부 카드 (+ 상단 광고 자리)
      RelatedRefs.vue   # "이어지는 내용" 참조 카드
      ChapterNav.vue    # 하단 이전/다음 장 카드 (+ 하단 광고 자리)
      AdSlot.vue        # 광고 한 자리 (config.mjs 설정에 따라 실제 광고 or placeholder)
      SideRailAd.vue    # 아주 넓은 화면에서만 뜨는 오른쪽 여백 세로 광고
      custom.css
    public/
      ads.txt          # 애드센스 ads.txt (승인 후 실제 내용으로 교체)
  chapters/ch001.md ~ ch107.md
  appendix/appA.md ~ appK.md
  index.md             # 표지 (+ 광고 자리)
  toc.md               # 전체 목차 (+ 광고 자리)
sidebar_data.json      # 사이드바 트리 (build_structure.py 산출물)
build_structure.py      # 원본 책 마크다운(chapters/*.md)을 docs/로 변환하는 스크립트
```

## 페이지별 자동 기능

각 장/부록 마크다운의 frontmatter에 다음이 자동으로 채워져 있습니다.

- `title`, `chapterNum`/`appendixLetter`, `partLabel`
- `prevLink`/`prevTitle`, `nextLink`/`nextTitle` — 책의 실제 순서(1~107장 → 부록 A~K)를
  그대로 따르는 결정론적 이전/다음 장. 하단에 카드로 표시됩니다.
- `related` — 본문 상단(그 장의 도입부, 첫 `##` 절 앞)에서 정규식으로 뽑아낸
  "NN장" / "NN.MM절" 교차 참조. 상단에 "이어지는 내용" 카드로 표시됩니다.

또한 `build_structure.py`가 원본 마크다운을 docs/로 복사하면서 다음도 자동 처리합니다.

- 오른쪽 "이 장의 목차"는 VitePress의 기본 outline 기능(`##` 절 제목 기준)을 그대로 씁니다.
- `★ 실측` / `실측` 표시가 붙은 코드 블록은 `::: details` 접이식 박스로 자동으로 감쌉니다.
- 바로 붙어 있는 ` ```c ` + ` ```asm ` 쌍은 `::: code-group` 탭(“C 코드” / “objdump 결과”)으로
  자동으로 합칩니다.
- 원본 마크다운에 있던, VitePress(Vue SFC 컴파일러) 렌더링을 깨뜨리는 몇 가지
  드문 구문 문제(줄바꿈을 포함한 인라인 코드 스팬이 `<...>`로 시작하는 다음 줄과
  충돌하는 경우, 표 셀 안에서 이스케이프 안 된 `|`)도 자동으로 고칩니다. 원본
  `chapters/*.md`의 실제 내용(문장)은 전혀 바꾸지 않고, 공백/이스케이프 같은
  마크다운 문법 차원의 수정만 합니다.

## 원본에서 다시 생성하기

`build_structure.py`는 `/home/claude/book/chapters/*.md`(이 프로젝트를 만든
샌드박스 안의 경로)를 읽어서 `docs/chapters/`, `docs/appendix/`, `docs/index.md`,
`docs/toc.md`, `sidebar_data.json`을 새로 만듭니다. 원본 책 마크다운을 다른 위치에
두셨다면 스크립트 맨 위 `SRC` 상수를 그 경로로 바꾸고 실행하세요.

```bash
python3 build_structure.py
```

지금 `docs/` 안의 내용은 이미 이 스크립트의 산출물이므로, 원본 마크다운을 갖고
있지 않다면 이 단계는 건너뛰어도 됩니다.

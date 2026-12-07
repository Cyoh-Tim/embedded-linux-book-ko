---
title: "부록H BitBake·Yocto 메타데이터 변수 레퍼런스"
appendixLetter: "H"
prevTitle: "부록G SDRAM 인터페이스와 타이밍"
prevLink: "/appendix/appG"
nextTitle: "부록I 오픈소스 라이선스 원문 요약 (GPLv2·GPLv3·MIT·Apache 2.0)"
nextLink: "/appendix/appI"
---
## 이 부록의 범위

9부(92장~105장)는 BitBake와 Yocto를 처음부터 손으로 익혔다. `helloworld`라는
레시피 한 줄부터 시작했다. 실제 오픈소스 프로젝트(zlib·cJSON·efibootmgr)를
레시피로 감싸고, 커스텀 배포판과 BSP까지 실제로 빌드했다. 그 과정에서 수십 개의
BitBake 변수를 실측으로 확인했다. 문제는 따로 있다. 레시피를 쓰다가 "그 변수가
정확히 몇 장 몇 절에서 나왔더라"를 찾으려면 14개 장을 다시 뒤져야 한다.

이 부록은 그 변수들을 **카테고리별로 모아 찾아보기 쉽게 정리한 표**다. 개념을
처음부터 다시 설명하지 않는다. 대신 "이 변수는 9부 어디에서 실측으로 확인했는가"를
정확히 가리킨다. 실제 기본값은 이 책이 확보한 진짜 Poky 소스 트리에서 직접 그레핑한
값을 싣는다. 개념 설명이 필요하면 표시된 장·절로 돌아가서 읽으면 된다.

### 이 부록이 근거로 삼은 두 개의 실제 소스

이 부록은 서로 다른 두 개의 **실제** Yocto 소스를 함께 쓴다. 둘 다 가짜가 아니다.
다만 버전이 다르므로 반드시 구분해서 읽어야 한다.

1. **9부 본문이 실제로 빌드에 쓴 환경**: 93.7절에서 밝혔듯, 이 책은 `poky` 슈퍼 프로젝트를
   그대로 클론하지 않았다. 대신 `bitbake-setup`으로 `bitbake`·`openembedded-core`·`meta-yocto`
   세 저장소를 조합했다. 93장 빌드 로그(`code/ch93/03_wrynose_build.log`)에 찍힌
   값이 바로 `Build Configuration`이다.

   ```
   BB_VERSION           = "2.18.0"
   DISTRO               = "poky"
   DISTRO_VERSION       = "6.0.3"
   meta                 = "wrynose:00c66f1d38a234f7738c2eb8fafa41b4f057a865"
   ```

   즉 9부 본문의 모든 실측 명령어·출력은 릴리스 **6.0 "wrynose"**에서 나온 값이다.
   기준 저장소는 openembedded-core·bitbake다. 93.7절에서 확인했듯 `poky` 저장소 자체에는 이 글을
   쓰는 시점까지 `wrynose` 브랜치가 아직 없다. `openembedded-core`와 `bitbake`
   저장소에만 있다. 이 부록에서 **"9부 실측"**이라고 표시한 값은 전부 이 환경에서
   나온 것이다.

2. **이 부록이 `bitbake.conf` 기본값을 직접 그레핑한 소스**: `/home/claude/yocto_build/poky`
   경로에 실제로 받아져 있는 Poky 체크아웃이다. 브랜치를 직접 확인하면 이렇다.

   ```
   $ git -C /home/claude/yocto_build/poky branch -a
   * scarthgap
     remotes/origin/scarthgap
   $ git -C /home/claude/yocto_build/poky log -1 --oneline
   69ae79b build-appliance-image: Update to scarthgap head revision
   ```

   릴리스 **5.0 LTS "scarthgap"**이다. 같은 저장소 안의
   `bitbake/lib/bb/__init__.py`에는 `__version__ = "2.8.1"`이 적혀 있다. 이는 9부가 쓴
   `BB_VERSION 2.18.0`과는 번호 체계 자체가 다른 별개 수치다. 같은 저장소의
   `meta/conf/bitbake.conf` 한 파일에서만 실제로 341개의 변수 대입문을 확인했다.
   `grep -cE`로 직접 셌다. 이 부록에서 **"bitbake.conf 기본값"**이라고만 표시하고 장·절
   인용이 없는 값은 전부 이 5.0 LTS 체크아웃에서 그레핑한 것이다.

두 릴리스는 9개월 정도 차이가 나는 서로 다른 버전이다. 하지만 이 부록에서 다루는 변수의
**동작 방식**은 두 버전에서 동일하다(실제로 대조해 확인했다). 다만 몇몇 기본값의
정확한 문자열(`EXTRA_IMAGE_FEATURES`의 세부 항목 이름 등)은 릴리스마다 바뀔 수 있다.
그래서 "9부 실측"과 "bitbake.conf 기본값"이라는 출처 표시를 항상
구분해서 읽어야 한다.

### 이 부록에 없는 것

- 라이선스 **텍스트 자체**(MIT·GPL-2.0 전문이 무슨 뜻인지)는 다루지 않는다. 그건 부록I의 몫이다. 이 부록은 `LICENSE`·`LIC_FILES_CHKSUM`·`INCOMPATIBLE_LICENSE` 같은 **BitBake 변수의 문법과 동작**만 다룬다.
- ARM 어셈블리·레지스터·GCC 지시어는 부록A~D의 몫이다.
- 9부가 실제로 다루지 않은 변수(`BBMASK`, `SKIP_RECIPE`, `LICENSE_FLAGS` 등)도 실전에서 자주 쓰여서 이 부록에 포함했다. 그런 항목은 출처를 "bitbake.conf 기본값 직접 확인, 9부 본문에서는 다루지 않음"이라고 정직하게 표시했다.

---

## 1. 레시피 메타데이터

레시피 맨 위에 놓이는, "이 레시피가 무엇인가"를 설명하는 변수들이다. 96.3절
`helloworld_1.0.bb`와 104.1~104.3절(라이선스)에서 실제 예를 이미 여러 번 봤다.

### `SUMMARY`

- **역할**: 레시피(또는 패키지) 한 줄 설명. `bitbake-layers show-recipes`, 패키지 관리자의 검색 결과 등에 그대로 노출된다.
- **bitbake.conf 기본값**: `SUMMARY ?= "${PN} version ${PV}-${PR}"` — 사람이 안 적으면 "이름 version 버전-리비전" 형태로 자동 채워진다.
- **9부 실측 예** (`code/ch96/meta-mybook/recipes-example/helloworld/helloworld_1.0.bb`):

  ```
  SUMMARY = "96장 실습용 최소 HelloWorld 프로그램"
  ```

- **참고**: 96.3절.

### `DESCRIPTION`

- **역할**: `SUMMARY`보다 긴 설명. 여러 줄에 걸쳐 쓰는 경우가 많다.
- **bitbake.conf 기본값**: `DESCRIPTION ?= "${SUMMARY}."` — 안 적으면 `SUMMARY` 뒤에 마침표만 붙는다.
- **9부 실측 예**: 같은 `helloworld_1.0.bb`.

  ```
  DESCRIPTION = "SRC_URI의 file:// 페처와 do_compile/do_install만으로 이루어진 \
  가장 작은 BitBake 레시피. 96장 전체의 살아있는 예제로 쓴다."
  ```

- **참고**: 96.3절.

### `HOMEPAGE`

- **역할**: 업스트림 프로젝트 홈페이지 URL. 실행에는 영향을 주지 않는 순수한 메타데이터다.
- **bitbake.conf 기본값**: `HOMEPAGE = ""`(빈 문자열).
- **9부 실측 예**: `helloworld_1.0.bb`의 `HOMEPAGE = "https://example.invalid/helloworld"` (책 자체가 "가짜 도메인"임을 `.invalid`로 명시했다). 실제 오픈소스 사례는 100.4절 `cjson_1.7.18.bb`의 `HOMEPAGE = "https://github.com/DaveGamble/cJSON"`.
- **참고**: 96.3절, 100.4절.

### `LICENSE`

- **역할**: 이 레시피(또는 서브패키지)에 적용되는 라이선스 이름. SPDX 식별자에 가까운 문자열을 쓴다(정확한 텍스트 매칭 규칙은 104.1절·부록I).
- **bitbake.conf 기본값**: `LICENSE ??= "INVALID"` — 사람이 반드시 채워야 한다는 뜻의 "고의로 잘못된" 기본값이다.
- **문법**: 104.3절에서 실제 `license.manifest`로 확인한 세 기호.

  | 기호 | 뜻 | 실제 사례 |
  |---|---|---|
  | `&` | 전부 지켜야 함 | `GPL-2.0-only & bzip2-1.0.6`(busybox) |
  | `\|` | 하나만 골라도 됨 | OE-Core 전반에 흔함 |
  | `WITH` | 예외 조항 붙음 | `GPL-2.0 WITH Linux-syscall-note`(리눅스 커널) |

- **9부 실측 예**: `helloworld_1.0.bb`의 `LICENSE = "MIT"`, 커널 레시피 (`code/ch101/101.3_linux_custom/linux-custom_6.18.bb`)의 `LICENSE = "GPL-2.0-only"`.
- **참고**: 96.2절, 104.1절, 104.3절. 라이선스 이름 자체의 의미는 부록I.

### `LIC_FILES_CHKSUM`

- **역할**: `LICENSE`에 적은 라이선스 전문이 실제로 어느 파일의 어느 위치에 있고 그 내용의 체크섬(md5)이 무엇인지 못박는다. 업스트림이 라이선스 문구를 몰래 바꾸면 빌드가 실패해서 알아챌 수 있다.
- **9부 실측 예** — 파일 전체를 가리키는 경우(`helloworld_1.0.bb`):

  ```
  LIC_FILES_CHKSUM = "file://COPYING;md5=319b845ba478525e766b6fa827c9b1a9"
  ```

  - 파일의 특정 줄 구간만 가리키는 경우(실제 OE-Core `zlib_1.3.2.bb`):

  ```
  LIC_FILES_CHKSUM = "file://zlib.h;beginline=6;endline=23;md5=5377232268e952e9ef63bc555f7aa6c0"
  ```

  - 공용 라이선스 전문을 가리키는 경우(`code/ch96/meta-mybook/.../hellogit_1.0.bb`):

  ```
  LIC_FILES_CHKSUM = "file://${COMMON_LICENSE_DIR}/MIT;md5=0835ade698e0bcf8506ecda2f7b4f302"
  ```

- **틀리기 쉬운 곳**: md5가 실제 파일 내용과 하나라도 다르면 `do_fetch` 단계에서 바로 실패한다. 96.2절 실습에서 이 불일치를 실제로 재현했다 (`code/ch96/11_license_checksum_mismatch.log`).
- **참고**: 96.2절, 104.3절.

### `SECTION`

- **역할**: 패키지 분류 카테고리(rpm/ipk 메타데이터의 `Section` 필드와 대응). 100.1절의 "레시피 카테고리"(`recipes-core`, `recipes-bsp` 등 디렉터리 이름)와는 다른 개념이다. `SECTION`은 빌드된 **패키지**에 붙는 메타데이터이고, `recipes-*` 디렉터리 이름은 순전히 사람이 찾기 쉽도록 만든 관례일 뿐 BitBake 문법에는 아무 의미가 없다(100.1절에서 실측으로 확인).
- **bitbake.conf 기본값**: `SECTION = "base"`. 서브패키지별로는 세분화되어 있다(`SECTION:${PN}-doc = "doc"`, `SECTION:${PN}-dev = "devel"` 등).
- **참고**: 100.1절(레시피 카테고리 디렉터리 구조와 혼동하지 않도록 정리).

---

## 2. 소스·의존성·버전 변수

96장(BitBake2) 전체가 사실상 이 카테고리 하나를 다룬 장이다.
특히 96.1절(SRC_URI)·96.4절(DEPENDS/RDEPENDS)·96.5절(PREFERRED_VERSION)을
꼭 참고한다.

### `SRC_URI`

- **역할**: 소스를 어디서, 어떤 방법(페처)으로 가져올지 지정하는 URL 목록 (공백으로 구분).
- **bitbake.conf 기본값**: `SRC_URI = ""`(빈 목록).
- **주요 페처**(96.1절 표):

  | 스킴 | 뜻 | 비고 |
  |---|---|---|
  | `file://` | 같은 레이어 안의 로컬 파일 | `DL_DIR`에 흔적을 남기지 않는다(96.1절 실측) |
  | `http://`, `https://` | 원격 tarball 등 | `SRC_URI[sha256sum]`로 체크섬을 반드시 지정 |
  | `git://` | git 저장소 | `protocol=`, `branch=`와 `SRCREV`를 함께 씀 |

- **9부 실측 예** — `file://` 두 개(`helloworld_1.0.bb`):

  ```
  SRC_URI = "file://helloworld.c \
             file://COPYING"
  ```

  - `http://`(실제 OE-Core `zlib_1.3.2.bb`):

  ```
  SRC_URI = "https://zlib.net/${BP}.tar.gz \
             file://run-ptest \
             "
  SRC_URI[sha256sum] = "bb329a0a2cd0274d05519d61c667c062e06990d72e125ee2dfa8de64f0119d16"
  ```

  - `git://`(`code/ch96/.../hellogit_1.0.bb`, 로컬 저장소를 `protocol=file`로 가리킴):

  ```
  SRC_URI = "git:///home/.../code/ch96/hellogit-upstream;protocol=file;branch=main"
  SRCREV = "7c409a8bb938796b17c35cf154728e4175724424"
  ```

  - 실제 인터넷 저장소를 쓰는 오픈소스 사례(`efibootmgr_18.bb`):

  ```
  SRC_URI = "git://github.com/rhinstaller/efibootmgr.git;protocol=https;branch=main"
  ```

- **틀리기 쉬운 곳**: GitHub의 자동 생성 tarball(`archive/refs/tags/...`)을 `SRC_URI`에 직접 쓰면 QA 태스크가 막는다. 100.4절 cJSON 레시피 실습에서 실제로 `[src-uri-bad]` 에러를 재현했다. `git://` 페처 + `SRCREV`로 바꿔야 QA를 통과한다.
- **참고**: 96.1절, 100.4절.

### `SRCREV`

- **역할**: `git://` 페처가 정확히 어느 커밋을 받을지 고정하는 값. 92.2절 Buildroot의 `TREE_VERSION`이 하던 역할을, git 소스에서는 커밋 해시로 대신한다.
- **9부 실측 예**: 위 `hellogit_1.0.bb`의 `SRCREV = "7c409a8bb..."`. 96.1절 실습에서 이 해시가 실제 `git log`와 일치함을 확인했다. 커널 레시피 (`linux-custom_6.18.bb`)는 `SRCREV = "9eb7db1359675f27707b030ba228f381c10cd53e"`이고, 이 값이 `linux-yocto_6.18.bb`와 **완전히 동일**한 커밋임을 101.3절에서 확인했다.
- **틀리기 쉬운 곳**: `SRCREV = "AUTOREV"`로 바꾸면 빌드마다 브랜치 최신 커밋을 그때그때 받아온다. 92.1절의 "반복 가능성" 원칙이 깨진다(96.1절 연습문제 3번).
- **참고**: 96.1절, 96.4절, 100절, 101.1절, 101.3절.

### `PV`·`PR`·`PE`(버전 3종)

- **역할**:
  - `PV`(Package Version): 레시피 파일 이름의 `_` 뒤 부분.
  - `PR`(Package Revision): 같은 `PV`에서 레시피 내용만 바뀌었을 때 올리는 값.
  - `PE`(Package Epoch): 버전 비교 규칙이 꼬였을 때 강제로 우선순위를 매기는 값.
- **bitbake.conf 기본값**:

  ```
  PV = "${@bb.parse.vars_from_file(d.getVar('FILE', False),d)[1] or '1.0'}"
  PR = "r0"
  PE = ""(빈 문자열, 0으로 취급)
  ```

- **비교 순서**: `PE` → `PV` → `PR` 순으로 비교해서 가장 높은 값을 자동 선택한다.
- **9부 실측 예**(`bitbake -e helloworld`):

  ```
  PE=""
  PN="helloworld"
  PR="r0"
  PV="1.0"
  ```

- **참고**: 96.5절.

### `PREFERRED_VERSION_<PN>`

- **역할**: 같은 이름의 레시피가 여러 버전 존재할 때, 자동 선택(최고 버전)을 사람이 강제로 오버라이드하는 변수.
- **9부 실측 예** — `local.conf`에 한 줄 추가:

  ```
  PREFERRED_VERSION_helloworld = "1.0"
  ```

  추가 전에는 `bitbake-getvar -r helloworld PV`가 `"2.0"`을 돌려줬다. 두 버전 중
  더 높은 쪽이 자동 선택된 값이다. 추가 후에는 `"1.0"`으로 강제됐다. 이 차이를 96.5절에서
  실측으로 대조했다. 실제 `meta-poky/conf/distro/poky.conf`의 예:

  ```
  PREFERRED_VERSION_linux-yocto ?= "6.18%"
  ```

  `%`는 "6.18로 시작하는 것 중 가장 높은 버전"이라는 와일드카드다.
- **참고**: 96.5절.

### `DEPENDS`

- **역할**: 빌드 시점(주방) 의존성. 이 레시피의 `do_compile`이 실행되기 전에 나열한 레시피의 `do_populate_sysroot`가 먼저 끝나야 한다.
- **bitbake.conf 기본값**: `DEPENDS = ""`(빈 목록).
- **9부 실측 예** — `hellozip_1.0.bb`에서 일부러 `DEPENDS = "zlib"`을 빼고 빌드했더니 실제로 이렇게 실패했다(96.4절):

  ```
  ERROR: hellozip-1.0-r0 do_compile: ...
  | hellozip.c:10:10: fatal error: zlib.h: No such file or directory
  ```

  되돌리면(`DEPENDS = "zlib"`) 성공한다. `bitbake -e hellozip`으로 실제 최종값을
  확인하면 사람이 안 적은 것까지 자동으로 딸려 있다.

  ```
  DEPENDS="gcc-cross-aarch64 virtual/compilerlibs virtual/libc zlib"
  ```

- **참고**: 96.4절.

### `RDEPENDS:${PN}`

- **역할**: 실행 시점(식탁) 의존성. 이 패키지가 타깃 위에서 동작하려면 런타임에 이미 설치되어 있어야 하는 다른 패키지.
- **9부 실측 예**: `hellozip_1.0.bb` 어디에도 `RDEPENDS`를 안 적었지만, `do_package` 태스크가 `readelf`로 바이너리를 스캔해서 자동으로 채운다(96.4절).

  ```
  $ oe-pkgdata-util read-value RDEPENDS hellozip
  glibc (>= 2.43+git0+1c9988e525) zlib (>= 1.3.2)
  ```

- **틀리기 쉬운 곳**: `RDEPENDS`를 사람이 직접 적어야 하는 경우는 "동적 링크로는 안 잡히는 의존성"(셸 스크립트가 다른 프로그램을 `exec`로 호출하는 경우 등)뿐이다. 실제 동적 링크가 있는 경우 대부분은 자동으로 해결된다. 습관적으로 전부 적으면 오히려 중복이 된다(96.4절 "틀리기 쉬운 곳").
- **참고**: 96.4절, 92·97·98·99·100·101·103장에서도 반복 등장.

### `RRECOMMENDS`

- **역할**: `RDEPENDS`와 비슷하지만 "없어도 설치는 되지만 있으면 더 낫다"는 약한 실행 시점 권장 의존성. 없다고 빌드나 설치가 실패하지 않는다.
- **bitbake.conf 기본값**: `RRECOMMENDS:${PN}-staticdev = "${PN}-dev (= ${EXTENDPKGV})"`처럼 서브패키지 단위 기본값이 이미 정의되어 있다.
- **실제 BSP 사례**(`code/ch102/08_raspberrypi4-64.conf`, `MACHINE_EXTRA_RRECOMMENDS`는 머신 conf 전용 변형이다):

  ```
  MACHINE_EXTRA_RRECOMMENDS += "\
      linux-firmware-rpidistro-bcm43455 \
      bluez-firmware-rpidistro-bcm4345c0-hcd \
  "
  ```

- **정직한 표시**: `RRECOMMENDS` 자체를 레시피에서 직접 쓰는 예는 9부 본문에서 깊게 다루지 않았다. `MACHINE_EXTRA_RRECOMMENDS`(102장 라즈베리 파이 BSP)로 같은 메커니즘을 실측했을 뿐이다. `RDEPENDS`와 짝을 이루는 변수라 이 부록에는 포함했다.

### `PROVIDES`·`PREFERRED_PROVIDER_virtual/<이름>`

- **역할**: `PROVIDES`는 이 레시피가 "무엇을 제공하는가"를 선언한다(기본값은 자기 자신). `virtual/이름` 형태로 "이 역할을 하는 여러 구현 중 하나"임을 선언할 수 있다. `PREFERRED_PROVIDER_virtual/이름`은 그중 실제로 어느 레시피를 쓸지 확정한다.
- **9부 실측 예**: 실제 OE-Core `gettext_1.0.bb`의 `PROVIDES = "virtual/libintl virtual/gettext"`, `kernel.bbclass`의 `PROVIDES += "virtual/kernel"`(96.4절). 실제 머신 설정(`qemu.inc`)의 확정:

  ```
  PREFERRED_PROVIDER_virtual/kernel ??= "linux-yocto"
  PREFERRED_PROVIDER_virtual/bootloader ?= "u-boot"
  ```

  - `PREFERRED_PROVIDER_udev`는 고정값이 아니라 조건문이다(실제
  `default-providers.inc`, 98.5·99.4절):

  ```
  PREFERRED_PROVIDER_udev ?= "${@bb.utils.contains('DISTRO_FEATURES','systemd','systemd','eudev',d)}"
  ```

  `DISTRO_FEATURES`에 `systemd`가 있는 `nodistro` 기본 상태에서는
  `PREFERRED_PROVIDER_udev="systemd"`다. `INIT_MANAGER`를 `sysvinit`으로 바꾼
  `poky`/`badak` distro에서는 `"eudev"`로 실제로 뒤집히는 것을 99.4절에서
  `bitbake-getvar`로 확인했다.
- **참고**: 96.4절, 98.5절, 99.4절, 102장(BSP에서 머신마다 다른 `virtual/kernel` 구현을 꽂는 용도로 재등장).

### `BBCLASSEXTEND`

- **역할**: 같은 `.bb` 파일 하나로 "타깃용"과 "네이티브용"(또는 nativesdk용) 레시피를 동시에 만들어낸다.
- **9부 실측 예** (`helloworld_1.0.bb`):

  ```
  BBCLASSEXTEND = "native"
  ```

  이 한 줄로 `helloworld`(타깃, aarch64) 외에 `helloworld-native`(호스트 x86_64)가
  자동으로 생긴다. 96.6절에서 `code/ch96/10_bbclassextend_native_proof.log`로
  실측했다.
- **참고**: 96.6절.

### `S`·`B`·`D`·`WORKDIR`·`UNPACKDIR`(디렉터리 5인방)

- **역할**:
  - `WORKDIR`: 이 레시피의 작업 전체가 벌어지는 최상위 디렉터리.
  - `UNPACKDIR`: `SRC_URI`로 받은 소스가 실제로 풀리는 자리(`WORKDIR` 바로 밑).
  - `S`(Source): 이 레시피의 "소스 디렉터리"로 취급되는 자리. 보통 `UNPACKDIR` 아래 특정 하위 디렉터리를 가리킨다.
  - `B`(Build): 빌드가 실제로 일어나는 디렉터리. out-of-tree 빌드가 아니면 기본값은 `S`와 같다.
  - `D`(Destination): `do_install`이 파일을 설치하는 "가짜 설치 루트"(패키징 전 스테이징 디렉터리).
- **bitbake.conf 기본값**:

  ```
  WORKDIR = "${BASE_WORKDIR}/${MULTIMACH_TARGET_SYS}/${PN}/${PV}"
  D = "${WORKDIR}/image"
  S = "${WORKDIR}/${BP}"
  B = "${S}"
  ```

- **9부에서 실제로 부딪힌 함정 두 가지** (96.1·96.3절):
  1. `S = "${WORKDIR}"`로 쓰면 최신 OE-Core에서 파싱 단계부터 막힌다.

     ```
     ERROR: Using S = ${WORKDIR} is no longer supported
     ```

     - `insane.bbclass`가 이 대입 자체를 금지한다. `file://`만 쓰는 레시피는
     `S = "${UNPACKDIR}"`가 정답이다(`helloworld_1.0.bb` 실제 값).
  2. git 소스에 옛 관용구 `S = "${WORKDIR}/git"`(또는 `${UNPACKDIR}/git`)을 쓰면
     이제 오히려 에러가 난다.

     ```
     ERROR: Recipes that set S = "${WORKDIR}/git" or S = "${UNPACKDIR}/git"
     should remove that assignment, as S set by bitbake.conf in oe-core now works.
     ```

     최신 기본값 `S = "${UNPACKDIR}/${BP}"`가 git 소스에도 이미 맞아떨어진다.
     그냥 지우면 해결된다. `hellogit_1.0.bb`에서 실제로 이렇게 고쳤다.
- **참고**: 96.1절, 96.3절, 96.7절(기본값 표), 100·101·102장에서도 반복 등장.

---

## 3. 패키징 변수

패키징과 FILES·PACKAGES를 다루는 100.3절이 이 카테고리의 본진이다.

### `PACKAGES`

- **역할**: 레시피가 최종적으로 만들어낼 패키지 이름의 **순서 있는** 목록. 나열된 순서대로 파일을 먼저 가져간다.
- **bitbake.conf 기본값**:

  ```
  PACKAGES = "${PN}-src ${PN}-dbg ${PN}-staticdev ${PN}-dev ${PN}-doc ${PN}-locale ${PACKAGE_BEFORE_PN} ${PN}"
  ```

- **9부 실측 예** — 자동 분할(cJSON, 100.3·100.4절):

  ```
  $ bitbake -e cjson | grep "^PACKAGES="
  PACKAGES="cjson-src cjson-dbg cjson-staticdev cjson-dev cjson-doc cjson-locale  cjson"
  ```

  실제로 만들어진 rpm은 5종뿐이었다. `cjson-doc`·`cjson-locale`은 담을 파일이
  없어서 조용히 생략됐다. 빈 패키지는 만들지 않는다는 규칙도 이렇게 실측으로 확인했다.
- **수동 분할 예**(`hellomake_1.0.bb`, 100.3절):

  ```
  PACKAGES:prepend = "${PN}-notes "
  FILES:${PN}-notes = "${datadir}/hellomake-notes"
  ```

  `PACKAGES:prepend`로 새 패키지를 **목록 맨 앞**에 끼워 넣어야 한다. 그래야 뒤에 나열된
  본체(`${PN}`)가 그 파일을 먼저 채가지 않는다. `PACKAGES:append`(또는 `+=`)로
  맨 뒤에 붙이면 반대 문제가 생긴다. 본체가 먼저 채가서 새 패키지가 비어버릴 수
  있다는 것도 100.3절 연습문제에서 확인했다.
- **참고**: 100.3절.

### `FILES:<패키지이름>`

- **역할**: 그 패키지가 담을 파일(또는 디렉터리) 경로 목록. 콜론(`:`) 오버라이드 문법(95.5절)을 쓴다.
- **bitbake.conf 기본값**(발췌):

  ```
  FILES:${PN} = "${bindir}/* ${sbindir}/* ${libexecdir}/* ${libdir}/lib*${SOLIBS} ..."
  FILES:${PN}-dev = "${includedir} ${FILES_SOLIBSDEV} ${libdir}/*.la ..."
  FILES:${PN}-dbg = "/usr/lib/debug /usr/lib/debug-static /usr/src/debug"
  FILES:${PN}-doc = "${docdir} ${mandir} ${infodir} ${datadir}/gtk-doc ..."
  ```

- **9부 실측 예** — cJSON에서 `.so.1`(런타임에 실제 로드)은 본체로 분류됐다. 확장자 없는 `.so`(컴파일 시점 심볼릭 링크)와 헤더·cmake 설정·pkgconfig는 `-dev`로 **자동 분류**됐다(100.3절, `oe-pkgdata-util list-pkg-files`로 실제 확인). systemd 유닛 파일처럼 표준 경로 밖의 파일은 `+=`로 직접 추가해야 한다(`code/ch100/.../mybook-greeter_1.0.bb`):

  ```
  FILES:${PN} += "${systemd_unitdir}/system/mybook-greeter.service"
  ```

- **참고**: 100.3절.

### `ALLOW_EMPTY:<패키지이름>`

- **역할**: `FILES`에 해당하는 파일이 하나도 없어도 그 패키지를 강제로 만들게 한다. 기본 규칙("빈 패키지는 안 만든다", 100.3절)의 예외를 여는 스위치다.
- **bitbake.conf 기본값**: `ALLOW_EMPTY:${PN}-dev = "1"`, `ALLOW_EMPTY:${PN}-dbg = "1"`다. `-dev`·`-dbg`는 비어 있어도 항상 만들어지도록 이미 예외 처리되어 있다.
- **정직한 표시**: 9부 본문은 이 변수를 직접 설정하는 실습은 하지 않았다. 대신 100.3절에서 `cjson-doc`·`cjson-locale`이 **`ALLOW_EMPTY`가 없어서 실제로 생략된 사례**를 실측했다. 같은 규칙의 반대쪽 증거다.

### `PACKAGE_ARCH`

- **역할**: 이 패키지가 어느 아키텍처 전용인지 나타내는 이름표. sstate·패키지 피드를 여러 비슷한 머신끼리 공유할 수 있는지 결정한다.
- **bitbake.conf 기본값**: `PACKAGE_ARCH ??= "${TUNE_PKGARCH}"`.
- **참고**: 94.3절, 98장, 102.5절(`PACKAGE_EXTRA_ARCHS`와 함께).

### `SYSTEMD_SERVICE:${PN}`·`SYSTEMD_AUTO_ENABLE:${PN}`

- **역할**: `inherit systemd`한 레시피가 설치하는 유닛 파일 이름과, 부팅 시 자동 활성화 여부.
- **9부 실측 예**(`code/ch100/.../mybook-greeter_1.0.bb`):

  ```
  inherit systemd
  SYSTEMD_SERVICE:${PN} = "mybook-greeter.service"
  SYSTEMD_AUTO_ENABLE:${PN} = "enable"
  ```

  이 책의 배포판(poky, `INIT_MANAGER=sysvinit`)은 systemd를 안 쓴다.
  그래서 이 레시피는 "유닛 파일을 설치하는 것까지만" 보여준다. 실제로는 활성화되지
  않는다는 것을 100.4절에서 정직하게 확인했다.
- **참고**: 100.4절, 98.5절(`INIT_MANAGER`와의 관계).

---

## 4. 빌드 동작 변수

95장(BitBake1)이 문법과 태스크 구조를, 100장이 실제 빌드 클래스 사용법을 다뤘다.

### `EXTRA_OECONF`·`EXTRA_OECMAKE`·`EXTRA_OEMAKE`

- **역할**: 각각 `autotools`·`cmake`·`make` 계열 클래스가 실제 빌드 명령 (`./configure`, `cmake`, `make`)에 그대로 넘겨주는 추가 인자.
- **bitbake.conf 기본값**: `EXTRA_OECONF = ""`, `EXTRA_OEMAKE = ""`(둘 다 빈 문자열). `EXTRA_OEMAKE`는 병렬 빌드 옵션도 자동으로 앞에 붙는다.

  ```
  EXTRA_OEMAKE:prepend:task-compile = "${PARALLEL_MAKE} "
  EXTRA_OEMAKE:prepend:task-install = "${PARALLEL_MAKEINST} "
  ```

- **9부 실측 예**(cJSON, 100.4절) — CMake 최소 버전 요구 문제를 이 변수로 우회했다.

  ```
  EXTRA_OECMAKE = "-DENABLE_CJSON_UTILS=On -DBUILD_SHARED_AND_STATIC_LIBS=On \
                    -DCMAKE_POLICY_VERSION_MINIMUM=3.5"
  ```

- **참고**: 100.4절.

### `PARALLEL_MAKE`·`PARALLEL_MAKEINST`·`BB_NUMBER_THREADS`

- **역할**: `PARALLEL_MAKE`는 `make -j N`처럼 컴파일 병렬도, `BB_NUMBER_THREADS`는 BitBake 자체가 태스크를 동시에 몇 개 실행할지 결정한다.
- **bitbake.conf 기본값**: `BB_NUMBER_THREADS ?= "${@oe.utils.cpu_count()}"`, `PARALLEL_MAKE ?= "-j ${@oe.utils.cpu_count()}"`(둘 다 CPU 코어 수 자동 감지).
- **9부 실측 예**(`code/ch93/local.conf`, 이 책이 9부 전체에서 실제로 쓴 설정):

  ```
  BB_NUMBER_THREADS = "16"
  PARALLEL_MAKE = "-j 16"
  ```

- **참고**: 93장(빌드 설정), 95장(변수 문법의 실사용 예).

### `do_configure`·`do_compile`·`do_install`과 변수의 관계

- **개념**: 이 세 태스크는 변수가 아니라 **함수(태스크)**다. 하지만 위 `EXTRA_OE*` 변수들이 이 태스크들 안에서 실제로 소비된다는 점에서 함께 묶어 정리한다. `do_install`이 파일을 놓는 자리가 `D`(위 3장 참고)다.
- **9부 실측 예**(`helloworld_1.0.bb`):

  ```
  do_compile() {
      ${CC} ${CFLAGS} ${LDFLAGS} helloworld.c -o helloworld
  }
  do_install() {
      install -d ${D}${bindir}
      install -m 0755 helloworld ${D}${bindir}/helloworld
  }
  ```

- **참고**: 95.7절(클래스와 inherit이 이 태스크들의 기본 구현을 제공하는 원리), 100.2절(새 레시피를 쓰는 절차 안에서 이 태스크들을 어떻게 채우는지).

### 변수 대입 연산자 8종(참고용 요약)

이 자체는 카테고리 하나의 "변수"가 아니라 **모든 변수에 적용되는 문법**이다.
실제로 8종을 한 파일에 넣고 돌려서 확인한 표만 95.4절에서 옮겨 왔다.

| 연산자 | 뜻 | 95.4절 실측 결과 |
|---|---|---|
| `=` | 즉시 덮어쓰기(뒤에 쓴 값이 이김) | `VAR_EQ = 'second'` |
| `?=` | 값이 이미 있으면 무시(그 줄 파싱 즉시 판정) | `VAR_QEQ = 'default-a'` |
| `??=` | 더 약한 기본값(**나중에 쓴 것이 이김** — 직관과 반대) | `VAR_QQEQ = 'weakest-2'` |
| `:=` | 대입되는 순간의 값을 즉시 고정(지연 평가 안 함) | `IMMEDIATE_MSG = 'hello, openembedded'` |
| `+=` | 뒤에 공백 두고 이어붙임 | `LIST_A = 'b c d'` |
| `=+` | 앞에 공백 두고 이어붙임 | `LIST_B = 'a b c'` |
| `.=` | 공백 없이 뒤에 이어붙임 | `TIGHT_A = 'foobar'` |
| `:append`/`:prepend`/`:remove` | 콜론 문법(`:remove`는 토큰 단위 제거) | `NEWSTYLE = 'a b  d'`(공백 2칸 남음) |

값 뒤에 같은 줄로 `#` 주석을 달면 파싱 에러가 난다는 함정도 95.4절에서 실제로
재현했다. **참고**: 95.4절.

---

## 5. 머신·BSP 변수

102장(BSP 보드지원패키지) 전체가 이 카테고리의 본진이다.

### `MACHINE`

- **역할**: 빌드 대상 하드웨어(또는 QEMU 에뮬레이션 타깃)를 결정하는 최상위 변수. `conf/machine/<MACHINE>.conf` 파일 하나로 연결된다.
- **9부 실측 예**: 93장 전체가 `MACHINE = "qemuarm64"`로 빌드했다. 102.7절은 실제 라즈베리 파이 4로 `MACHINE = "raspberrypi4-64"`를 썼다.
- **참고**: 93장, 102장 전체.

### `TUNE_FEATURES`·`TUNE_CCARGS`·`DEFAULTTUNE`

- **역할**: `TUNE_FEATURES`는 이 CPU의 "특징 이름표" 목록(예: `aarch64 crc cortexa57`). `require` 사슬을 따라 내려가며 조건에 맞는 컴파일러 플래그를 `TUNE_CCARGS`에 계속 덧붙인다(`.=` 연산자). `DEFAULTTUNE`이 이 사슬의 시작점을 고른다.
- **bitbake.conf 기본값**: `TUNE_FEATURES ??= "${TUNE_FEATURES:tune-${DEFAULTTUNE}}"`.
- **9부 실측 예** — qemuarm64 최종 조립 결과(102.5절):

  ```
  $ bitbake -e core-image-minimal | grep "^TUNE_CCARGS="
  TUNE_CCARGS="  -march=armv8-a -mbranch-protection=standard -mcpu=cortex-a57"
  ```

  - 라즈베리 파이 4(`code/ch102/08_raspberrypi4-64.conf`):

  ```
  DEFAULTTUNE = "cortexa72-nocrypto"
  require conf/machine/include/arm/armv8a/tune-cortexa72.inc
  ```

  같은 Cortex-A72라도 BCM2711 SoC는 암호화 확장이 없다. 그래서 `-nocrypto` 변형을
  명시적으로 썼다는 것을 102.5절에서 확인했다.
- **틀리기 쉬운 곳**: 실제 하드웨어가 지원하지 않는 확장으로 `DEFAULTTUNE`을 잘못 설정할 수 있다. 그러면 컴파일은 성공하지만 런타임에 "Illegal instruction"으로 크래시한다. BitBake가 검증해주지 않는 영역이다.
- **참고**: 102.3절, 102.5절.

### `SERIAL_CONSOLES`

- **역할**: 이미지가 부팅 후 로그인 콘솔로 여는 시리얼 포트와 속도 목록.
- **bitbake.conf 기본값**: `SERIAL_CONSOLES ??= ""`.
- **9부 실측 예**: `qemuarm64.conf`의 `SERIAL_CONSOLES ?= "115200;ttyAMA0 115200;hvc0"`, 라즈베리 파이 4(`code/ch102/08_raspberrypi4-64.conf`)의 `SERIAL_CONSOLES ?= "115200;ttyS0"`.
- **참고**: 102장.

### `MACHINE_FEATURES`

- **역할**: 이 머신이 실제로 갖춘 하드웨어 기능 목록(`DISTRO_FEATURES`의 머신 버전). BSP 레벨에서 "이 보드는 PCI가 있다"처럼 선언한다.
- **bitbake.conf 기본값**: `MACHINE_FEATURES ?= ""`.
- **9부 실측 예**(`code/ch102/08_raspberrypi4-64.conf`):

  ```
  MACHINE_FEATURES += "pci"
  ```

- **참고**: 102장.

### `COMPATIBLE_MACHINE`

- **역할**: 이 레시피가 빌드를 허용하는 머신 이름을 정규식으로 제한한다. 안 맞는 `MACHINE`이면 레시피 자체가 스킵된다.
- **9부 실측 예**(`code/ch101/101.3_linux_custom/linux-custom_6.18.bb`):

  ```
  COMPATIBLE_MACHINE = "qemuarm64"
  ```

- **참고**: 101.3절.

### `KERNEL_DEFCONFIG`·`KBUILD_DEFCONFIG`·`KBUILD_DEFCONFIG_KMACHINE`

- **역할**: 커널의 `defconfig`(기본값과 다른 설정만 압축해 담은 파일)를 지정한다. `linux-yocto`처럼 `.scc`/`.cfg` 조각을 조립하는 방식과 달리, 단일 `defconfig` 파일 하나로 설정을 통째로 고정하는 커스텀 커널 레시피에 쓴다.
- **`kernel-yocto.bbclass`의 실제 동작**(`meta/classes-recipe/kernel-yocto.bbclass`): `KBUILD_DEFCONFIG`가 설정되어 있으면 커널 소스 트리의 `arch/${ARCH}/configs/${KBUILD_DEFCONFIG}`를 `.config`로 복사한다.
- **9부 실측 예**(`code/ch101/101.3_linux_custom/linux-custom_6.18.bb`) — `.scc` 조립을 아예 끄고 `file://defconfig` 하나만 쓰는 방식:

  ```
  SRC_URI = "git://git.yoctoproject.org/linux-yocto.git;name=machine;branch=v6.18/standard/base;protocol=https \
             file://defconfig"
  KBUILD_DEFCONFIG_KMACHINE = ""
  ```

  `linux-yocto`가 쓰는 조각 조립 방식과의 대조는 101.1·101.3절 실습에서
  직접 확인했다.
- **참고**: 101.1절, 101.3절.

---

## 6. 배포판·이미지 변수

99장(커스텀 배포판 만들기)이 이 카테고리의 본진이다.

### `DISTRO`

- **역할**: 배포판(distro) 정책 설정 파일(`conf/distro/<DISTRO>.conf`)을 선택한다.
- **bitbake.conf 기본값**: `DISTRO ??= "nodistro"`.
- **9부 실측 예**: `bitbake-getvar DISTRO` → `"nodistro"`(정책 없는 베이스) 또는 `"poky"`(93장 빌드 로그의 `DISTRO = "poky"`).
- **참고**: 99.4절.

### `DISTRO_FEATURES`

- **역할**: 이 배포판이 우선하는 소프트웨어 기능의 "정책 힌트" 목록. 특정 기능의 존재 자체를 금지하는 스위치가 **아니다** — `PREFERRED_PROVIDER_udev` 조건문처럼 "누가 그 역할을 맡을지"를 바꾸는 힌트일 뿐이라는 점을 99.4절이 강조한다.
- **bitbake.conf 기본값**: `DISTRO_FEATURES ?= ""`.
- **9부 실측 예** — `nodistro` 베이스의 실제 값(`bitbake-getvar DISTRO_FEATURES`):

  ```
  DISTRO_FEATURES=" systemd usrmerge acl alsa bluetooth debuginfod ext2 ipv4 \
      ipv6 wifi xattr nfs zeroconf pci 3g nfc x11 vfat seccomp pulseaudio \
      gobject-introspection-data ldconfig opengl ptest multiarch wayland vulkan"
  ```

  `poky.conf`는 여기에 `DISTRO_FEATURES:append = " sysvinit"`을 얹는다. 그리고
  `INIT_MANAGER`를 `sysvinit`으로 못박아 `PREFERRED_PROVIDER_udev`의 결과를
  `"systemd"`에서 `"eudev"`로 뒤집는다(99.4절 실측).
- **참고**: 99.4절, 96.4절(`PREFERRED_PROVIDER_udev` 조건문).

### `INIT_MANAGER`

- **역할**: 이 배포판이 쓸 초기화 관리자(`systemd` 또는 `sysvinit`)를 결정한다.
- **oe-core 기본값**(`defaultsetup.conf`, 99.4절에서 실제로 그레핑):

  ```
  INIT_MANAGER ??= "systemd"
  ```

- **9부 실측 예**: `poky.conf`와 이 책의 `badak.conf`(99.7절)는 둘 다 `INIT_MANAGER = "sysvinit"`로 강제한다. `bitbake-getvar INIT_MANAGER`로 `nodistro`(`"systemd"`)와 `poky`(`"sysvinit"`)의 차이를 실제로 대조했다.
- **참고**: 98.5절, 99.4절, 99.7절.

### `PACKAGE_CLASSES`

- **역할**: 이미지가 어떤 패키지 포맷(rpm·ipk·deb)으로 빌드될지 결정한다.
- **oe-core 기본값**(`defaultsetup.conf`): `PACKAGE_CLASSES ?= "package_ipk"`.
- **9부 실측 예**: `poky`는 `package_rpm`(93·98.5절), 이 책의 `badak` 배포판은 `package_ipk`를 그대로 쓴다(99.4·99.7절, `PACKAGE_CLASSES = "package_ipk"`).
- **참고**: 98.5절, 99.4절.

### `IMAGE_FEATURES`·`EXTRA_IMAGE_FEATURES`

- **역할**: 이미지에 넣을 "기능 묶음"(SSH 서버, 디버그용 패스워드 없는 로그인 등)을 이름으로 선택한다. `IMAGE_FEATURES`는 이미지 레시피 안에서, `EXTRA_ IMAGE_FEATURES`는 `local.conf`처럼 사용자 쪽에서 덧붙일 때 쓴다.
- **`core-image.bbclass`가 실제로 안내하는 표준 기능 이름**(발췌): `tools-debug`, `ssh-server-dropbear`, `ssh-server-openssh`, `package-management`, `debug-tweaks`, `dev-pkgs`, `read-only-rootfs`.
- **9부 실측 예**(`code/ch93/local.conf`) — 이 책이 9부 전체 QEMU 부팅 확인용으로 실제로 쓴 설정이다. 코드 안 주석에 실측 경위까지 남겨뒀다.

  ```
  # 93장 QEMU 부팅 확인용: root 비밀번호 없이 로그인 허용
  # (Wrynose 6.0부터 'debug-tweaks' 단일 피처가 없어지고 아래처럼 세분화됨 - 실측으로 발견)
  EXTRA_IMAGE_FEATURES += "allow-empty-password empty-root-password allow-root-login serial-autologin-root"
  ```

  여기에 `ssh-server-dropbear`를 추가로 넣은 것이 105.5절 실습이다. 그리고 재빌드
  시간도 실측했다. 93.4절의 "27초"와 같은 종류의 결과로, 이번엔 "1분 12초"가 나왔다.
- **참고**: 93.4절, 99.3절, 105.5절.

### `IMAGE_INSTALL`·`PACKAGE_INSTALL`·`CORE_IMAGE_BASE_INSTALL`

- **역할**: `IMAGE_INSTALL`은 사람이 이미지에 추가로 넣고 싶은 패키지 이름 목록. `image.bbclass`가 이를 `ROOTFS_BOOTSTRAP_INSTALL`·`FEATURE_INSTALL`과 합쳐 실제 최종 목록인 `PACKAGE_INSTALL`을 만든다. `CORE_IMAGE_BASE_INSTALL`은 `core-image.bbclass`가 기본으로 까는 최소 구성 목록이다.
- **`image.bbclass`의 실제 조립식**:

  ```
  export PACKAGE_INSTALL ?= "${IMAGE_INSTALL} ${ROOTFS_BOOTSTRAP_INSTALL} ${FEATURE_INSTALL}"
  ```

- **9부 실측 예** — `core-image.bbclass`(즉 `packagegroup-core-boot`)를 아예 쓰지 않고 `PACKAGE_INSTALL`을 손으로 나열한 실습 (`code/ch99/meta-book-distro/recipes-core/images/badak-image-fromscratch.bb`):

  ```
  PACKAGE_INSTALL = "\
      base-files \
      base-passwd \
      busybox \
      busybox-syslog \
      busybox-udhcpc \
      sysvinit \
      sysvinit-inittab \
      eudev \
      netbase \
      update-alternatives-opkg \
      "
  inherit image
  ```

  `core-image.bbclass`가 감춰준 것을 전부 손으로 옮겨 적었다. 그 과정에서 `IMAGE_
  FEATURES`가 `image.bbclass`만으로는 해석되지 않는다는 것도 99.2절에서
  실측으로 확인했다.
- **참고**: 93.1절, 98.5절, 99.2절, 99.3절.

### `IMAGE_FSTYPES`·`IMAGE_ROOTFS_SIZE`·`IMAGE_LINGUAS`

- **역할**: `IMAGE_FSTYPES`는 최종 이미지 파일 형식(tar.gz, ext4, wic 등), `IMAGE_ROOTFS_SIZE`는 루트 파일시스템 크기(KB 단위), `IMAGE_LINGUAS`는 로케일 패키지를 포함할 언어 목록.
- **bitbake.conf 기본값**: `IMAGE_FSTYPES ?= "tar.gz"`, `IMAGE_ROOTFS_SIZE ??= "65536"`.
- **9부 실측 예**(`badak-image-fromscratch.bb`):

  ```
  IMAGE_FSTYPES = "tar.zst"
  IMAGE_LINGUAS = " "
  IMAGE_ROOTFS_SIZE = "8192"
  ```

- **참고**: 99.2절.

---

## 7. 커널 레시피 변수

101장(커널 레시피) 전체가 본진이다. `KERNEL_DEFCONFIG`·`COMPATIBLE_MACHINE`은
"머신·BSP 변수"(5절)에 이미 정리했다. 여기서는 `linux-yocto`가 `.scc` 방식으로
설정을 조립할 때 쓰는 변수만 다룬다.

### `KERNEL_FEATURES`·`KMETA`

- **역할**: `KMETA`는 `.scc`/`.cfg` 설정 조각을 담은 커널 메타데이터 저장소 이름. `KERNEL_FEATURES`는 그 저장소 안에서 실제로 조립해 넣을 조각(`.scc`) 목록이다.
- **9부 실측 예**(`bitbake -e virtual/kernel`, 101.1절):

  ```
  KERNEL_FEATURES=" features/nfsd/nfsd-enable.scc features/debug/printk.scc
    features/taskstats/taskstats.scc   cfg/fs/vfat.scc ... cfg/virtio.scc ..."
  KMETA="kernel-meta"
  ```

  실제 조각 하나(`.../kernel-meta/cfg/virtio.cfg`)를 열어보면 평범한 `CONFIG_*=y` 나열이다.

  ```
  CONFIG_VIRTIO=y # OVERRIDE:$MODULE_OR_Y
  CONFIG_VIRTIO_NET=y # OVERRIDE:$MODULE_OR_Y
  ```

  설정 조각 하나하나는 이렇게 평범한 커널 설정 줄일 뿐이다.
- **참고**: 98.4절, 101.1절.

### `SRCREV_machine`·`SRCREV_meta`

- **역할**: `linux-yocto`는 커널 소스와 `KMETA` 메타데이터 저장소를 **별도의 git 저장소**로 받는다. 그래서 `SRCREV`가 머신용(`SRCREV_machine:<머신이름>`)과 메타데이터용(`SRCREV_meta`) 두 개로 나뉜다.
- **9부 실측 예**(101.1절):

  ```
  SRCREV_machine:qemuarm64="9eb7db1359675f27707b030ba228f381c10cd53e"
  SRCREV_meta="2f71b0a288c307062fc60948ac793d8d51c685e2"
  ```

- **참고**: 101.1절, 101.3절(같은 `SRCREV_machine` 값을 커스텀 레시피에서도 그대로 재사용).

### `LINUX_VERSION`

- **역할**: 커널 레시피의 사람이 읽는 버전 문자열. 보통 `PV`를 조립하는 데 쓰인다.
- **9부 실측 예**(`linux-custom_6.18.bb`):

  ```
  LINUX_VERSION = "6.18.39"
  PV = "${LINUX_VERSION}+git"
  ```

- **참고**: 101.3절.

### `savedefconfig`·`diffconfig` 관련 태스크가 만들어내는 산출물

- **개념**: 변수는 아니지만 커널 설정을 "영구적으로" 바꾸는 표준 경로라서 함께 적어둔다. `do_savedefconfig`가 4,965줄짜리 `.config`를 399줄 `defconfig`로 압축한다(101.1절 실측, `wc -l .config defconfig` → `4965`/`399`). `do_diffconfig`는 변경 전후 `.config`를 비교해 `fragment.cfg`를 뽑아낸다. 이 `fragment.cfg`를 `.bbappend`의 `SRC_URI += "file://..."` 로 얹는 것이 표준 절차다.
- **참고**: 101.1절.

---

## 8. 라이선스·컴플라이언스 변수

**주의**: 이 절은 변수의 **동작 방식**만 다룬다. `MIT`·`GPL-2.0-only` 같은
라이선스 이름 자체가 실제로 무엇을 요구하는지는 다루지 않는다 — 그건 부록I의
몫이다. 104장(라이선스와 컴플라이언스)이 이 카테고리의 본진이다.

### `LICENSE`·`LIC_FILES_CHKSUM`

- 문법과 실제 예는 "1. 레시피 메타데이터" 절에 이미 정리했다. 여기서는 "여러 레시피·이미지 전체" 단위로 확장되는 부분만 추가한다.

### `COMMON_LICENSE_DIR`

- **역할**: OE-Core가 미리 갖춰둔 라이선스 전문 디렉터리. 매번 라이선스 텍스트를 새로 타이핑할 필요 없이 `LIC_FILES_CHKSUM`에서 가리키기만 하면 된다.
- **9부 실측 예**(104.3절, `code/ch104/09_common_licenses_count.txt`):

  ```
  $ ls layers/openembedded-core/meta/files/common-licenses | wc -l
  732
  ```

  실제로 732개의 라이선스 전문이 미리 들어있다.
- **참고**: 96.2절, 104.3절.

### `INCOMPATIBLE_LICENSE`

- **역할**: 회사 정책상 절대 이미지에 들어오면 안 되는 라이선스 이름 목록. `base.bbclass`가 파싱 단계에서 해당 레시피(또는 서브패키지)를 `SkipRecipe` 예외로 제외한다.
- **실제 로직 핵심부**(`meta/classes-global/base.bbclass`, 104.3절 인용):

  ```python
  bad_licenses = (d.getVar('INCOMPATIBLE_LICENSE') or "").split()
  ...
  if incompatible_lic:
      raise bb.parse.SkipRecipe(
          "it has incompatible license(s): %s" % ' '.join(incompatible_lic))
  ```

- **9부 실측 예** — `bitbake -R`로 일회성 설정을 얹어 `INCOMPATIBLE_LICENSE = "MIT"`를 걸었더니(104.3절, `code/ch104/11_incompatible_license_demo.txt`):

  ```
  $ bitbake -R incompat_extra.conf helloworld -c compile
  ...
  Parsing of 954 .bb files complete (0 cached, 954 parsed). 1976 targets, 350 skipped, 0 masked, 0 errors.
  ERROR: Nothing PROVIDES 'helloworld'
  helloworld was skipped: it has incompatible license(s): MIT
  ```

  평소(이 옵션 없이) 같은 레이어 구성은 "57 skipped"였다. MIT 하나를 금지
  목록에 올렸더니 skipped 레시피가 **57개에서 350개로** 뛰었다. MIT 레시피에
  의존하는 레시피까지 연쇄적으로 제외됐기 때문이다.
- **틀리기 쉬운 곳**: 빌드가 실패하는 게 아니라, 걸린 패키지가 이미지에서 **조용히** 빠진다. 로그에서 `"incompatible license(s)"` 문자열을 직접 찾아 확인하는 습관이 필요하다고 104.3절이 강조한다.
- **참고**: 104.3절.

### `LICENSE_FLAGS`·`LICENSE_FLAGS_ACCEPTED`

- **역할**: 상용/특허 제약이 있는 소프트웨어(코덱 등)처럼, 단순 이름 목록 (`INCOMPATIBLE_LICENSE`)이 아니라 "사용자가 명시적으로 동의해야만" 빌드를 허용하는 좀 더 세밀한 메커니즘. 레시피가 `LICENSE_FLAGS`를 선언하면, `local.conf`의 `LICENSE_FLAGS_ACCEPTED`에 같은 이름이 없는 한 빌드가 막힌다.
- **실제 코드**(`meta/classes-global/base.bbclass`, 직접 그레핑):

  ```python
  message = "Has a restricted license '%s' which is not listed in your LICENSE_FLAGS_ACCEPTED." % unmatched
  ```

- **정직한 표시**: 9부 본문은 이 변수 쌍을 직접 다루지 않는다. `INCOMPATIBLE_ LICENSE`(이미지 전체를 대상으로 한 "블랙리스트")만 실측했다. `LICENSE_FLAGS` (레시피 하나하나에 대한 "명시적 동의" 방식)는 bitbake.conf·`base.bbclass` 코드에서 직접 확인한 것이다. 두 메커니즘을 혼동하지 않아야 한다. 하나는 이름을 금지 목록에 올리는 방식이고, 다른 하나는 이름을 허용 목록에 올려야만 통과하는 반대 방향 방식이다.

---

## 9. 고급·기타 변수

92~95장(레이어·빌드 시스템 구조)과 105장(Yocto 고급 주제)에 흩어져 있던 것을
모았다.

### `BBLAYERS`

- **역할**: 이번 빌드가 실제로 쓸 레이어들의 절대 경로 목록. `bblayers.conf` 안에서만 대입되며, 레시피 안에서는 쓰지 않는다.
- **9부 실측 예**(`code/ch93/bblayers.conf` 전문):

  ```
  BBLAYERS ?= " \
    /home/.../poky-wrynose/layers/openembedded-core/meta \
    /home/.../poky-wrynose/layers/meta-yocto/meta-yocto-bsp \
    /home/.../poky-wrynose/layers/meta-yocto/meta-poky \
    "
  ```

- **참고**: 93장.

### `BBFILES`·`BBFILE_COLLECTIONS`·`BBFILE_PRIORITY`·`LAYERDEPENDS`·`LAYERSERIES_COMPAT`

- **역할**: 한 레이어의 `layer.conf` 안에서 다섯 가지를 각각 선언한다.

  | 변수 | 선언하는 것 |
  |---|---|
  | `BBFILES` | 이 레이어가 담고 있는 레시피 파일 패턴 |
  | `BBFILE_COLLECTIONS` | 이 레이어의 등록 이름 |
  | `BBFILE_PRIORITY_<이름>` | 레이어 우선순위(같은 이름의 레시피를 여러 레이어가 제공할 때 승자 결정) |
  | `LAYERDEPENDS_<이름>` | 어느 레이어가 먼저 있어야 하는지 |
  | `LAYERSERIES_COMPAT_<이름>` | 어느 릴리스 계열과 호환되는지 |
- **9부 실측 예** — 실제 `openembedded-core/meta/conf/layer.conf`(94.3절 인용):

  ```
  BBPATH .= ":${LAYERDIR}"
  BBFILES += "${LAYERDIR}/recipes-*/*/*.bb"
  BBFILE_COLLECTIONS += "core"
  BBFILE_PATTERN_core = "^${LAYERDIR}/"
  BBFILE_PRIORITY_core = "5"
  LAYERSERIES_CORENAMES = "wrynose"
  ```

  - 이 책이 직접 만든 `meta-mybook/conf/layer.conf`(96.1절, `bitbake-layers create-layer`가 실제로 생성):

  ```
  BBFILE_PRIORITY_meta-mybook = "6"
  LAYERDEPENDS_meta-mybook = "core"
  LAYERSERIES_COMPAT_meta-mybook = "wrynose"
  ```

  `core`·`yocto`·`yoctobsp`가 전부 우선순위 5인데 `meta-mybook`은 6으로 더
  높다. 같은 이름의 레시피를 두 레이어가 제공하면 이 숫자가 승자를 정한다.
- **틀리기 쉬운 곳**: `LAYERSERIES_COMPAT_<레이어>`가 현재 빌드의 릴리스 계열과 다르면 BitBake가 즉시 에러를 낸다. 서드파티 BSP 레이어를 오래된 버전 그대로 최신 빌드에 끼워 넣을 때 흔히 겪는 함정이다.
- **참고**: 94.3절, 96.1절.

### `BBMASK`

- **역할**: 정규식에 매치되는 경로의 레시피를 파싱 단계에서 통째로 제외한다. 특정 레시피 버전을 실수로도 못 쓰게 막고 싶을 때 쓴다.
- **실제 동작 코드**(`bitbake/lib/bb/cooker.py`, 직접 그레핑):

  ```python
  bbmask = config.getVar('BBMASK')
  ...
  collectlog.critical("BBMASK is not a valid regular expression, ignoring: %s" % bbmask)
  ```

- **정직한 표시**: 9부 본문에서는 이 변수를 직접 쓰는 실습이 없다. BitBake 엔진(`cooker.py`) 소스에서 직접 확인한 실제 동작이다.

### `SKIP_RECIPE`(옛 이름 `PNBLACKLIST`)

- **역할**: 특정 레시피 이름 하나를 "이 값이 있으면 빌드하지 마라"는 사유와 함께 지정해 제외한다. `BBMASK`가 경로 패턴 기반이라면, 이쪽은 레시피 이름 기반이다.
- **실제 이름 변경 증거**(`bitbake.conf`에서 직접 그레핑):

  ```
  BB_RENAMED_VARIABLES[PNBLACKLIST] = "SKIP_RECIPE"
  ```

  즉 `PNBLACKLIST`라는 옛 이름을 실제로 쓰면 BitBake가 "이제 `SKIP_RECIPE`로
  이름이 바뀌었다"고 경고한다. 완전히 사라진 것이 아니라 **개명**된 것이다.
  실제로 최신 OE-Core에서 `PNBLACKLIST`를 그레핑하면 한 건도 안 나온다.
- **정직한 표시**: 9부 본문에서는 다루지 않았다. bitbake.conf에서 직접 확인한 이름 변경 사실만 정리했다.

### `SSTATE_DIR`·`SSTATE_MIRRORS`

- **역할**: `SSTATE_DIR`는 sstate(shared state, 태스크 단위 결과 캐시)가 실제로 쌓이는 로컬 디렉터리. `SSTATE_MIRRORS`는 팀 전체가 공유하는 원격 sstate 서버 주소.
- **bitbake.conf 기본값**: `SSTATE_DIR ?= "${TOPDIR}/sstate-cache"`.
- **9부 실측 예**(105.5절) — `site.conf`를 top directory 전체가 공유한 덕분에, 새로 만든 `ch105lab`(다른 distro)조차 첫 빌드 계획 단계부터 캐시 적중을 얻었다.

  ```
  $ bitbake-getvar SSTATE_DIR
  SSTATE_DIR="~/yocto_work/wrynose/bitbake-builds/.sstate-cache"

  $ bitbake core-image-minimal
  ...Sstate summary: Wanted 2744 Local 1229 Mirrors 0 Missed 1515 Current 1 (44% match, 44% complete)
  ```

  중간에 빌드가 강제 종료돼도, 이미 끝난 태스크(5,115개 중 5,115개)는 sstate에
  이미 기록돼 있다. 다시 실행되지 않는다는 것도 실측으로 확인했다.

  ```
  NOTE: Tasks Summary: Attempted 5132 tasks of which 5115 didn't need to be rerun and all succeeded.
  real    0m13.770s
  ```

- **틀리기 쉬운 곳**: sstate 적중은 "레시피 이름이 같다"가 아니라 "그 태스크의 입력 해시가 완전히 같다"로 결정된다. `MACHINE`을 바꾸면 대부분 해시가 바뀌어 적중률이 크게 떨어진다. `SSTATE_DIR` 공유가 `TMPDIR` 공유를 뜻하지도 않는다.
- **참고**: 105.5절.

### `DL_DIR`·`BB_NO_NETWORK`·`PREMIRRORS`·`MIRRORS`·`SOURCE_MIRROR_URL`·`BB_GENERATE_MIRROR_TARBALLS`

- **역할**:
  - `DL_DIR`: 페처가 받은 소스가 쌓이는 로컬 다운로드 캐시.
  - `BB_NO_NETWORK`: `"1"`이면 네트워크 접근을 완전히 차단하고 `DL_DIR`에 있는 것만 쓴다.
  - `PREMIRRORS`/`SOURCE_MIRROR_URL`: 원래 위치보다 **먼저** 확인하는 자체 미러.
  - `MIRRORS`: 원래 위치가 **실패한 뒤에만** 확인하는 대체 목록(순서가 `PREMIRRORS`와 반대).
  - `BB_GENERATE_MIRROR_TARBALLS`: git 등 비-tarball 소스도 미러 재배포용 tarball로 함께 만들어두는 설정.
- **bitbake.conf 기본값**: `DL_DIR ?= "${TOPDIR}/downloads"`.
- **9부 실측 예**(105.3절) — 캐시에 있는 `busybox`와 없는 `stress-ng`를 `BB_NO_NETWORK=1`로 대조했다.

  ```
  $ BB_NO_NETWORK=1 bitbake busybox -c fetch
  ...task do_fetch: Succeeded

  $ BB_NO_NETWORK=1 bitbake stress-ng -c fetch
  ...
  ERROR: stress-ng-0.20.01-r0 do_fetch: Bitbake Fetcher Error: NetworkAccess(...)
  ```

  오프라인 빌드는 마법이 아니다. "필요한 걸 미리 `DL_DIR`에 다 받아뒀는가"라는
  전제가 성립할 때만 된다는 걸 이 대조로 확인했다.
- **참고**: 93.2절(`DL_DIR`이 처음 등장), 105.3절.

### `PARALLEL_MAKE`·`BB_NUMBER_THREADS`

- 4절(빌드 동작 변수)에 이미 정리했다. 이 절에서는 "여러 빌드 디렉터리가 같은 `site.conf`를 공유할 때"의 맥락으로만 재등장한다(105.5절).

---

## 10. 마스터 알파벳 찾아보기표

이 부록에서 다룬 모든 변수를 알파벳순으로 정리했다. 출처 표시 규칙은 1절과 같다.
**출처** 칸의 "9부"는 9부 본문에서 실측으로 확인한 값이라는 뜻이다.
"bitbake.conf"는 이 부록이 직접 그레핑한 5.0 LTS(scarthgap) 체크아웃의 기본값이라는 뜻이다.

| 변수 | 한 줄 역할 | 실제 기본값(그레핑) | 9부 첫 심화 등장 |
|---|---|---|---|
| `ALLOW_EMPTY` | 빈 패키지도 강제로 만들기 | `${PN}-dev`/`-dbg`에 `"1"` | 100.3절(반대 사례로 확인) |
| `B` | 빌드 디렉터리 | `"${S}"` | 96.1절, 96.3절 |
| `BB_GENERATE_MIRROR_TARBALLS` | git 소스도 tarball로 미러링 | (기본 off) | 105.3절 |
| `BB_NO_NETWORK` | 네트워크 완전 차단 | (미설정) | 105.3절 |
| `BB_NUMBER_THREADS` | BitBake 동시 태스크 수 | CPU 코어 수 자동 | 93장, 95장 |
| `BBCLASSEXTEND` | native/nativesdk 변형 생성 | (미설정) | 96.6절 |
| `BBFILE_PRIORITY_<레이어>` | 레이어 우선순위 | 레이어마다 다름 | 94.3절, 96.1절 |
| `BBFILES` | 레이어의 레시피 파일 패턴 | `${LAYERDIR}/recipes-*/*/*.bb` | 94.3절 |
| `BBLAYERS` | 사용할 레이어 경로 목록 | (프로젝트마다 다름) | 93장 |
| `BBMASK` | 경로 패턴으로 레시피 제외 | (미설정) | 다루지 않음(bitbake.conf 직접 확인) |
| `COMMON_LICENSE_DIR` | 라이선스 전문 저장소 | 732개 파일 보유 | 96.2절, 104.3절 |
| `COMPATIBLE_MACHINE` | 레시피가 허용하는 머신 정규식 | (미설정) | 101.3절 |
| `D` | 설치 스테이징 루트 | `"${WORKDIR}/image"` | 96.3절 |
| `DEFAULTTUNE` | 튜닝 사슬의 시작점 | 머신마다 다름 | 102.3절, 102.5절 |
| `DEPENDS` | 빌드 시점 의존성 | `""` | 96.4절 |
| `DESCRIPTION` | 긴 설명 | `"${SUMMARY}."` | 96.3절 |
| `DISTRO` | 배포판 정책 파일 선택 | `"nodistro"` | 99.4절 |
| `DISTRO_FEATURES` | 배포판 정책 힌트 목록 | `""` | 99.4절 |
| `DL_DIR` | 다운로드 캐시 디렉터리 | `"${TOPDIR}/downloads"` | 93.2절, 105.3절 |
| `EXTRA_IMAGE_FEATURES` | 사용자가 덧붙이는 이미지 기능 | `""` | 93.4절, 99.3절 |
| `EXTRA_OECMAKE` | cmake 추가 인자 | `""`(base) | 100.4절 |
| `EXTRA_OECONF` | configure 추가 인자 | `""` | 100.4절 |
| `EXTRA_OEMAKE` | make 추가 인자 | `""` | 100.4절 |
| `FILES:${PN}` | 패키지가 담을 파일 목록 | `${bindir}/* ...`(본체) | 100.3절 |
| `HOMEPAGE` | 업스트림 홈페이지 | `""` | 96.3절 |
| `IMAGE_FEATURES` | 이미지 기능 묶음 | `""`(레시피가 채움) | 99.3절 |
| `IMAGE_FSTYPES` | 이미지 파일 형식 | `"tar.gz"` | 99.2절 |
| `IMAGE_INSTALL` | 이미지에 추가할 패키지 | `""` | 93.1절, 99.2절 |
| `IMAGE_ROOTFS_SIZE` | 루트 파일시스템 크기(KB) | `"65536"` | 99.2절 |
| `INCOMPATIBLE_LICENSE` | 금지 라이선스 목록 | `""` | 104.3절 |
| `INIT_MANAGER` | 초기화 관리자 선택 | `"systemd"` | 98.5절, 99.4절 |
| `KBUILD_DEFCONFIG` | 커널 defconfig 지정 | (레시피마다 다름) | 101.3절 |
| `KERNEL_FEATURES` | 조립할 `.scc` 조각 목록 | (머신마다 다름) | 101.1절 |
| `KMETA` | 커널 메타데이터 저장소 이름 | `"kernel-meta"` | 101.1절 |
| `LAYERDEPENDS_<레이어>` | 레이어 간 의존 선언 | (레이어마다 다름) | 94.3절 |
| `LAYERSERIES_COMPAT_<레이어>` | 호환 릴리스 계열 | (릴리스마다 다름) | 94.3절, 96.1절 |
| `LIC_FILES_CHKSUM` | 라이선스 전문 파일·체크섬 | (필수, 기본값 없음) | 96.2절, 104.3절 |
| `LICENSE` | 라이선스 식별자 | `"INVALID"` | 96.2절, 104.3절 |
| `LICENSE_FLAGS` | 명시적 동의가 필요한 라이선스 | (미설정) | 다루지 않음(bitbake.conf 직접 확인) |
| `LINUX_VERSION` | 커널 버전 문자열 | (레시피마다 다름) | 101.3절 |
| `MACHINE` | 빌드 대상 하드웨어 | (필수, 기본값 없음) | 93장, 102장 |
| `MACHINE_FEATURES` | 머신의 실제 하드웨어 기능 | `""` | 102장 |
| `PACKAGE_ARCH` | 패키지 아키텍처 이름표 | `"${TUNE_PKGARCH}"` | 94.3절, 102.5절 |
| `PACKAGE_CLASSES` | 패키지 포맷(rpm/ipk 등) | `"package_ipk"` | 98.5절, 99.4절 |
| `PACKAGE_INSTALL` | 실제 최종 설치 패키지 목록 | `"${IMAGE_INSTALL} ..."` | 99.2절 |
| `PACKAGES` | 만들 패키지 이름 목록 | `"${PN}-src ${PN}-dbg ..."` | 100.3절 |
| `PARALLEL_MAKE` | make 병렬도 | `-j`+코어 수 | 93장, 95장 |
| `PE` | 버전 강제 우선순위 | `""`(0) | 96.5절 |
| `PN` | 레시피 이름 | 파일명에서 자동 추출 | 96.5절 |
| `PR` | 레시피 리비전 | `"r0"` | 96.5절 |
| `PREFERRED_PROVIDER_virtual/<이름>` | virtual 역할의 실제 구현 지정 | 역할마다 다름 | 96.4절, 99.4절 |
| `PREFERRED_VERSION_<PN>` | 버전 자동 선택 오버라이드 | (미설정) | 96.5절 |
| `PROVIDES` | 이 레시피가 제공하는 것 | `"${PN}"` | 96.4절 |
| `PV` | 레시피 버전 | 파일명에서 자동 추출 | 96.5절 |
| `RDEPENDS:${PN}` | 실행 시점 의존성 | (자동 계산) | 96.4절 |
| `RRECOMMENDS` | 약한 실행 시점 권장 의존성 | 서브패키지별 기본값 있음 | 다루지 않음(102장 변형만 실측) |
| `S` | 소스 디렉터리 | `"${WORKDIR}/${BP}"` | 96.1절, 96.3절 |
| `SECTION` | 패키지 분류 카테고리 | `"base"` | 100.1절(관련 개념 정리) |
| `SERIAL_CONSOLES` | 부팅 후 콘솔 포트 목록 | `""` | 102장 |
| `SKIP_RECIPE` | 레시피 이름으로 제외(구 `PNBLACKLIST`) | (미설정) | 다루지 않음(bitbake.conf 직접 확인) |
| `SRC_URI` | 소스 위치·페처 지정 | `""` | 96.1절 |
| `SRCREV` | git 소스 커밋 고정 | (필수, 기본값 없음) | 96.1절, 96.4절, 101절 |
| `SSTATE_DIR` | sstate 캐시 디렉터리 | `"${TOPDIR}/sstate-cache"` | 105.5절 |
| `SSTATE_MIRRORS` | 팀 공유 sstate 서버 | `""` | 105.5절, 105.6절 |
| `SUMMARY` | 한 줄 설명 | `"${PN} version ${PV}-${PR}"` | 96.3절 |
| `SYSTEMD_AUTO_ENABLE:${PN}` | systemd 유닛 자동 활성화 | `"enable"`(inherit systemd 시) | 100.4절 |
| `SYSTEMD_SERVICE:${PN}` | 설치할 systemd 유닛 이름 | (미설정) | 100.4절 |
| `TUNE_CCARGS` | 실제 컴파일러 튜닝 인자 | CPU 조합마다 다름 | 102.5절 |
| `TUNE_FEATURES` | CPU 특징 이름표 목록 | `"${TUNE_FEATURES:tune-${DEFAULTTUNE}}"` | 102.5절 |
| `UNPACKDIR` | 소스 압축 해제 위치 | `${WORKDIR}` 하위 | 96.1절, 96.3절 |
| `WORKDIR` | 레시피 작업 최상위 디렉터리 | `"${BASE_WORKDIR}/..."` | 96.1절, 96.3절 |

---

## 이 부록을 쓰면서 확인하지 못한 것

- `LICENSE_FLAGS`/`LICENSE_FLAGS_ACCEPTED`는 이 부록에 실었다. `BBMASK`, `SKIP_RECIPE`(구 `PNBLACKLIST`), `RRECOMMENDS`(레시피 레벨 직접 사용)도 실었다. 하지만 9부 본문이 직접 손으로 실습한 변수는 아니다. `bitbake.conf`·`base.bbclass`·`cooker.py` 소스 코드에서 직접 그레핑한 정의와 주석만으로 정리했다. 실제 실행 로그로 뒷받침된 다른 항목들과는 확실성의 수준이 다르다는 점을 밝혀둔다.
- 이 부록의 "bitbake.conf 기본값" 표시는 릴리스 5.0 LTS(scarthgap, bitbake 라이브러리 버전 2.8.1) 체크아웃 기준이다. 9부 본문이 실제로 빌드에 쓴 릴리스는 6.0(코드네임 wrynose)이다. `BB_VERSION`은 `2.18.0`, `DISTRO_VERSION`은 `6.0.3`으로 더 최신이다. 두 릴리스에서 변수의 **동작 방식**은 이 부록이 확인한 범위 안에서 전부 일치했지만, 9개월의 릴리스 격차가 있는 두 버전임은 분명히 밝혀둔다.
- `PACKAGE_EXTRA_ARCHS`, `MULTIMACH_TARGET_SYS`는 다른 변수의 기본값 정의 안에서만 등장한다. `BASE_WORKDIR`도 마찬가지다. 이런 "보조 변수"는 9부 본문이 독립적으로 다루지 않아서 이 부록에서 별도 항목으로 싣지 않았다. 필요하면 해당 변수의 기본값 정의(예: `S = "${WORKDIR}/${BP}"`)를 따라가서 `bitbake.conf`를 직접 확인하는 것이 가장 정확하다.

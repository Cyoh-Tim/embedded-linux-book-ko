---
title: "부록E U-Boot 명령어 레퍼런스"
appendixLetter: "E"
prevTitle: "부록D GCC 지시어와 커널 매크로 모음"
prevLink: "/appendix/appD"
nextTitle: "부록F BusyBox 명령어 레퍼런스"
nextLink: "/appendix/appF"
---
## 이 부록을 읽는 법

이 부록은 **찾아보는 책**이다. 29장(부트로더와 U-Boot)은 U-Boot가 무엇인지, 왜 필요한지를 이야기로 풀어냈다. 실제로 어떻게 빌드하고 실습하는지도 처음부터 끝까지 다뤘다. 30장은 디바이스 트리와 U-Boot의 관계를 다뤘다. 31장은 커널 이미지 형식(`Image`/`zImage`/`uImage`)과 그것을 부팅시키는 명령을 다뤘다. 이 부록은 그 세 장에서 이미 배운 내용을 **명령어 단위로 다시 정리**한 것이다. "그 명령어 문법이 정확히 뭐였지?"라는 순간에 바로 펼쳐 보라고 만들었다.

이 부록에는 이 책의 다른 어떤 장보다도 엄격한 제약이 하나 있다. **이 세션의 샌드박스에는 U-Boot 소스 트리(`/tmp/u-boot-src`)가 남아 있지** 않다. 29·31장을 쓸 때는 그 트리가 있었다. 그래서 그 두 장은 `cmd/mem.c`, `cmd/nvedit.c`, `cmd/net.c` 같은 실제 소스 코드를 직접 인용할 수 있었다. 이 부록을 쓰는 지금은 그 소스 트리에 다시 접근할 수 없다. 그래서 이 부록은 **U-Boot 소스를 새로 읽지 않는다.** 대신 두 가지 확실한 근거만 쓴다.

1. **이 책이 이미 실제로 실행하고 기록해 둔 U-Boot 콘솔 로그 다섯 개.** 명령을 손으로(정확히는 `expect` 스크립트로) 입력하고 화면에 찍힌 결과를 그대로 캡처한 것들이다.
2. **29·31장 본문이 이미 인용해 둔 U-Boot 소스 발췌.** 이 부록은 그 인용문을 다시 새로 읽지 않고, "29장 몇 절에 이미 나온 내용"이라는 형태로만 가리킨다.
3. **이 세션에서 지금 직접 실행해 본 호스트 도구 `mkimage`/`dumpimage`.** 이 둘은 U-Boot 프로젝트가 배포하는 진짜 바이너리다. Debian/Ubuntu의 `u-boot-tools` 패키지로 이 샌드박스에 실제로 설치되어 있다. U-Boot 프롬프트 위에서 실행하는 명령은 아니지만, U-Boot의 `bootm`/`iminfo`가 다루는 이미지 형식을 **호스트에서 직접 만들고 열어볼 수 있는** 유일한 실습 수단이다.

이 세 가지로 확인할 수 없는 명령은 정직하게 표시한다. **"[일반 지식, 이 세션에서 재현 못 함]"**이라는 꼬리표를 붙인다. 잘 알려진 U-Boot 문서·커뮤니티 지식으로는 맞지만, 이 책의 실습 환경에서 직접 실행해서 확인한 것은 아니라는 뜻이다. 추측한 출력값이나 에러 메시지는 단 한 줄도 신지 않는다.

### 이 책이 실제로 쓴 U-Boot 버전

`code/ch29/uboot_version.txt`에 남겨 둔 실제 빌드 정보다.

::: details 실측 로그 — 펼쳐서 실제 출력 보기

```
// [실측 원문] code/ch29/uboot_version.txt
f919c3a8 Prepare v2024.10
qemu_arm64_defconfig
```

:::

부팅 배너에도 같은 버전이 매번 정확히 똑같이 찍혀 있다. 다섯 개 로그 전부 다음 한 줄로 시작한다.

```
U-Boot 2024.10 (Sep 02 2026 - 07:00:02 +0000)
```

즉 이 부록의 모든 명령은 **U-Boot 2024.10** 한 버전 기준이다. 커밋은 `f919c3a8`("Prepare v2024.10")다. `qemu_arm64_defconfig`로 aarch64용으로 빌드했다. 타깃은 `qemu-system-aarch64 -M virt -cpu cortex-a72`다. 다른 버전의 U-Boot나 다른 보드에서는 명령 이름은 같아도 세부 옵션이나 기본값이 다를 수 있다.

> **더 깊이 — 호스트 `mkimage`와 이 U-Boot 버전은 다른 소프트웨어다**
> 이 부록 E.6절에서 직접 실행해 보는 `mkimage`/`dumpimage`는 이 샌드박스의 시스템 패키지로 설치된 것이다. `mkimage -V`로 확인해 보면 **U-Boot 2025.10**이라고 나온다. 위에서 확인한 U-Boot 2024.10과는 한 버전 차이가 나는 별개의 배포판이다. 둘 다 "U-Boot 프로젝트가 만든 소프트웨어"라는 점은 같다. 하지만 하나는 이 책이 QEMU에서 실제로 부팅시킨 펌웨어 바이너리이고, 다른 하나는 이 세션 리눅스 호스트에 설치된 커맨드라인 도구다. 서로 다른 두 가지를 섞어서 "이 책이 쓴 U-Boot는 2025.10이다"라고 착각하면 안 된다. 이 부록에서는 어느 쪽을 말하는지 매번 명시한다.

### 근거 자료 목록

| 파일 | 무엇이 들어있나 | 이 부록에서 쓰는 절 |
|---|---|---|
| `code/ch29/01_uboot_boot_no_kernel.log` | 커널 없이 부팅, 자동 스캔이 커널을 못 찾고 끝남 | E.1, E.9 |
| `code/ch29/02_uboot_tftp_autoscan.log` | 네트워크만 붙였을 때 자동 스캔이 TFTP까지 시도하는 과정 | E.4 |
| `code/ch29/03_uboot_manual_md_mw_setenv_booti_panic.log` | `md`/`mw`/`setenv`/`dhcp`/`tftp`/`booti`를 손으로 입력, initrd 없이 부팅시켜 커널 패닉까지 | E.2, E.3, E.4, E.5 |
| `code/ch29/04_uboot_full_boot_to_shell.log` | 03번과 같은 흐름에 initrd를 더해 셸 프롬프트(`~ #`)까지 도달 | E.5, E.10(캡스톤) |
| `code/ch29/uboot_version.txt` | 실제 빌드에 쓴 U-Boot 커밋과 defconfig | 이 절 |
| `code/ch31/03_uimage_bootm.log` | `iminfo`·`bootm`으로 uImage를 실제로 부팅시킨 세션 | E.5, E.6 |
| `code/ch31/04_size_comparison.txt` | `mkimage`로 만든 uImage와 원본 Image의 실측 크기 차이(64바이트) | E.6 |
| 29장 2833~4117행(29.5절), 31장 1~1000행 부근(31.1절) | 이미 인용된 U-Boot 소스 발췌, Kconfig 발췌 | 이 부록 전체에서 교차 참조만 함 |
| 이 세션에서 직접 실행한 `mkimage`/`dumpimage` (2025.10) | uImage·FIT 이미지를 직접 만들고 열어본 실행 결과 | E.6 |

### 표기 규칙

- **[실측]** — 위 로그 파일에 실제로 찍힌 명령/출력을 그대로 옮긴 것이다.
- **[실행]** — 이 부록을 쓰는 지금, 이 세션에서 직접 명령을 실행해서 얻은 결과다(`mkimage`/`dumpimage`).
- **[일반 지식, 미재현]** — 널리 알려진 U-Boot의 표준 동작이지만, 이 책의 실습 환경에서 직접 실행해서 확인한 적은 없는 것이다.
- 명령 문법 표기에서 꺾쇠(`<addr>`)는 실제 값으로 채워 넣는 자리, 대괄호(`[len]`)는 생략 가능한 인자를 뜻한다. U-Boot 프롬프트는 실측 로그 그대로 `=>`로 적는다.

---

## E.1 빠른 찾기 — 명령 전체 색인

이 표 하나로 "이 명령을 어디서 다루는지"를 바로 찾을 수 있다. **실측** 칸이 "예"인 명령은 이 책의 실제 로그에 찍힌 것이다. "예(소스만)"는 29·31장이 U-Boot 소스로는 확인했지만, 이 부록 자체에서 실행 로그를 다시 싣지는 않은 것이다.

| 명령 | 분류 | 실측 | 이 부록 | 관련 장 |
|---|---|---|---|---|
| `printenv` | 환경 변수 | 예 | E.2.1 | 29.5 |
| `setenv` | 환경 변수 | 예 | E.2.2 | 29.5 |
| `saveenv` | 환경 변수 | 예(소스만) | E.2.3 | 29.5 |
| `env` 하위 명령(`set`/`print`/`save`/`default`/`delete`/`exists`) | 환경 변수 | 예(소스만) | E.2.3 | 29.5 |
| `askenv` | 환경 변수 | 아니오 | E.2.4 | - |
| `md` | 메모리 | 예 | E.3.1 | 29.5 |
| `mw` | 메모리 | 예 | E.3.2 | 29.5 |
| `mm`/`nm`/`cp`/`cmp`/`base`/`loop` | 메모리 | 아니오 | E.3.3 | 29.5 |
| `dhcp` | 네트워크 | 예 | E.4.1 | 29.2, 29.5 |
| `tftp`(`tftpboot`) | 네트워크 | 예 | E.4.2 | 29.5 |
| `ping` | 네트워크 | 아니오 | E.4.3 | - |
| `loadb` | 네트워크 | 아니오 | E.4.4 | - |
| `booti` | 부팅 | 예 | E.5.1 | 29.5, 29.8 |
| `bootm` | 부팅 | 예 | E.5.2 | 31.1 |
| `iminfo` | 이미지 정보 | 예 | E.6.1 | 31.1 |
| `bootz` | 부팅 | 예(매직 넘버만 소스로) | E.5.3 | 29.5(각주) |
| `go` | 부팅 | 아니오 | E.5.4 | - |
| `run` | 스크립팅 | 아니오 | E.5.4 | - |
| `source` | 스크립팅 | 아니오 | E.5.4 | - |
| `mkimage`(호스트) | 이미지 제작 | 예(실행) | E.6 | 31.1 |
| `dumpimage`(호스트) | 이미지 조회 | 예(실행) | E.6 | 31.1 |
| `mmc` | 저장장치 | 아니오(빌드에서 꺼짐) | E.7.1 | 29.4 |
| `fatls`/`fatload` | 저장장치 | 아니오 | E.7.2 | - |
| `ext4ls`/`ext4load` | 저장장치 | 아니오 | E.7.2 | - |
| `part`/`gpt` | 저장장치 | 아니오 | E.7.3 | - |
| `fdt addr`/`fdt print`/`fdt list` | 디바이스 트리 | 아니오(변수만 실측) | E.8 | 30장 |
| `usb` | 장치 | 예(자동 스캔 메시지만) | E.9 | 29.1 |
| `echo`/`itest`/`sleep`/`coninfo`/`i2c`/`gpio`/`led`/`poweroff` | 기타 | 아니오 | E.9 | - |

---

## E.2 환경 변수 명령

U-Boot의 환경 변수는 리눅스 셸의 환경 변수와 비슷하다. 이름과 값의 짝이다. U-Boot 자신의 핵심 동작도 전부 이 메커니즘으로 관리된다. `bootcmd`, `bootargs`, `ipaddr`/`serverip`가 그런 예다. `bootcmd`는 자동 부팅 시 실행할 명령이다. `bootargs`는 커널에 넘길 커맨드라인, `ipaddr`/`serverip`는 네트워크 설정이다. 29.5절 "정의와 실측 2"에서 이미 다뤘다. 이 부록은 명령 문법만 다시 정리한다.

### E.2.1 `printenv` — 환경 변수 출력 [실측]

```
printenv [이름...]
```

이름을 안 주면 전체 환경 변수를 출력한다. 이름을 하나 이상 주면 그 변수들만 골라서 출력한다.

`03_uboot_manual_md_mw_setenv_booti_panic.log`에서 29장 실습이 실제로 실행한 두 가지 형태다.

```
=> printenv myvar
myvar=hello_uboot
```

```
=> printenv fdtcontroladdr
fdtcontroladdr=5e584d90
```

`fdtcontroladdr`은 U-Boot 자신이 스스로 채워 넣는 변수다. "지금 쓰고 있는 디바이스 트리가 이 주소에 있다"는 뜻이다. 30장 전체가 이 변수를 다룬다.

`04_uboot_full_boot_to_shell.log`에서는 TFTP로 파일을 받은 직후 `filesize`를 확인하는 용도로도 쓰였다.

```
=> printenv filesize
filesize=13edad
```

`tftp`나 `dhcp`로 파일을 받으면 U-Boot가 `filesize`라는 변수에 방금 받은 바이트 수(16진수)를 자동으로 채워 넣는다. 이 값을 그대로 `initrd_size`에 옮겨 담아 쓰는 것이 04번 로그의 다음 줄이다.

> **틀리기 쉬운 곳** — 존재하지 않는 이름으로 `printenv`를 실행하면 어떻게 될까. 29.5절이 U-Boot 소스(`do_env_print()`)를 근거로 예상해 둔 답이 있다. `## Error: "이름" not defined`라는 메시지가 뜬다는 것이다. 이 문구는 이 책의 실제 로그에는 등장하지 않는다. 소스 코드 수준에서는 명백하지만, 실행해서 화면에 찍힌 적은 없다는 뜻이다. 그래서 이 문구를 인용할 때는 "소스로 확인한 예상"이라고 밝혀야 한다.

### E.2.2 `setenv` — 환경 변수 설정/삭제 [실측]

```
setenv 이름 값...
setenv 이름            (값 없이 이름만 주면 그 변수를 삭제한다)
```

`03_uboot_manual_md_mw_setenv_booti_panic.log`에서 29장 실습이 실제로 실행한 명령이다.

```
=> setenv myvar hello_uboot
```

04번 로그에서는 방금 받은 파일 크기를 다른 변수로 옮기는 데 썼다.

```
=> setenv initrd_size $filesize
```

`$변수이름`은 그 변수의 값을 그대로 문자열로 풀어서 넣으라는 뜻이다. 셸 스크립트의 변수 치환과 같은 개념이다. 값 없이 이름만 주면 삭제한다는 두 번째 사용법은 29.5절이 U-Boot의 실제 도움말 문구(`setenv [-f] name` — 값 없이 이름만 줘서 지우는 형태)로 확인한 것이다. 이 책 실습에서는 값을 주는 용도로만 썼다.

### E.2.3 `saveenv`와 `env` 하위 명령 [실측(소스만)]

```
saveenv
env set 이름 값...
env print [이름...]
env save
env default -a
env delete 이름
env exists 이름
```

`setenv`/`printenv`/`saveenv`는 사실 `env`라는 명령 하나의 **하위 명령**이기도 하다. 29.5절이 U-Boot 소스(`cmd/nvedit.c`의 `cmd_env_sub[]` 배열)로 직접 확인했다. `env set`이 부르는 함수와 `setenv`가 부르는 함수가 **완전히 같은 코드**(`do_env_set`)라는 것이다. 즉 `setenv myvar hello`와 `env set myvar hello`는 겉모습만 다를 뿐 U-Boot 안에서는 한 치의 차이도 없다.

이 책 실습에서 `saveenv`는 **한 번도 실행하지 않았다.** 그래서 `myvar` 같은 변수는 QEMU를 껐다 켜면 사라진다. 이건 실패가 아니라 정확히 예정된 동작이다. `saveenv`가 실행돼야 비로소 값이 영구 저장 장치에 기록된다. 이 실습에서는 `CONFIG_ENV_IS_IN_FLASH=y`로 정해진 가상 NOR 플래시가 그 저장 장치다.

`saveenv`를 실행하지 않았다는 증거는 부팅 배너 첫 줄에 이미 나와 있다. 다섯 로그 전부 이렇게 시작한다.

```
Loading Environment from Flash... *** Warning - bad CRC, using default environment
```

플래시에 저장된 환경 변수의 체크섬(CRC)이 맞지 않는다는 경고다. 한 번도 `saveenv`로 기록한 적이 없으니 당연한 결과다.

| 저장 위치 Kconfig 옵션 | 저장 장소 | 이 책 실습 |
|---|---|---|
| `CONFIG_ENV_IS_IN_FLASH` | NOR 플래시 메모리 | **이 책이 실제로 쓴 방식**(`qemu_arm64_defconfig`) |
| `CONFIG_ENV_IS_IN_MMC` | SD카드/eMMC | 라즈베리 파이 등에서 흔한 방식(이 책에서 사용 안 함) |
| `CONFIG_ENV_IS_IN_FAT`/`CONFIG_ENV_IS_IN_EXT4` | 파일시스템 위의 파일 | 사용 안 함 |
| `CONFIG_ENV_IS_IN_NAND`/`CONFIG_ENV_IS_IN_SPI_FLASH`/`CONFIG_ENV_IS_IN_ONENAND`/`CONFIG_ENV_IS_IN_UBI` | 그 외 플래시 계열 | 사용 안 함 |
| `CONFIG_ENV_IS_IN_EEPROM`/`CONFIG_ENV_IS_IN_NVRAM`/`CONFIG_ENV_IS_IN_REMOTE` | 그 외 비휘발성 저장 장치 | 사용 안 함 |

이 표는 29.5절 "표로 정리" 절의 내용을 그대로 가져왔다. 전부 실제 `env/Kconfig`에 있는 옵션이다. 29장을 쓸 당시 소스 트리에서 이를 확인했다. 이 옵션들은 서로 배타적이다. 딱 하나만 고를 수 있다.

### E.2.4 `askenv` [일반 지식, 미재현]

`CMD_ASKENV`로 알려진, 사용자에게 값을 입력받아 환경 변수로 저장하는 명령이다. 29.5절 "참고 자료" 표에 이름만 등장한다. 이 책 실습에서 실행한 적은 없다.

---

## E.3 메모리 조작 명령

U-Boot 프롬프트에서 메모리를 직접 읽고 쓰는 가장 원초적인 도구다. 29.5절 "가장 작은 돋보기와 끌·망치" 비유가 이 절 전체를 이해하는 데 가장 좋은 출발점이다.

### E.3.1 `md` — memory display [실측]

```
md[.b|.w|.l] <주소> [개수]
```

접미사는 단위를 뜻한다. `.b`는 1바이트, `.w`는 2바이트, `.l`은 4바이트다. 접미사가 없으면 기본값 4바이트다. 개수는 16진수다.

`03_uboot_manual_md_mw_setenv_booti_panic.log`에서 가져온 실제 실행 명령과 결과다.

```
=> md 0x40000000 0x8
40000000: edfe0dd0 00001000 40000000 441a0000  ...........@...D
40000010: 30000000 11000000 10000000 00000000  ...0............
```

`md 0x40000000 0x8`은 "주소 `0x40000000`부터 8개(16진수)의 4바이트 워드를 보여 달라"는 뜻이다. 왼쪽 열은 그 줄이 시작하는 주소, 오른쪽 끝은 같은 바이트를 ASCII로 표현한 것이다.

첫 워드 `edfe0dd0`은 리틀 엔디안으로 저장된 바이트를 거꾸로 풀면 `d0 0d fe ed`가 된다. 디바이스 트리 블롭의 표준 매직 넘버 `0xd00dfeed`와 정확히 일치한다. 29.5절이 이 관찰을 자세히 다룬다.

### E.3.2 `mw` — memory write [실측]

```
mw[.b|.w|.l] <주소> <값> [개수]
```

개수를 생략하면 한 번만 쓴다. 실제 실행 결과다.

```
=> mw.l 0x40000000 0xdeadbeef
=> md 0x40000000 0x8
40000000: deadbeef 00001000 40000000 441a0000  ...........@...D
40000010: 30000000 11000000 10000000 00000000  ...0............
```

`mw.l`로 쓴 값이 다음 `md`로 그대로 확인됐다. "메모리에 쓴 값이 정말 남아있는지" 스스로 검증하는 가장 기본적인 디버깅 기법이다. `deadbeef`는 임베디드 개발에서 흔히 쓰는 "눈에 잘 띄는 테스트 값"이다.

### E.3.3 `mm`/`nm`/`cp`/`cmp`/`base`/`loop` [일반 지식, 미재현]

`md`/`mw`와 같은 `CMD_MEMORY` Kconfig 그룹에 속한 명령들이다. 29.5절이 인용한 Kconfig 도움말 원문이다(29장을 쓸 당시 소스 트리에서 확인).

```
// [발췌, 29.5절에 이미 인용됨] /tmp/u-boot-src/cmd/Kconfig
config CMD_MEMORY
	bool "md, mm, nm, mw, cp, cmp, base, loop"
```

`mm`/`nm`은 메모리를 대화형으로 수정하는 명령, `cp`는 메모리 복사, `cmp`는 두 영역 비교, `base`는 이후 `md`/`mw` 명령의 기준 주소를 지정, `loop`는 주소를 반복해서 읽는 명령으로 알려져 있다. 이름과 소속 그룹만 소스로 확인했을 뿐, 이 책 어느 로그에도 실제로 실행된 적이 없다. 문법이나 출력을 지어내지 않고 이름만 밝혀 둔다.

---

## E.4 네트워크/전송 명령

29.5절 "택배 접수대" 비유를 참고하라. 네트워크 너머의 TFTP 서버에서 파일을 받아오는 명령들이다.

### E.4.1 `dhcp` [실측]

```
dhcp
```

인자가 없다. DHCP로 IP 주소를 받고, 곧바로 DHCP 서버가 알려준 부트파일을 TFTP로 내려받는 두 단계짜리 명령이다.

`01_uboot_boot_no_kernel.log`(네트워크 장치가 아예 없던 세션)에서는 이렇게 찍혔다.

```
Net:   No ethernet found.
```

`02_uboot_tftp_autoscan.log`부터는 네트워크 장치가 붙는다.

```
Net:   eth0: virtio-net#31
```

`03_uboot_manual_md_mw_setenv_booti_panic.log`에서 손으로 직접 실행한 결과다.

```
=> dhcp
BOOTP broadcast 1
DHCP client bound to address 10.0.2.15 (3 ms)
Using virtio-net#31 device
TFTP from server 10.0.2.2; our IP address is 10.0.2.15
Filename 'Image'.
Load address: 0x40200000
Loading: *#################################################################
	 #################################################################
	 #################################################################
	 #################################################################
	 #################################################################
	 
	 18.8 MiB/s
done
Bytes transferred = 4640776 (46d008 hex)
```

`10.0.2.2`는 QEMU 자신이 흉내 내는 가상 게이트웨이이자 TFTP 서버 주소다. `Load address: 0x40200000`은 defconfig의 `CONFIG_SYS_LOAD_ADDR=0x40200000`과 정확히 일치한다(29.5절에서 확인).

### E.4.2 `tftp`(`tftpboot`) [실측]

```
tftp[boot] [주소] [파일명]
```

`tftpboot`가 정식 이름이고 `tftp`는 U-Boot가 제공하는 짧은 별칭이다. `dhcp`가 자동으로 받아준 주소 말고 다른 주소로 다시 받고 싶을 때 명시적으로 쓴다. 실제 실행 결과다.

```
=> tftp 0x40400000 Image
Using virtio-net#31 device
TFTP from server 10.0.2.2; our IP address is 10.0.2.15
Filename 'Image'.
Load address: 0x40400000
Loading: *#################################################################
	 #################################################################
	 #################################################################
	 #################################################################
	 #################################################################
	 
	 20.1 MiB/s
done
Bytes transferred = 4640776 (46d008 hex)
```

`04_uboot_full_boot_to_shell.log`를 보면 initrd를 받을 때도 같은 명령을 그대로 쓴다.

```
=> tftp 0x44400000 initramfs29.cpio.gz
Using virtio-net#31 device
TFTP from server 10.0.2.2; our IP address is 10.0.2.15
Filename 'initramfs29.cpio.gz'.
Load address: 0x44400000
Loading: *#################################################################
	 ###########################
	 22.2 MiB/s
done
Bytes transferred = 1306029 (13edad hex)
```

29.5절은 `dhcp`와 `tftpboot`이 U-Boot 내부에서 **완전히 같은 함수**(`netboot_common()`)를 프로토콜 인자만 다르게 넘겨서 쓴다는 것을 소스로 확인해 뒀다. "IP 주소를 어떻게 얻는가"만 다르고, 그 이후 "파일을 받아 메모리에 적재한다"는 핵심 동작은 완전히 같기 때문이다.

### E.4.3 `ping` [일반 지식, 미재현]

네트워크 연결을 확인하는 명령이다(`CMD_PING`). 29.5절 "참고 자료" 표에 이름만 등장한다. 이 책 실습에서 실행한 적은 없다.

### E.4.4 `loadb` [일반 지식, 미재현]

`CMD_LOADB`로 알려진, 시리얼 포트(UART)로 파일을 직접 전송받는 명령이다. 네트워크가 없는 환경에서 쓰는 대안으로 알려져 있다. 이 책 실습에서 실행한 적은 없다.

---

## E.5 부팅 명령

29.5절 "비상구로 뛰어드는 문" 비유, 31.1절의 형식 비교표가 이 절의 배경이다. `booti`/`bootm`/`bootz` 세 명령은 전부 "메모리 위 커널로 점프한다"는 같은 목적을 갖지만, **받아들이는 파일 형식이 서로 다르다.**

| 명령 | 받아들이는 형식 | 대상 아키텍처 | 이 책에서 실행 |
|---|---|---|---|
| `booti` | raw `Image`(비압축) | arm64 전용 | 예 |
| `bootm` | `uImage`(U-Boot 레거시 헤더 포함, FIT도 가능) | 아키텍처 무관 | 예 |
| `bootz` | `zImage`(압축+자체 해제 스텁) | 32비트 ARM 전용 | 아니오(매직 넘버만 소스로 확인) |

### E.5.1 `booti` [실측]

```
booti <커널 주소> [initrd 주소[:크기]] [dtb 주소]
```

initrd 인자 자리에 하이픈(`-`)을 쓰면 "initrd 없음"을 뜻한다.

**시나리오 A — initrd 없이(`03_uboot_manual_md_mw_setenv_booti_panic.log`)**

```
=> booti 0x40400000 - $fdtcontroladdr
## Flattened Device Tree blob at 5e584d90
   Booting using the fdt blob at 0x5e584d90
Working FDT set to 5e584d90
   Loading Device Tree to 000000005d47d000, end 000000005d57ffff ... OK
Working FDT set to 5d47d000

Starting kernel ...
```

이 뒤로 커널은 정상적으로 부팅한다. 하지만 initrd가 없어서 마지막에 다음과 같은 커널 패닉으로 끝난다.

```
Run /sbin/init as init process
Run /etc/init as init process
Run /bin/init as init process
Run /bin/sh as init process
Kernel panic - not syncing: No working init found.  Try passing init= option to kernel. See Linux Documentation/admin-guide/init.rst for guidance.
```

이 패닉은 실패가 아니라 **의도적으로 재현한 정직한 실습 사례**다. 29장이 "부트로더는 완벽히 성공했지만, 넘겨줄 유저 공간 프로그램이 없어서 커널이 스스로 포기한 것"이라고 설명한다. 커널은 `/sbin/init`, `/etc/init`, `/bin/init`, `/bin/sh` 순서로 네 경로를 시도한 뒤에야 패닉을 낸다. initrd가 없으니 이 네 경로 전부 존재할 수 없는 것이 당연하다.

**시나리오 B — initrd와 함께(`04_uboot_full_boot_to_shell.log`)**

```
=> booti 0x40400000 0x44400000:$initrd_size $fdtcontroladdr
## Flattened Device Tree blob at 5e584d90
   Booting using the fdt blob at 0x5e584d90
Working FDT set to 5e584d90
   Loading Ramdisk to 5d441000, end 5d57fdad ... OK
   Loading Device Tree to 000000005d33e000, end 000000005d440fff ... OK
Working FDT set to 5d33e000

Starting kernel ...
```

두 번째 인자가 `0x44400000:$initrd_size` 형태로 바뀐 것에 주목한다. "initrd가 이 주소에서 시작해서 이만큼의 크기다"라는 뜻이다. 이번에는 `Run /init as init process`까지 이어지고 셸 프롬프트에 도달한다. 두 시나리오의 차이는 "유저 공간의 첫 프로그램을 넘겨줬는가"뿐이다. E.10절에서 이 시나리오 B를 처음부터 끝까지 다시 따라간다.

> **틀리기 쉬운 곳** — `booti`는 raw `Image`만 받아들인다. `uImage`나 `zImage`를 주면 실패한다. 29·31장이 소스 코드(`arch/arm64` 부팅 규약, `booti_setup()`의 매직 넘버 검사)로 이미 확인했다. 압축된 이미지를 부팅해야 한다면 `bootm`을 쓴다.

### E.5.2 `bootm`과 `iminfo` [실측]

```
iminfo <주소>
bootm <커널 주소> [initrd 주소[:크기]] [dtb 주소]
```

`bootm`은 U-Boot 레거시 헤더(uImage)나 FIT 이미지를 부팅시키는 명령이다. `iminfo`는 그 헤더 내용을 부팅 없이 미리 확인하는 명령이다. `code/ch31/03_uimage_bootm.log`가 31.1절이 실제로 실행한 로그다.

```
=> iminfo 0x40480000

## Checking Image at 40480000 ...
   Legacy image found
   Image Name:   Linux 6.6.0 ch31 demo
   Created:      2026-09-02  12:10:33 UTC
   Image Type:   AArch64 Linux Kernel Image (uncompressed)
   Data Size:    4640776 Bytes = 4.4 MiB
   Load Address: 40400000
   Entry Point:  40400000
   Verifying Checksum ... OK
```

`Data Size: 4640776 Bytes`가 raw `Image` 파일 크기와 정확히 같다. `uImage`는 원본 `Image`를 손대지 않고 앞에 64바이트 헤더만 붙인 것이라는 31.1절의 결론과 정확히 맞아떨어진다.

이어서 같은 uImage를 실제로 부팅시켰다.

```
=> bootm 0x40480000 0x44400000:$initrd_size $fdtcontroladdr
## Booting kernel from Legacy Image at 40480000 ...
   Image Name:   Linux 6.6.0 ch31 demo
   Created:      2026-09-02  12:10:33 UTC
   Image Type:   AArch64 Linux Kernel Image (uncompressed)
   Data Size:    4640776 Bytes = 4.4 MiB
   Load Address: 40400000
   Entry Point:  40400000
   Verifying Checksum ... OK
## Flattened Device Tree blob at 5e584d90
   Booting using the fdt blob at 0x5e584d90
Working FDT set to 5e584d90
   Loading Kernel Image to 40400000
   Loading Ramdisk to 5d441000, end 5d57fdad ... OK
   Loading Device Tree to 000000005d33e000, end 000000005d440fff ... OK
Working FDT set to 5d33e000

Starting kernel ...
```

`booti`의 출력과 비교해 보면 `bootm`에는 `## Booting kernel from Legacy Image at ...` 블록과 `Loading Kernel Image to ...` 줄이 하나 더 있다. `booti`는 이미 정해진 raw 포맷을 그대로 믿고 곧장 주소로 점프하는 반면, `bootm`은 먼저 uImage 헤더를 읽고(`iminfo`와 같은 정보), 체크섬을 검증하고(`Verifying Checksum ... OK`), 그 헤더가 알려준 실제 위치로 커널을 옮겨 적재한 뒤(`Loading Kernel Image to 40400000`) 점프한다는 차이가 그대로 드러난다.

이 uImage는 이 부록 E.6절에서 재현하는 것과 똑같은 절차로 만든 것이다. 31.1절에 이미 실려 있는, 실제로 쓴 명령이다.

```
# [31.1절에 이미 실려 있는, 실제로 실행한 명령]
mkimage -A arm64 -O linux -T kernel -C none \
        -a 0x40400000 -e 0x40400000 -n "Linux 6.6.0 ch31 demo" \
        -d Image uImage
```

### E.5.3 `bootz` [일반 지식, 미재현(매직 넘버는 소스로 확인)]

```
bootz <zImage 주소> [initrd 주소[:크기]] [dtb 주소]
```

32비트 ARM의 `zImage` 형식을 부팅시키는 명령이다. 29.5절이 이 명령의 소스(`arch/arm/lib/zimage.c`의 `bootz_setup()`)를 직접 인용했다. 이를 근거로 보면, aarch64 `Image`를 주면 반드시 "zimage: Bad magic!"이라는 메시지와 함께 실패한다. 이 사실을 코드 수준에서 증명해 뒀다. `qemu_arm64_defconfig`에는 `CONFIG_CMD_BOOTZ=y`가 켜져 있다. 그래서 명령 자체는 이 책이 쓴 U-Boot 바이너리에도 존재한다.

다만 이 책 어느 로그에서도 `bootz` 명령을 실제로 U-Boot 프롬프트에서 타이핑한 적은 없다. 31.2절의 `01_arm32_zimage_boot_panic.log`는 이 `zImage`를 부팅시킨 로그다. 하지만 U-Boot의 `bootz`를 거치지 않았다. `qemu-system-arm -M virt -cpu cortex-a15` 명령으로 QEMU가 커널을 직접 실행한 것이다. 이 로그에는 U-Boot 배너 자체가 없다. 그래서 "zimage: Bad magic!" 문구는 이 책 어디에도 실측 로그로 남아 있지 않다. `bootz`가 성공했을 때의 정상 출력도 마찬가지다. 매직 넘버 검사 로직만 소스로 확실히 확인됐다. 명령 자체를 U-Boot 프롬프트에서 실행한 적은 없다는 점도 분명히 구분해서 밝혀 둔다.

### E.5.4 `go`/`run`/`source` [일반 지식, 미재현]

- `go <주소>` — 운영체제 부팅 규약을 전혀 신경 쓰지 않고 그냥 그 주소로 점프한다(`CMD_GO`). 가장 원초적인 실행 명령으로 알려져 있다.
- `run <변수 이름>` — 환경 변수에 저장된 "명령 목록" 문자열을 그대로 실행한다(`CMD_RUN`). `bootcmd` 같은 변수를 자동 실행할 때 U-Boot 내부적으로 쓰는 것과 같은 메커니즘이다.
- `source <주소>` — 메모리에 올라와 있는 U-Boot 스크립트 이미지를 실행한다(`CMD_SOURCE`).

셋 다 29.5절 "참고 자료" 표에 이름과 Kconfig 심볼만 등장한다. 이 책 실습에서 직접 실행한 적은 없다.

---

## E.6 이미지 조작 — `mkimage`/`dumpimage`(호스트 도구) [실행]

`mkimage`와 `dumpimage`는 U-Boot 프롬프트 위에서 치는 명령이 아니다. **호스트 리눅스에서 실행하는 별도의 프로그램**이다. U-Boot 소스를 빌드하면 같이 만들어지고, Debian/Ubuntu에서는 `u-boot-tools` 패키지로도 따로 설치할 수 있다. 이 세션에도 실제로 설치되어 있어서, 이 부록을 쓰면서 직접 실행해 볼 수 있었다.

```
$ which mkimage dumpimage
/usr/bin/mkimage
/usr/bin/dumpimage
$ mkimage -V
mkimage version 2025.10
$ dumpimage -V
dumpimage version 2025.10
```

앞서 밝혔듯 이 버전(2025.10)은 이 책이 QEMU에서 부팅시킨 U-Boot 2024.10과는 다른 배포판이다. 다만 uImage·FIT 형식 자체는 U-Boot 프로젝트 전체가 공유하는 표준이므로, 버전이 달라도 파일 형식은 호환된다.

### E.6.1 실측 재확인 — 이 책이 실제로 만든 uImage를 지금 다시 열어보기

이 세션에는 29·31장 실습이 실제로 썼던 파일이 그대로 남아 있다. `/tmp/tftproot/uImage_ch31`이다. 31.1절의 `iminfo` 출력과 정확히 같은 파일인지, 지금 직접 `mkimage -l`로 열어서 대조해 본다.

```
$ ls -la /tmp/tftproot/Image /tmp/tftproot/uImage_ch31
-rwxr-xr-x 1 root root 4640776 Sep  2 07:01 /tmp/tftproot/Image
-rw-r--r-- 1 root root 4640840 Sep  2 12:10 /tmp/tftproot/uImage_ch31

$ mkimage -l /tmp/tftproot/uImage_ch31
Image Name:   Linux 6.6.0 ch31 demo
Created:      Wed Sep  2 12:10:33 2026
Image Type:   AArch64 Linux Kernel Image (uncompressed)
Data Size:    4640776 Bytes = 4532.01 KiB = 4.43 MiB
Load Address: 40400000
Entry Point:  40400000
```

`Image Name`, `Created`, `Data Size`, `Load Address`, `Entry Point`가 31.1절이 U-Boot의 `iminfo` 명령으로 얻은 실측 출력과 한 글자도 다르지 않다. 다만 `Created` 시각의 표기 형식만 다르다(요일이 포함된 형식 대 `YYYY-MM-DD` 형식). 같은 uImage 헤더를, U-Boot 프롬프트의 `iminfo`로 열었을 때와 호스트 `mkimage -l`로 열었을 때 완전히 같은 값을 읽어낸다는 것을 직접 확인한 것이다. `dumpimage -l`도 똑같은 결과를 낸다.

```
$ dumpimage -l /tmp/tftproot/uImage_ch31
Image Name:   Linux 6.6.0 ch31 demo
Created:      Wed Sep  2 12:10:33 2026
Image Type:   AArch64 Linux Kernel Image (uncompressed)
Data Size:    4640776 Bytes = 4532.01 KiB = 4.43 MiB
Load Address: 40400000
Entry Point:  40400000
```

`Data Size: 4640776`이 `/tmp/tftproot/Image`의 파일 크기(4,640,776바이트)와 정확히 같고, `uImage_ch31`의 파일 크기(4,640,840바이트)와는 정확히 64바이트 차이 난다. 31.1절이 실측으로 확인한 "uImage는 Image보다 정확히 64바이트 크다"는 결론을 지금 이 세션에서 다시 한번 재확인한 것이다.

### E.6.2 실측 재확인 — uImage를 직접 다시 만들어보기

31.1절이 실제로 쓴 것과 같은 명령으로, 지금 이 세션에서 새 uImage를 하나 만들어본다.

```
$ mkimage -A arm64 -O linux -T kernel -C none \
    -a 0x40400000 -e 0x40400000 -n "appendix_e test" \
    -d /tmp/tftproot/Image my_uimage.img
Image Name:   appendix_e test
Created:      Thu Sep 10 06:31:49 2026
Image Type:   AArch64 Linux Kernel Image (uncompressed)
Data Size:    4640776 Bytes = 4532.01 KiB = 4.43 MiB
Load Address: 40400000
Entry Point:  40400000

$ ls -la /tmp/tftproot/Image my_uimage.img
-rwxr-xr-x 1 root root 4640776 Sep  2 07:01 /tmp/tftproot/Image
-rw-r--r-- 1 root root 4640840 Sep 10 06:31 my_uimage.img
```

`4640840 - 4640776 = 64`. 이번에도 정확히 64바이트 차이가 난다. 31장이 `struct legacy_img_hdr`의 필드를 하나하나 더해서 계산해 둔 "28 + 4 + 32 = 64바이트"라는 결론과 실측 결과가 이번에도 정확히 들어맞는다.

각 옵션의 뜻은 이렇다.

| 옵션 | 뜻 |
|---|---|
| `-A arm64` | 대상 아키텍처(Architecture) |
| `-O linux` | 대상 운영체제(OS) |
| `-T kernel` | 이미지 종류(Type) — 커널 이미지 |
| `-C none` | 압축 방식(Compression) — 압축 안 함 |
| `-a <주소>` | 적재 주소(Load Address) |
| `-e <주소>` | 진입 주소(Entry Point) |
| `-n "이름"` | 이미지 이름(최대 31자, 널 종료 문자를 포함해 32바이트 필드) |
| `-d <파일>` | 헤더를 붙일 원본 데이터 파일 |

### E.6.3 실행 — FIT 이미지를 실제로 만들고, 열어보고, 다시 꺼내보기

31.1절은 FIT(Flattened Image Tree) 이미지를 개념으로만 소개했다. `.its` 예시 파일을 보여줬지만, 이 책 어느 로그에도 FIT 이미지를 실제로 만들어 본 기록은 없었다(31장 본문이 직접 "FIT은 개념 설명 대상이고, 실측 로그로 뒷받침한 것은 uImage 쪽"이라고 밝혀 뒀다). 이 부록에서는 이 세션에 실제로 남아 있는 진짜 파일들로 FIT 이미지를 **직접 만들어서 그 한계를 메운다.**

재료는 두 가지다. 하나는 이 책의 U-Boot 실습이 실제로 TFTP로 내려받았던 `Image`(`/tmp/tftproot/Image`)다. 다른 하나는 62장(디바이스 트리 심화) 실습이 실제로 만든 dtb 파일(`/tmp/mods69/virt69_full_new.dtb`)이다.

```
$ file /tmp/mods69/virt69_full_new.dtb
/tmp/mods69/virt69_full_new.dtb: Device Tree Blob version 17, size=9357,
boot CPU=0, string block size=525, DT structure block size=8776
```

`.its` 소스 파일을 직접 작성했다(31.1절의 `mini_kernel.its` 예시와 같은 문법이다).

```dts
/* appendix_e.its — 이 부록에서 실제로 작성하고 컴파일한 FIT 이미지 소스 */
/dts-v1/;

/ {
	description = "부록E 데모용 FIT 이미지 - 실제 Image + 실제 dtb";
	#address-cells = <1>;

	images {
		kernel-1 {
			description = "ch29/31에서 실제로 쓴 arm64 Image";
			data = /incbin/("/tmp/tftproot/Image");
			type = "kernel";
			arch = "arm64";
			os = "linux";
			compression = "none";
			load = <0x40400000>;
			entry = <0x40400000>;
		};
		fdt-1 {
			description = "62장 실습에서 만든 실제 dtb (virt69_full_new.dtb)";
			data = /incbin/("/tmp/mods69/virt69_full_new.dtb");
			type = "flat_dt";
			arch = "arm64";
			compression = "none";
		};
	};

	configurations {
		default = "conf-1";
		conf-1 {
			description = "부록E 데모 구성 1";
			kernel = "kernel-1";
			fdt = "fdt-1";
		};
	};
};
```

31.1절이 이미 짚었듯 `.its` 문법은 30장에서 배운 디바이스 트리 문법 그대로다. `mkimage -f`로 컴파일한다.

```
$ mkimage -f appendix_e.its appendix_e.itb
FIT description: 부록E 데모용 FIT 이미지 - 실제 Image + 실제 dtb
Created:         Thu Sep 10 06:31:36 2026
 Image 0 (kernel-1)
  Description:  ch29/31에서 실제로 쓴 arm64 Image
  Created:      Thu Sep 10 06:31:36 2026
  Type:         Kernel Image
  Compression:  uncompressed
  Data Size:    4640776 Bytes = 4532.01 KiB = 4.43 MiB
  Architecture: AArch64
  OS:           Linux
  Load Address: 0x40400000
  Entry Point:  0x40400000
 Image 1 (fdt-1)
  Description:  62장 실습에서 만든 실제 dtb (virt69_full_new.dtb)
  Created:      Thu Sep 10 06:31:36 2026
  Type:         Flat Device Tree
  Compression:  uncompressed
  Data Size:    9357 Bytes = 9.14 KiB = 0.01 MiB
  Architecture: AArch64
 Default Configuration: 'conf-1'
 Configuration 0 (conf-1)
  Description:  부록E 데모 구성 1
  Kernel:       kernel-1
  FDT:          fdt-1

$ ls -la appendix_e.itb
-rw-r--r-- 1 root root 4651919 Sep 10 06:31 appendix_e.itb
```

컴파일이 실제로 성공했다. `mkimage -f`가 `dtc`(Device Tree Compiler)를 내부적으로 호출한다고 31.1절이 설명했다. 그 말대로, 커널 4,640,776바이트와 dtb 9,357바이트를 하나의 `.itb` 파일 안에 실제로 묶어 넣었다. 그 파일 크기는 4,651,919바이트다. `mkimage -l`은 uImage뿐 아니라 FIT 이미지도 똑같이 열어본다. 위 출력은 `mkimage -f`가 만든 직후 스스로 요약해서 보여준 내용이다. `mkimage -l appendix_e.itb`로 나중에 다시 열어봐도 완전히 같은 내용이 나온다.

이번엔 `dumpimage`로 FIT 안에 묶여 있던 dtb를 다시 꺼내서, 원본과 바이트 단위로 똑같은지 확인해 본다.

```
$ dumpimage -T flat_dt -p 1 -o extracted.dtb appendix_e.itb
Extracted:
 Image 1 (fdt-1)
  Description:  62장 실습에서 만든 실제 dtb (virt69_full_new.dtb)
  Created:      Thu Sep 10 06:31:36 2026
  Type:         Flat Device Tree
  Compression:  uncompressed
  Data Size:    9357 Bytes = 9.14 KiB = 0.01 MiB
  Architecture: AArch64

$ cmp extracted.dtb /tmp/mods69/virt69_full_new.dtb && echo "IDENTICAL to original dtb"
IDENTICAL to original dtb
```

`cmp`가 차이를 전혀 찾지 못했다. FIT 이미지 안에 담겨 있던 dtb를 꺼낸 것이 62장이 원래 만들었던 그 dtb 파일과 **바이트 단위로 완전히 같다**는 뜻이다. 31.1절이 "FIT은 여러 이미지를 하나의 디바이스 트리 구조 안에 묶어 넣고, 원본을 전혀 손상시키지 않는다"고 설명한 내용을, 이 부록에서 실제로 만들고 뜯어보며 다시 검증한 것이다.

> **왜 이 실험이 "우연히 성공한 것"이 아닌가** — `mkimage -f`는 `.its` 파일을 파싱하다가 문법이 틀리거나 파일 경로가 없으면 그 자리에서 즉시 에러를 낸다. 위 출력이 에러 없이 완주됐고, `Data Size: 4640776`과 `9357`이 원본 파일 크기와 정확히 일치했고, 마지막으로 `dumpimage`로 꺼낸 dtb가 `cmp`로 바이트 단위 동일함까지 확인됐다. 세 단계 모두 통과했다는 것은 이 FIT 이미지가 U-Boot가 실제로 파싱할 수 있는 올바른 형식으로 만들어졌다는 뜻이다(다만 QEMU U-Boot 위에서 이 `.itb`를 `bootm`으로 실제로 부팅시켜 보지는 않았다 — 그 부분은 여전히 미재현이다).

### E.6.4 `mkimage`/`dumpimage` 사용법 원문과 지원 이미지 형식 [실행]

옵션을 잘못 주면 두 도구는 실제 사용법을 화면에 출력한다. 그대로 옮긴다.

```
$ mkimage -h
mkimage: invalid option -- 'h'
Error: Invalid option
Usage: mkimage [-T type] -l image
          -l ==> list image header information
          -T ==> parse image file as 'type'
          -q ==> quiet
       mkimage [-x] -A arch -O os -T type -C comp -a addr -e ep -n name -d data_file[:data_file...] image
          -A ==> set architecture to 'arch'
          -O ==> set operating system to 'os'
          -T ==> set image type to 'type'
          -C ==> set compression type 'comp'
          -a ==> set load address to 'addr' (hex)
          -e ==> set entry point to 'ep' (hex)
          -n ==> set image name to 'name'
          -d ==> use image data from 'datafile'
       mkimage [-D dtc_options] [-f fit-image.its|-f auto|-f auto-conf|-F] [-b <dtb> [-b <dtb>]] [-E] [-B size] [-i <ramdisk.cpio.gz>] fit-image
          -D => set all options for device tree compiler
          -f => input filename for FIT source
       mkimage -V ==> print version information and exit
```

전체 옵션 목록은 위 실행 결과의 일부만 옮긴 것이다. `-l`은 헤더 조회 기능이다. `-A`/`-O`/`-T`/`-C`/`-a`/`-e`/`-n`/`-d` 조합은 레거시 uImage를 생성한다. `-f`는 FIT 이미지를 생성한다. 이 세 가지 쓰임새로 나뉜다는 것이 이 출력 자체로 드러난다.

```
$ dumpimage -h
Usage: dumpimage [-T type] -l image
          -l ==> list image header information
       dumpimage [-T type] [-p position] [-o outfile] image
          -T ==> declare image type as 'type'
          -p ==> 'position' (starting at 0) of the component to extract from image
          -o ==> extract component to file 'outfile'
```

`mkimage -T list`는 이 도구가 인식하는 이미지 종류 전체를 보여준다. 이 부록이 쓴 `kernel`(레거시 커널 이미지), `flat_dt`(디바이스 트리)를 포함해 특정 SoC 전용 부트 이미지까지 다양하다. 이 책의 실습과 직접 관련된 항목만 추려서 옮긴다.

| `-T` 값 | 설명 |
|---|---|
| `kernel` | 커널 이미지(이 부록 E.6.2에서 실제로 사용) |
| `flat_dt` | 평탄화된 디바이스 트리(30장, 이 부록 E.6.3에서 실제로 사용) |
| `ramdisk` | 램디스크 이미지 |
| `multi` | 여러 이미지를 하나로 묶은 것(레거시 방식, FIT 이전) |
| `script` | U-Boot 스크립트 이미지(`source` 명령이 실행하는 그 형식) |
| `fdt_legacy` | 디바이스 트리를 포함한 레거시 이미지 |

전체 목록은 훨씬 길고, 대부분 특정 SoC 벤더(NXP, Rockchip, Xilinx 등) 전용 부트 이미지 형식이다. 이 책의 범위를 벗어나므로 옮기지 않는다.

---

## E.7 저장장치 명령 [일반 지식, 미재현]

29장이 실제로 인용한 `qemu_arm64_defconfig` 전문에 결정적인 증거가 하나 있다.

```
// [29.4절에 이미 인용됨] /tmp/u-boot-src/configs/qemu_arm64_defconfig (발췌)
# CONFIG_MMC is not set
```

**이 책의 U-Boot 바이너리에는 애초에 `mmc` 명령이 빌드되어 있지 않다.** MMC(SD카드/eMMC 인터페이스) 자체를 이 defconfig가 끈 것이다. 그러니 `mmc`나 그것을 전제로 하는 `fatload mmc ...` 같은 명령을 이 책의 QEMU 실습 환경에서 실행하는 것 자체가 애초에 불가능했다. 다른 아무 보드용 defconfig(예: 라즈베리 파이용)였다면 사정이 달랐을 것이다.

### E.7.1 `mmc` [일반 지식, 미재현]

`CMD_MMC`로 알려진, SD카드/eMMC를 다루는 명령이다. `mmc info`, `mmc list`, `mmc part` 같은 하위 형태로 알려져 있다. 이 책 실습 환경에는 아예 존재하지 않는 명령이다.

### E.7.2 `fatls`/`fatload`, `ext4ls`/`ext4load` [일반 지식, 미재현]

FAT/EXT4 파일시스템 위의 파일을 나열하거나 메모리로 읽어오는 명령들로 알려져 있다. 일반적으로 `fatload <인터페이스> <장치:파티션> <주소> <파일명>` 형태로 쓰인다고 알려져 있다. 이 책 실습은 저장장치가 아니라 네트워크(TFTP)로 파일을 받았으므로, 이 명령들을 실행할 이유 자체가 없었다. 실행 로그도 없다.

### E.7.3 `part`/`gpt` [일반 지식, 미재현]

`CMD_PART`/`CMD_GPT`로 알려진, 파티션 테이블을 다루는 명령이다. 6부에서 배울 저장 장치·파일시스템 개념과 연결된다. 이 책 실습에서 실행한 적은 없다.

---

## E.8 디바이스 트리 명령 [일반 지식, 미재현]

```
fdt addr <주소>
fdt print [경로]
fdt list [경로]
```

U-Boot가 메모리 위의 디바이스 트리 블롭(FDT)을 직접 조회·수정하는 명령들로 알려져 있다. `fdt addr`로 다룰 FDT의 주소를 지정하는 형태로 알려져 있다. 그 뒤 `fdt print`로 그 안의 노드나 속성을 출력한다.

이 책이 이 명령 자체를 실행한 적은 없다. 다만 **디바이스 트리 주소 값 자체는 실측으로 확실히 확인해** 뒀다. `printenv fdtcontroladdr`(E.2.1절)이 실제로 보여준 `5e584d90`이라는 주소가 있다. 만약 `fdt addr $fdtcontroladdr`를 실행했다면, 다뤘을 바로 그 FDT가 이 주소다. 30장 전체가 이 FDT의 내용(어떤 장치가 어디에 있는지)을 디바이스 트리 문법 관점에서 설명한다. `fdt` 명령 자체의 실행 로그가 없다는 점과, 그 명령이 다뤘을 주소 값 자체는 실측으로 확인돼 있다는 점은 구분된다. 이 부록은 그 둘을 분명히 구분해서 밝혀 둔다.

---

## E.9 그 외 명령 — 기타 도구들

29.5절 "참고 자료" 표에 이미 정리된 명령들이다. 실제 `cmd/Kconfig`를 세어 보면 `config CMD_`로 시작하는 항목이 **282개**나 된다고 29장이 밝혀 뒀다(29장을 쓸 당시 소스 트리를 직접 세어 확인). 이 책 다섯 로그가 실제로 쓴 명령은 그중 일부뿐이다.

| 명령 | Kconfig 심볼 | 무엇을 하는가 | 실측 |
|---|---|---|---|
| `echo` | `CMD_ECHO` | 문자열 출력(셸 스크립팅 필수) | 아니오 |
| `itest` | `CMD_ITEST` | 정수 비교(조건문 스크립팅 필수) | 아니오 |
| `sleep` | `CMD_SLEEP` | 지정한 시간만큼 대기 | 아니오 |
| `coninfo` | `CMD_CONSOLE` | 현재 콘솔 장치 정보 확인 | 아니오 |
| `usb` | `CMD_USB` | USB 버스 스캔 및 장치 목록 | 자동 스캔 메시지만(아래 참고) |
| `i2c` | `CMD_I2C` | I2C 버스로 센서 등과 통신(5부 드라이버 장들과 연결) | 아니오 |
| `gpio` | `CMD_GPIO` | GPIO 핀 제어 | 아니오 |
| `led` | `CMD_LED` | LED 장치 제어 | 아니오 |
| `poweroff` | `CMD_POWEROFF` | 시스템 종료 | 아니오 |

`usb` **명령**을 직접 실행한 적은 없다. 다만 U-Boot가 **부팅 과정에서 자동으로** USB를 스캔하면서 남긴 메시지는 다섯 로그 전부에 실제로 찍혀 있다.

```
No USB controllers found
starting USB...
No USB controllers found
```

이 메시지는 `usb` 명령의 출력이 아니라, U-Boot가 초기화 단계에서 자동으로 호출하는 USB 스캔 루틴의 출력이다. `qemu-system-aarch64 -M virt`에는 애초에 USB 컨트롤러 장치를 붙이지 않았다. 그래서 매번 "없다"고 보고한다. 29.2절이 이 메시지의 정확한 출처를 소스 코드로 이미 확인해 뒀다.

---

## E.10 캡스톤 — 이 책이 실제로 본 전체 U-Boot 세션

`04_uboot_full_boot_to_shell.log`는 이 책이 **전원 인가부터 셸 프롬프트까지** 한 번도 끊기지 않고 끝까지 성공시킨 유일한 완주 기록이다. 이 부록에서 다룬 명령 대부분이 한 세션 안에 순서대로 등장한다. 처음부터 끝까지 한 줄씩 표시한다.

**1. 부팅 배너 — 하드웨어 초기화 완료**

```
U-Boot 2024.10 (Sep 02 2026 - 07:00:02 +0000)

DRAM:  512 MiB
Core:  51 devices, 14 uclasses, devicetree: board
Flash: 64 MiB
Loading Environment from Flash... *** Warning - bad CRC, using default environment
```

`DRAM: 512 MiB`는 QEMU에 `-m 512M`으로 지정한 값과 일치한다. `Flash: 64 MiB`는 defconfig의 `CONFIG_SYS_MAX_FLASH_BANKS=2`, `CONFIG_SYS_MAX_FLASH_SECT=256` 등 플래시 관련 설정의 결과다(29.2절에서 이미 그 계산을 확인했다). "bad CRC" 경고는 E.2.3절에서 설명한 대로 `saveenv`를 한 번도 실행하지 않았다는 정직한 증거다.

**2. 콘솔·네트워크 장치 인식**

```
In:    serial,usbkbd
Out:   serial,vidconsole
Err:   serial,vidconsole
No USB controllers found
Net:   eth0: virtio-net#31
starting USB...
No USB controllers found
```

E.9절에서 설명한 자동 USB 스캔이 여기서도 그대로 반복된다. `virtio-net#31`은 E.4절에서 쓸 네트워크 장치다.

**3. 자동 부팅 카운트다운을 멈추고 프롬프트로 진입**

```
Hit any key to stop autoboot:  2  0
```

이 순간 아무 키나 누르면 U-Boot의 자동 부팅(`bootcmd` 실행)을 멈추고 `=>` 프롬프트로 들어간다. 이 뒤부터가 사람이 직접(또는 이를 흉내 낸 `expect` 스크립트가) 입력한 명령이다.

**4. 네트워크로 커널과 initrd를 받는다(E.4절)**

```
=> dhcp
BOOTP broadcast 1
DHCP client bound to address 10.0.2.15 (2 ms)
Using virtio-net#31 device
TFTP from server 10.0.2.2; our IP address is 10.0.2.15
Filename 'Image'.
Load address: 0x40200000
...
Bytes transferred = 4640776 (46d008 hex)
=> tftp 0x40400000 Image
...
Bytes transferred = 4640776 (46d008 hex)
=> tftp 0x44400000 initramfs29.cpio.gz
...
Bytes transferred = 1306029 (13edad hex)
```

`dhcp`로 일단 자동 위치(`0x40200000`)에 커널을 받고, 그 뒤 `booti`에 쓸 주소(`0x40400000`)로 다시 명시적으로 받는다. 그다음 initrd를 `0x44400000`에 받는다.

**5. 받은 크기를 환경 변수로 옮기고 커널로 점프한다(E.2·E.5절)**

```
=> printenv filesize
filesize=13edad
=> setenv initrd_size $filesize
=> booti 0x40400000 0x44400000:$initrd_size $fdtcontroladdr
```

`filesize`는 방금 받은 `initramfs29.cpio.gz`의 크기다. 이 값을 `initrd_size`라는 이름으로 옮겨서, `booti`의 두 번째 인자(`0x44400000:$initrd_size`)에 그대로 쓴다.

**6. U-Boot가 커널에 제어권을 넘기는 순간**

```
## Flattened Device Tree blob at 5e584d90
   Booting using the fdt blob at 0x5e584d90
Working FDT set to 5e584d90
   Loading Ramdisk to 5d441000, end 5d57fdad ... OK
   Loading Device Tree to 000000005d33e000, end 000000005d440fff ... OK
Working FDT set to 5d33e000

Starting kernel ...
```

`Starting kernel ...` 이후로는 U-Boot의 코드가 아니라 리눅스 커널의 코드가 화면에 글자를 찍는다. 여기서부터는 31장의 영역이다.

**7. 커널 부팅과 initramfs 전개**

```
Booting Linux on physical CPU 0x0000000000 [0x410fd083]
Linux version 6.6.0 (root@vm) (aarch64-linux-gnu-gcc ...) #7 SMP Thu Aug 27 00:13:19 UTC 2026
...
psci: probing for conduit method from DT.
psci: PSCIv1.1 detected in firmware.
...
Unpacking initramfs...
...
Freeing initrd memory: 1272K
...
Freeing unused kernel memory: 448K
Run /init as init process
```

`Unpacking initramfs...`와 `Freeing initrd memory: 1272K`는 시나리오 A(initrd 없음, E.5.1절)에는 없던 줄이다. `Run /init as init process`까지 도달한 것이 initrd가 있었기 때문에 갈라진 결과다.

**8. 유저 공간 진입 — 부트로더가 넘겨준 커널이, 유저 공간까지 완주했다**

```
=== 29장: U
===REACHED_CH29_INIT===
-Boot가 booti로 넘겨준 커널이 실제로 이 init까지 도달했다 ===
안녕, 29장! 부트로더->커널->유저공간 체인이 실제로 완주됐다.

/bin/sh: can't access tty; job control turned off
~ # cat /proc/cmdline

~ #
```

이 어색하게 줄이 끊긴 문자열(`=== 29장: U` 다음 줄에 `-Boot가 ...`로 이어지는 것)은 편집 실수가 아니다. `expect` 스크립트가 화면 출력 중간에 `===REACHED_CH29_INIT===`라는 표식을 찾아 캡처하는 순간이 있었다. 마침 그 표식이 원래 한 줄이었던 문자열의 한가운데를 가로질러 찍히고 있었다. 29장 본문이 이미 이 현상을 그대로 정직하게 옮겨 뒀다. 이 init 스크립트(29.8절의 `[예제 29-13]`)가 직접 `echo`로 찍은 인사말이다. 마지막 줄 `cat /proc/cmdline`이 빈 줄을 출력하는 이유도 29.8절이 설명해 둔 대로다. `bootm`/`booti`를 실행하기 전에 `setenv bootargs ...`를 한 번도 하지 않았다. 그래서 커널에 전달된 커맨드라인 자체가 애초에 빈 문자열이었다.

**전원 인가 → 하드웨어 초기화 → 네트워크로 커널·initrd 수신 → `booti`로 커널 점프 → 커널 자체 초기화 → `/init` 실행 → 셸 프롬프트**로 이어졌다. 이 부록이 다룬 명령 대부분이 한 세션 안에 순서대로 등장하는 것을 확인했다. 이 로그 하나가 29~32장 전체(부트로더·디바이스 트리·커널 이미지·유저 공간)를 관통하는 뼈대라고 봐도 된다.

---

## E.11 정직 고백 — 이 부록에서 확인하지 못한 것

이 부록은 다음 명령들을 이 책의 실습 환경에서 직접 실행한 적이 없다. 이름과 일반적으로 알려진 동작만 적어 뒀다. 구체적인 출력값이나 에러 메시지는 지어내지 않았다.

- `askenv`
- `mm`/`nm`/`cp`/`cmp`/`base`/`loop`(메모리 명령 그룹의 나머지)
- `ping`, `loadb`
- `bootz`(매직 넘버 검사 로직만 소스로 확인됨. 명령 자체를 U-Boot 프롬프트에서 실행한 적은 없다)
- `go`, `run`, `source`
- `mmc`(이 책이 쓴 defconfig에서 애초에 꺼져 있다는 것은 확인함)
- `fatls`/`fatload`, `ext4ls`/`ext4load`, `part`/`gpt`
- `fdt addr`/`fdt print`/`fdt list`(이 명령이 다뤘을 주소 값 자체는 `printenv fdtcontroladdr`로 실측 확인됨)
- `echo`, `itest`, `sleep`, `coninfo`, `i2c`, `gpio`, `led`, `poweroff`

또한 이 부록 E.6.3절에서 FIT 이미지(`appendix_e.itb`)를 실제로 만들었다. 이 이미지는 **호스트의 `mkimage -f`/`dumpimage`로 만들고 열어본 것**이다. QEMU 위의 U-Boot 2024.10에서 `bootm`으로 실제로 부팅시켜 보지는 않았다. 이미지 자체가 올바르게 만들어졌다는 것(파싱 성공, 크기 일치, 추출한 dtb가 원본과 바이트 단위로 동일)까지는 확인했다. 하지만 "이 FIT을 QEMU U-Boot가 실제로 부팅에 성공한다"는 것까지는 확인하지 못했다.

반대로 이 부록이 실측(로그) 또는 실행(이 세션에서 직접 실행)으로 확실히 확인한 것은 다음과 같다.

- `printenv`, `setenv`(E.2)
- `md`, `mw`(E.3)
- `dhcp`, `tftp`/`tftpboot`(E.4)
- `booti`(initrd 있는 경우와 없는 경우 둘 다), `bootm`, `iminfo`(E.5)
- `mkimage`, `dumpimage`(호스트 도구, uImage와 FIT 둘 다 직접 제작·조회·추출까지 실행, E.6)
- `saveenv`/`env` 하위 명령은 U-Boot 소스(29장이 이미 인용)로는 확인했으나, 이 책 실습에서 직접 실행한 적은 없다(E.2.3)

이 목록 자체가 이 부록의 결론이다. **U-Boot 명령어는 282개나 된다.** 이 책이 실제로 손으로 만져보고 검증한 것은 그중 극히 일부다. 나머지는 정직하게 "일반 지식"이라고 밝혀 뒀다. 실무에서 새로운 보드를 만나면, 이 부록에서 다루지 못한 나머지 명령들도 하나씩 직접 실행해 보면서 익히게 될 것이다. 그것이 이 책 29장이 처음부터 강조한 태도다. "지어내지 않고 실측한다"는 그 태도를 U-Boot 명령어 하나하나에도 그대로 적용하는 길이다.

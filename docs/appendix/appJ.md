---
title: "부록J JTAG 디버거 설정 예 (BDI-2000·OpenOCD)"
appendixLetter: "J"
prevTitle: "부록I 오픈소스 라이선스 원문 요약 (GPLv2·GPLv3·MIT·Apache 2.0)"
prevLink: "/appendix/appI"
nextTitle: "부록K 12살을 위한 용어 사전 300개"
nextLink: "/appendix/appK"
---
## 이 부록을 읽는 법

**이 부록은 찾아보는 책이**다. 87장(하드웨어 지원 디버깅)은 JTAG가 왜 소프트웨어 없이도 동작하는지, TAP 상태 기계가 어떻게 생겼는지, ARM 디버그 아키텍처가 무엇인지를 처음부터 끝까지 이야기로 풀어냈다. 88장(원격 디버깅)은 그 JTAG 연결이 GDB 원격 시리얼 프로토콜(RSP)과 어떻게 만나는지 통합했다. 이 부록은 그 두 장에서 이미 배운 원리를 **"지금 당장 보드 앞에 앉았을 때 어떤 설정 파일을 써야 하는가"** 라는 실전 질문에 맞춰 다시 정리한 것이다. 개념을 다시 설명하지 않는다. 대신 실제 설정 파일 이름, 실제 명령줄, 실제 실행 결과를 한곳에 모아 놓았다.

이 부록이 87장과 다른 점은 두 가지다. 첫째, 87장은 라즈베리 파이(BCM2837·BCM2711) 한 계열에 깊이 파고들었다. 이 부록은 그 위에 **라즈베리 파이 피코(RP2040)·STM32·i.MX·Zynq 계열**까지 다룬다. 실제 배포판에 들어있는 설정 파일을 넓게 훑는다. 그래서 "내 보드가 어느 계열이면 어느 파일부터 열어봐야 하는가"를 빠르게 찾을 수 있게 한다. 둘째, 87장은 `dummy` 어댑터 실험(87-8)을 했다. 이 실험은 "어댑터는 있다고 치고, TAP 프로토콜 자체가 어디서 막히는가"를 보여줬다. 이 부록은 그보다 한 단계 앞선 지점을 다룬다. 즉 **실제 어댑터 드라이버(J-Link·CMSIS-DAP·FTDI)가 USB 장치 자체를 찾는 단계에서 무엇을 남기는가**를 새로 실측했다.

**증거 표시 방법은 87장·부록E·부록F와 같은 원칙을 따른다.**

- **[실측]** — 이 세션에서 실제로 실행해서 나온 출력이다. 지어낸 줄은 한 글자도 없다. 로그 원본은 `code/appJ/` 아래에 저장했다.
- **[일반 지식]** — OpenOCD 공식 매뉴얼(`/usr/share/info/openocd.info-*`, 이 컨테이너에 실제로 설치된 0.12.0판 문서)에 안정적으로 문서화된 내용이거나, GDB 원격 디버깅처럼 수십 년간 바뀌지 않은 업계 표준 절차다. 이 세션에서 다시 실행해 확인하지는 않았지만, 근거 문서를 명시한다.
- **[비검증 예시]** — Abatron BDI-2000처럼 이 샌드박스에 존재할 수 없는 상용 하드웨어와 관련된 내용이다. 일반적으로 알려진 구조만 설명하고, 구체적인 설정 줄은 "실제 장비로 검증하지 않은 예시"라고 반드시 밝힌다.

| 이 부록에서 재사용하는 근거 | 출처 |
|---|---|
| JTAG 원리, TAP 상태 기계, ADIv5/ADIv6, ROM 테이블 | 87.1절 — 이 부록에서는 다시 설명하지 않는다 |
| BDI-2000·OpenOCD·TRACE32 개념 비교, `bcm2711.cfg`/`bcm2837.cfg` 전체 해설 | 87.2절 — 이 부록 J.6·J.7절이 요약해서 재인용한다 |
| 하드웨어 브레이크포인트·워치포인트, CoreSight | 87.3절 |
| 부트로더 이전 단계, `reset-init` 이벤트 | 87.4절 |
| 라즈베리 파이 배선·`reset_config`·`bcm2835gpio` | 87.5절 |
| GDB 기초(`break`·`watch`·`step`) | 83장 |
| GDB 원격 시리얼 프로토콜(RSP)과 JTAG의 관계 | 88.5절 |

---

## J.1 이 부록이 다루는 범위 — 정직한 한계

87장이 이미 밝힌 한계를 이 부록도 그대로 이어받는다. **이 컨테이너에는 물리적인 USB 포트도, JTAG 어댑터도, 디버깅할 실제 칩도 없**다. 이 부록에서 "실측"이라고 표시한 모든 내용은 다음 두 가지 중 하나다.

1. OpenOCD 배포판에 실제로 들어있는 설정 파일을 그대로 읽은 것
2. 하드웨어가 없는 상태에서 OpenOCD·GDB를 실제로 실행해서, "정확히 어디서 멈추는가"까지 확인한 것

아래 표는 이 부록이 실제로 한 것과 못 한 것을 미리 밝힌다.

| 항목 | 이 부록에서 실제로 했는가 | 근거 |
|---|---|---|
| RP2040(라즈베리 파이 피코) 실제 설정 파일 확인 | **했다** | J.2절 — `target/rp2040.cfg`, `board/pico-debug.cfg` 전문 |
| 실제 인터페이스 드라이버(jlink·cmsis-dap·ftdi)로 "USB 장치 없음" 실패까지 실행 | **했다** | J.3절 — 세 가지 서로 다른 실패 로그 실측 |
| `dummy` 어댑터가 SWD 타깃(RP2040)에서는 87장의 JTAG 타깃과 다르게 실패한다는 것 확인 | **했다** | J.3절 |
| GDB가 열려 있지 않은 포트 3333에 접속을 시도할 때의 실제 반응 확인 | **했다** | J.5절 |
| OpenOCD 공식 매뉴얼로 명령어 문법(`flash write_image`, `halt`, `reg` 등) 원문 재확인 | **했다** | J.4절 |
| 실제 J-Link·CMSIS-DAP·FTDI 어댑터를 물리적으로 연결해서 진짜 칩과 통신 | **못 했다** | 물리 하드웨어 부재. J.1·J.3절에서 명확히 선을 그음 |
| BDI-2000 실기 조작, 공식 매뉴얼 원문 재확인 | **못 했다** | 상용 하드웨어이며 이 세션에서는 매뉴얼 원문 접근 불가. J.6절에서 일반 지식으로만 서술하고 예시는 비검증으로 표시 |
| TRACE32 관련 내용 | **다루지 않는다** | 이 부록의 제목(BDI-2000·OpenOCD)에 포함되지 않음. TRACE32는 87.2절 참고 |

---

## J.2 OpenOCD 설정 파일 카탈로그 — 실제 배포판 훑어보기

### 3단 구조 요약 (87.2절 재확인)

OpenOCD 설정 파일은 세 층으로 나뉜다. 이 구조 자체는 87.2절(실측 87-83, 87-84)에서 이미 매뉴얼 원문으로 확인했다. 그래서 여기서는 표로만 다시 정리한다.

| 층 | 디렉터리 | 대응하는 것 | 예시(이 부록에서 다룰 것) |
|---|---|---|---|
| interface | `interface/*.cfg` | JTAG/SWD 신호를 만드는 어댑터(동글) | `jlink.cfg`, `cmsis-dap.cfg`, `ftdi/olimex-arm-usb-tiny-h.cfg` |
| target | `target/*.cfg` | CPU 칩 하나(코어 개수·IDCODE·디버그 레지스터 주소 포함) | `bcm2711.cfg`(87장), `rp2040.cfg`(이 부록에서 새로 확인) |
| board | `board/*.cfg` | 완제품 보드(리셋 배선 등 보드 고유 사정을 얹음) | `rpi4b.cfg`(87장), `pico-debug.cfg`(이 부록) |

::: details 실측 로그 — 펼쳐서 실제 출력 보기

```
[실측 J-1] 이 컨테이너에 실제로 설치된 OpenOCD 0.12.0의 설정 파일 개수
// [실측] code/appJ/05_script_inventory.log
$ find /usr/share/openocd/scripts/interface -name "*.cfg" | wc -l
136
$ find /usr/share/openocd/scripts/target -name "*.cfg" | wc -l
306
$ find /usr/share/openocd/scripts/board -name "*.cfg" | wc -l
379
```

:::

interface 136개, target 306개, board 379개다. 합쳐서 821개의 설정 파일이 이미 이 패키지 하나에 들어있다. 87.2절에서 이야기한 "전 세계 개발자들이 기여해 쌓아온 결과물"이라는 말이 숫자로 확인된다.

### 이 책의 보드 계열과 관련된 실제 target 파일 — 빠르게 찾기

::: details 실측 로그 — 펼쳐서 실제 출력 보기

```
[실측 J-2] 이 책이 다뤄온 칩 계열과 관련된 target 설정 파일 실물 목록
// [실측] code/appJ/05_script_inventory.log
$ ls /usr/share/openocd/scripts/target/ | grep -iE "bcm27|bcm28|rp2040|stm32|imx|zynq"
bcm2711.cfg   bcm281xx.cfg   bcm2835.cfg   bcm2836.cfg   bcm2837.cfg
imx.cfg imx21.cfg imx25.cfg imx27.cfg imx28.cfg imx31.cfg imx35.cfg
imx51.cfg imx53.cfg imx6.cfg imx6sx.cfg imx6ul.cfg imx7.cfg imx7ulp.cfg
imx8m.cfg imx8qm.cfg
rp2040-core0.cfg   rp2040.cfg
stm32f0x.cfg stm32f1x.cfg stm32f2x.cfg stm32f3x.cfg stm32f4x.cfg
stm32f7x.cfg stm32g0x.cfg stm32g4x.cfg stm32h7x.cfg stm32h7x_dual_bank.cfg
stm32l0.cfg stm32l0_dual_bank.cfg stm32l1.cfg stm32l1x_dual_bank.cfg
stm32l4x.cfg stm32l5x.cfg stm32mp13x.cfg stm32mp15x.cfg stm32u5x.cfg
stm32w108xx.cfg stm32wbx.cfg stm32wlx.cfg stm32x5x_common.cfg stm32xl.cfg
xilinx_zynqmp.cfg   zynq_7000.cfg
```

:::

이 목록을 보드 계열별로 정리하면 다음과 같은 "찾아보기" 표가 된다. 독자가 실제로 손에 들고 있는 보드가 무엇이냐에 따라 이 표에서 바로 시작할 파일을 고르면 된다.

| 손에 든 보드/칩이... | 열어볼 target 파일 | 짝이 되는 board 파일(있다면) | 비고 |
|---|---|---|---|
| 라즈베리 파이 1/Zero/2(BCM2835/2836) | `bcm2835.cfg`, `bcm2836.cfg` | 별도 board 파일 없음(87.5절 참고) | 87장에서 개념 위주로 다룸 |
| 라즈베리 파이 3(BCM2837) | `bcm2837.cfg` | `rpi3.cfg` | 87.1·87.2·87.5절에서 전문 분석 완료 |
| 라즈베리 파이 4(BCM2711) | `bcm2711.cfg` | `rpi4b.cfg` | 87.1·87.5절에서 전문 분석 완료 |
| 라즈베리 파이 피코(RP2040) | `rp2040.cfg` 또는 `rp2040-core0.cfg` | `pico-debug.cfg` | **이 부록 J.2.1절에서 새로 확인** |
| STM32 계열 보드(Nucleo·Discovery 등) | `stm32f4x.cfg` 등 시리즈에 맞는 파일 | 시리즈·보드별로 다수 존재 | 이 부록에서는 파일 존재만 확인, 상세 분석은 하지 않음 |
| i.MX 계열(NXP) 보드 | `imx6.cfg` 등 세대별 파일 | 보드사가 별도 제공하는 경우가 많음 | 파일 존재만 확인 |
| Zynq/ZynqMP(Xilinx) 보드 | `zynq_7000.cfg`, `xilinx_zynqmp.cfg` | 보드사가 별도 제공 | 파일 존재만 확인 |

### J.2.1 새로 확인 — 라즈베리 파이 피코(RP2040)의 실제 설정 파일

87장은 라즈베리 파이 "본체"만 다뤘다. 하지만 이 책의 독자 중에는 **라즈베리 파이 피코(RP2040 마이크로컨트롤러)** 를 쓰는 사람도 많을 것이다. 이들은 이 보드로 JTAG/SWD를 처음 접한다. 피코는 2020년대 기준 약 4~5달러로 훨씬 저렴하고, 그만큼 훨씬 흔하다. RP2040은 이 부록을 쓰며 새로 확인한 실제 파일이다.

::: details 실측 로그 — 펼쳐서 실제 출력 보기

```tcl
# [실측 J-3] /usr/share/openocd/scripts/target/rp2040.cfg 전문
# // [실측] code/appJ/07_real_config_sources.txt
# RP2040 is a microcontroller with dual Cortex-M0+ core.
# https://www.raspberrypi.com/documentation/microcontrollers/rp2040.html

# The device requires multidrop SWD for debug.
transport select swd

source [find target/swj-dp.tcl]

if { [info exists CHIPNAME] } {
	set _CHIPNAME $CHIPNAME
} else {
	set _CHIPNAME rp2040
}
...
if { [info exists CPUTAPID] } {
	set _CPUTAPID $CPUTAPID
} else {
	set _CPUTAPID 0x01002927
}

# core 0
dap create $_CHIPNAME.dap0 -chain-position $_CHIPNAME.cpu -dp-id $_CPUTAPID -instance-id 0
set _TARGETNAME_0 $_CHIPNAME.core0
target create $_TARGETNAME_0 cortex_m -dap $_CHIPNAME.dap0 -coreid 0
$_TARGETNAME_0 cortex_m reset_config sysresetreq

# core 1
dap create $_CHIPNAME.dap1 -chain-position $_CHIPNAME.cpu -dp-id $_CPUTAPID -instance-id 1
set _TARGETNAME_1 $_CHIPNAME.core1
target create $_TARGETNAME_1 cortex_m -dap $_CHIPNAME.dap1 -coreid 1
$_TARGETNAME_1 cortex_m reset_config sysresetreq
...
flash bank $_FLASHNAME rp2040_flash 0x10000000 0 0 0 $_FLASH_TARGET
```

:::

이 파일이 87장에서 본 `bcm2711.cfg`와 대조되는 지점이 세 군데 있다.

첫째, **`transport select swd`가 파일 맨 앞에 강제로 박혀 있**다. `bcm2711.cfg`는 JTAG 하나만 지원했다. RP2040은 아예 JTAG를 지원하지 않고 **SWD(87.1절에서 배운 그 2선짜리 사촌) 전용**이다. 그래서 이 줄이 없으면 OpenOCD가 스스로 전송 방식을 고를 수 없다.

둘째, **`-dp-id`와 `-instance-id`**가 등장한다. 87.1절 "더 깊이 — DP·AP 레지스터" 절에서 이 옵션을 개념으로만 언급했다. 바로 "SWD의 DPv2 멀티드롭 방식에서 여러 DP 중 하나를 고르는 식별 번호"라는 뜻이다. RP2040은 듀얼 코어(Cortex-M0+ 두 개)다. 하지만 코어마다 독립된 DAP를 갖는 대신 **하나의 SWD 선을 두 코어가 나눠 쓰는 멀티드롭 구조**를 쓴다. `instance-id 0`과 `instance-id 1`이 그 값이다. 이 값이 바로 "지금 이 명령은 코어 0에게 가는가, 코어 1에게 가는가"를 가른다. 87.1절은 ADIv5/ADIv6의 멀티드롭 개념을 개념으로만 설명했다. 이 파일에서는 그것이 실제로 동작하는 코드가 되어 있다.

셋째, **`flash bank ... rp2040_flash ...`** 줄이 있다. `bcm2711.cfg`에는 이런 줄이 전혀 없었다. 라즈베리 파이 "본체"는 SD카드로 부팅한다. 그래서 OpenOCD가 관리할 온칩 플래시가 없다. 반면 RP2040은 외장 QSPI 플래시에 프로그램을 직접 구워 넣는 마이크로컨트롤러다. 그래서 `flash bank` 선언이 필수다. 이 명령은 J.4절에서 다룰 `flash write_image`와 관련이 있다. 이 선언이 실제로 무엇에 쓰이는지를 보여준다.

**보드 파일 쪽도 흥미로운 사례가 있다.**

::: details 실측 로그 — 펼쳐서 실제 출력 보기

```tcl
# [실측 J-4] /usr/share/openocd/scripts/board/pico-debug.cfg 전문
# // [실측] code/appJ/07_real_config_sources.txt
# pico-debug is a virtual CMSIS-DAP debug adapter
# it runs on the very same RP2040 target being debugged without additional hardware
# https://github.com/majbthrd/pico-debug

source [find interface/cmsis-dap.cfg]
adapter speed 4000

set CHIPNAME rp2040
source [find target/rp2040-core0.cfg]
```

:::

주석이 말하는 그대로다. `pico-debug`는 **RP2040 칩 자신을 흉내 내는 소프트웨어를 그 RP2040 칩 안에 심어 넣는** 방식이다. 그러면 별도 하드웨어 어댑터 없이 같은 칩이 자기 자신을 디버깅하게 된다. 이는 87.1절에서 강조한 "JTAG는 CPU와 완전히 독립적인 별도의 전기 회로"라는 원칙의 예외처럼 보일 수 있다. 하지만 정확히는 다르다. 진짜 물리 JTAG/SWD 어댑터가 하던 역할이 있다. 이를 **두 번째 코어(또는 같은 코어의 별도 실행 컨텍스트)가 소프트웨어로 흉내 낸 것**이다. `interface/cmsis-dap.cfg`(원래 상용 CMSIS-DAP 어댑터를 위한 파일)를 그대로 재사용한다. 이 점이 그 사실을 보여준다. OpenOCD 입장에서는 상대가 진짜 어댑터든 이런 소프트웨어 흉내든 상관없다. USB로 CMSIS-DAP 프로토콜만 응답하면 구분할 방법이 없다.

### 명령줄 조합 — 상황별 빠른 참조표

87.2절 실측(87-84)에서 확인했듯 매뉴얼이 제시하는 이상형은 "interface 한 줄 + board(또는 target) 한 줄"이다. 아래 표는 이 부록과 87장이 실제로 확인한 파일들을 조합해, 상황별로 바로 쓸 수 있는 명령줄 형태로 정리한 것이다.

| 상황 | 명령줄 | 비고 |
|---|---|---|
| 라즈베리 파이 4를 그 자체로 디버깅(JTAG, 범용 FTDI 동글 사용) | `openocd -f interface/ftdi/olimex-arm-usb-tiny-h.cfg -f board/rpi4b.cfg` | 87.5절 시나리오 A. 어댑터 종류는 실제 보유한 동글에 맞춰 교체 |
| 라즈베리 파이 3/4의 GPIO 핀 자체를 JTAG 어댑터로 재활용 | `openocd -f interface/sysfsgpio-raspberrypi.cfg -f target/bcm2837.cfg` | 87.5절 시나리오 B. 매우 느림(87.2절 `bcm2835gpio` 항목 참고) |
| 라즈베리 파이 피코(RP2040)를 J-Link로 디버깅 | `openocd -f interface/jlink.cfg -f target/rp2040.cfg` | J.3절에서 이 조합을 실제로 실행해 어디서 멈추는지 확인 |
| 라즈베리 파이 피코를 두 번째 피코로 디버깅(피코프로브) | `openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg` | 상용 "Picoprobe" 펌웨어가 CMSIS-DAP를 흉내 냄 |
| STM32 Nucleo/Discovery 보드(온보드 ST-Link 내장) | `openocd -f interface/stlink.cfg -f target/stm32f4x.cfg` | 시리즈(F4/F7/L4 등)에 맞는 target 파일로 교체 |

---

## J.3 실제로 돌려본 OpenOCD — 진짜 어댑터 드라이버는 어디서 멈추는가

87.2절의 실측 87-8은 `dummy`라는 **가상 어댑터**로 OpenOCD를 실행했다. `dummy`는 실제 USB 장치를 전혀 찾지 않는다. 대신 TDO 라인에 항상 정해진 가짜 패턴을 흘려보내는 시뮬레이터다. 그래서 그 실험은 "TAP 프로토콜 로직 자체가 어디서 막히는가"(IDCODE 불일치, IR 캡처 오류)를 보여줬다.

이 부록에서는 한 단계 더 앞선 지점을 확인한다. **진짜 상용 어댑터 드라이버(J-Link·CMSIS-DAP·FTDI)를 그대로 쓴**다. 다만 물리적으로 USB에 아무것도 꽂혀 있지 않으면 무슨 일이 벌어지는지 확인한다. 이 컨테이너에는 물론 이런 어댑터가 없다. 하지만 드라이버 자체는 OpenOCD 안에 이미 컴파일되어 들어있다. 그래서 "USB 장치를 찾는 단계"까지는 실제로 실행된다.

### 실험 1 — J-Link 드라이버로 피코(RP2040) 찾기

::: details 실측 로그 — 펼쳐서 실제 출력 보기

```
[실측 J-5] J-Link 인터페이스 + RP2040 타깃, 실제 USB 장치 없음
// [실측] code/appJ/01_jlink_rp2040_no_device.log
$ openocd -f interface/jlink.cfg -f target/rp2040.cfg

Open On-Chip Debugger 0.12.0
Licensed under GNU GPL v2
Info : Listening on port 6666 for tcl connections
Info : Listening on port 4444 for telnet connections
Warn : An adapter speed is not selected in the init scripts. OpenOCD will try to run the adapter at the low speed (100 kHz)
Warn : To remove this warnings and achieve reasonable communication speed with the target, set "adapter speed" or "jtag_rclk" in the init scripts.
Error: No J-Link device found
```

:::

### 실험 2 — CMSIS-DAP 드라이버로 같은 타깃 찾기

::: details 실측 로그 — 펼쳐서 실제 출력 보기

```
[실측 J-6] CMSIS-DAP 인터페이스 + RP2040 타깃, 실제 USB 장치 없음
// [실측] code/appJ/02_cmsisdap_rp2040_no_device.log
$ openocd -f interface/cmsis-dap.cfg -f target/rp2040.cfg
...(위와 동일한 초반 로그)...
Error: unable to find a matching CMSIS-DAP device
```

:::

### 실험 3 — 범용 FTDI 동글(Olimex) 드라이버로 라즈베리 파이 4 찾기

::: details 실측 로그 — 펼쳐서 실제 출력 보기

```
[실측 J-7] FTDI(Olimex ARM-USB-TINY-H) 인터페이스 + BCM2711 타깃, 실제 USB 장치 없음
// [실측] code/appJ/03_ftdi_olimex_bcm2711_no_device.log
$ openocd -f interface/ftdi/olimex-arm-usb-tiny-h.cfg -f target/bcm2711.cfg

Info : auto-selecting first available session transport "jtag". To override use 'transport select <transport>'.
Info : Listening on port 6666 for tcl connections
Info : Listening on port 4444 for telnet connections
Error: no device found
Error: unable to open ftdi device with vid 15ba, pid 002a, description 'Olimex OpenOCD JTAG ARM-USB-TINY-H', serial '*' at bus location '*'
```

:::

### 세 결과를 나란히 놓고 보면 드러나는 것

세 실험 모두 공통점이 하나 있다. **OpenOCD는 Tcl(6666)·텔넷(4444) 서버는 일단 열어놓고, 그다음에야 어댑터를 찾으려 시도한**다. 87.2절에서 이미 확인한 포트 번호들이 여기서도 그대로 등장한다. 하지만 세 실패 메시지는 서로 다르다.

| 어댑터 | 실패 메시지 | 무엇을 보여주는가 |
|---|---|---|
| J-Link | `No J-Link device found` | 세그거(Segger)의 독자 USB 프로토콜로 장치를 찾다가 실패. 벤더 고유 방식 |
| CMSIS-DAP | `unable to find a matching CMSIS-DAP device` | ARM이 표준화한 CMSIS-DAP 클래스로 장치를 찾다가 실패. "matching"이라는 단어가 암시하듯 USB VID/PID·클래스 조합을 훑고 다님 |
| FTDI(Olimex) | `no device found` 뒤에 `unable to open ftdi device with vid 15ba, pid 002a ...` | **실패 원인을 가장 구체적으로 밝힌다.** libftdi가 정확히 어떤 USB 벤더 ID(0x15ba)·제품 ID(0x002a)를 찾고 있었는지까지 그대로 보여준다 |

세 번째 FTDI 사례가 특히 실전에서 쓸모 있다. 실제 보드에 어댑터를 연결했는데도 이 메시지가 뜬다면 배선 문제가 아니다. **운영체제가 이 USB 장치를 아예 인식하지 못했다는 뜻**이다. 87.2절 실측 87-85가 권장한 절차와 같다. `lsusb`로 해당 VID:PID(`15ba:002a`)가 목록에 있는지부터 확인해야 한다. 반대로 `lsusb`에는 뜨는데 OpenOCD가 못 찾는다면 원인이 다르다. 흔히 리눅스의 udev 규칙이 일반 사용자에게 그 장치의 접근 권한을 주지 않은 경우다. 이 문제 자체는 이 부록이 검증할 수 있는 범위 밖이다.

### 87.2절의 `dummy` 실험과 비교 — 실패 지점이 다르다

87.2절의 `dummy` 어댑터 실험(87-8)과 이 부록의 세 실험을 나란히 놓으면, OpenOCD 시작 과정에서 정확히 **어느 단계까지 진행되고 어디서 멈췄는지**가 뚜렷하게 나뉜다.

| 단계 | `dummy` 어댑터(87.2절) | 실제 드라이버, 하드웨어 없음(이 부록) | 진짜 하드웨어가 연결됐다면 |
|---|---|---|---|
| Tcl(6666)·텔넷(4444) 서버 시작 | 성공 | 성공 | 성공 |
| 어댑터 USB 장치 열기 | 해당 없음(가상이므로 항상 "성공") | **여기서 실패** | 성공 |
| TAP 리셋·IDCODE 스캔 | 진행되지만 가짜 패턴이라 실패 | 도달 못 함 | 성공 |
| 타깃 examine(디버그 레지스터 접근) | 도달 못 함 | 도달 못 함 | 성공 |
| GDB 서버(3333) 시작 | **도달 못 함**(아래 참고) | 도달 못 함 | 성공 — 이때부터 J.5절의 `target remote localhost:3333`이 의미를 가짐 |

이 표의 마지막 줄이 중요하다. **OpenOCD의 GDB 서버(3333번 포트)는 타깃 examine까지 성공해야 열린**다. 이는 이 부록에서 직접 확인한 사실이다.

::: details 실측 로그 — 펼쳐서 실제 출력 보기

```
[실측 J-8] dummy 어댑터로도 GDB 포트(3333)는 끝내 열리지 않는다
// [실측] code/appJ/06_dummy_bcm2837_exit_before_gdbport.log
$ openocd -c "adapter driver dummy" -f target/bcm2837.cfg
...
Info : Listening on port 6666 for tcl connections
Info : Listening on port 4444 for telnet connections
...
Error: JTAG-DP STICKY ERROR
exit code: 1
```

:::

이 로그 어디에도 `Listening on port 3333 for gdb connections`라는 줄이 없다. OpenOCD 프로세스 자체가 오류와 함께 종료된다. 종료 코드는 `exit code: 1`이다. 즉 **하드웨어가 실제로 응답하기 전에는 GDB가 접속할 포트조차 세상에 존재하지 않는다는 뜻**이다. 최소한 IDCODE가 맞는 무언가라도 있어야 한다. J.5절에서 이 사실을 gdb-multiarch로 직접 확인한다.

### 덤으로 확인한 것 — `dummy` 어댑터는 SWD 타깃을 흉내 내지 못한다

RP2040은 SWD 전용이라고 J.2.1절에서 밝혔다. 그렇다면 `dummy` 어댑터로 RP2040을 실행하면 어떻게 될까? 확인해봤다.

::: details 실측 로그 — 펼쳐서 실제 출력 보기

```
[실측 J-9] dummy 어댑터 + RP2040(SWD 전용 타깃) — 87장의 JTAG 사례와 다르게 실패
// [실측] code/appJ/08_dummy_rp2040_swd_unsupported.log
$ openocd -c "transport select swd" -c "adapter driver dummy" -f target/rp2040.cfg

Error: Debug adapter doesn't support any transports?
```

:::

`dummy` 어댑터는 이름 그대로 **JTAG 신호만** 흉내 내도록 만들어져 있다. SWD 전송 방식 자체를 아예 지원하지 않는다. 그래서 87.2절의 `bcm2837.cfg`(JTAG 타깃)에서는 "TAP 프로토콜은 흉내 냈지만 IDCODE가 틀렸다"는 식으로 비교적 깊이까지 갈 수 있었다. 반면 RP2040(SWD 타깃)에서는 그보다 훨씬 이전 단계, "이 어댑터가 이 전송 방식 자체를 아는가"에서 막힌다. 이는 이 부록이 새로 확인한 사실이며, `dummy` 어댑터의 능력이 "JTAG 한정"이라는 것을 보여준다. 실제 SWD 하드웨어(CMSIS-DAP·ST-Link 등)가 있어야만 이 지점을 넘어설 수 있다.

---

## J.4 자주 쓰는 OpenOCD 명령 — 빠른 참조표

87.2절 "실전 명령어 치트시트"에서 이미 명령 하나하나가 87장의 어느 개념과 연결되는지 자세히 다뤘다. 이 부록은 그 표를 **찾아보기 쉬운 순서(정지/실행 → 메모리 → 브레이크포인트 → 플래시)로 재배열**하고, 아직 다루지 않았던 `flash write_image`를 새로 추가한다. 출처는 이 컨테이너에 실제로 설치된 OpenOCD 0.12.0 공식 매뉴얼(`/usr/share/info/openocd.info-*`) 원문이다.

### 정지·실행 제어

| 명령 | 문법 | 뜻 |
|---|---|---|
| `halt` | `halt [ms]` | 대상에 정지 요청을 보내고, 정지할 때까지 최대 ms(기본 5초) 기다린다 |
| `wait_halt` | `wait_halt [ms]` | `halt`와 달리 정지 요청 자체는 보내지 않고, 이미 정지 중인지만 기다려 확인한다 |
| `resume` | `resume [address]` | 현재 위치(또는 지정한 주소)에서 다시 실행 |
| `step` | `step [address]` | 명령어 하나만 실행하고 다시 정지 |
| `reset` | `reset [run\|halt\|init]` | 가능한 한 하드에 가까운 리셋을 건다(SRST 사용). 옵션 없으면 `reset run`과 같다 |
| `soft_reset_halt` | `soft_reset_halt` | SRST로 하드 리셋을 걸 수 없는 대상을 위한 차선책. 리셋 벡터로 PC를 강제로 되돌린다(87.2절 실측 87-107·108 참고) |

> **[일반 지식]** `halt`는 WFI(저전력 대기) 명령어를 실행 중인 ARM 코어에서 응답하지 않을 수 있다. 코어 클록 자체가 게이팅되어 JTAG 클록 전이조차 감지하지 못하기 때문이다. 87.2절 실측 87-107·87-108에서 이 문제와 두 가지 해법(RTCK, WFI 루프 제거)을 이미 원문으로 확인했다.

### 메모리 읽기·쓰기

| 명령 | 문법 | 뜻 |
|---|---|---|
| `mdw`/`mdh`/`mdb`/`mdd` | `mdw [phys] addr [count]` | 32비트(워드)/16비트(하프워드)/8비트(바이트)/64비트(더블워드) 단위로 메모리를 읽어 화면에 표시 |
| `mww`/`mwh`/`mwb`/`mwd` | `mww [phys] addr word [count]` | 같은 단위로 메모리에 값을 쓴다. count를 주면 그 개수만큼 같은 값을 채운다 |
| `reg` | `reg [(number\|name) [(value\|'force')]]` | 인자 없이 쓰면 현재 타깃의 전체 레지스터를 나열. 이름/번호와 값을 주면 그 레지스터에 값을 쓴다 |

`mdw`/`mww`의 `[phys]` 옵션이 중요하다. 대상에 MMU가 있고 켜져 있다면 주소는 기본적으로 **가상 주소**로 해석된다. `phys`를 명시해야 물리 주소로 강제된다. 87.4절에서 다룬 "부트로더 이전 단계"에서는 MMU 자체가 꺼져 있으므로 이 구분이 무의미하지만, 리눅스가 이미 부팅한 뒤에 커널 메모리를 들여다볼 때는 이 옵션이 매우 중요해진다.

### 브레이크포인트·워치포인트

| 명령 | 문법 | 뜻 |
|---|---|---|
| `bp` | `bp [address len ['hw']]` | 인자 없으면 활성 브레이크포인트 목록 표시. 있으면 코드 실행 브레이크포인트 설치. `hw`를 붙이면 87.3절의 그 하드웨어 브레이크포인트(`DBGBCR`/`DBGBVR`), 안 붙이면 소프트웨어 브레이크포인트 |
| `rbp` | `rbp 'all' \| address` | 브레이크포인트 제거 |
| `wp` | `wp [address len [('r'\|'w'\|'a') [value [mask]]]]` | 데이터 워치포인트 설치. `r`/`w`/`a`(access, 기본값)로 읽기/쓰기/둘 다를 고른다. `value`+`mask`로 "이 값일 때만" 조건도 걸 수 있다 |

`wp`가 87.3절과 직결되는 지점을 다시 강조할 만하다. 87.3절에서 커널 모듈로 `register_wide_hw_breakpoint()`를 호출해서 했던 일을, 실제 JTAG가 연결된 상태라면 텔넷 세션에서 `wp <주소> 4 w` 한 줄로 커널 코드를 전혀 거치지 않고 외부에서 그대로 할 수 있다.

### 이미지·플래시

| 명령 | 문법 | 뜻 |
|---|---|---|
| `load_image` | `load_image file [address] [type]` | 파일(바이너리·ELF 등)을 대상 메모리(대개 RAM)에 그대로 적재 |
| `flash write_image` | `flash write_image [erase] [unlock] filename [offset] [type]` | 파일을 대상의 **플래시 뱅크**에 프로그래밍한다. `erase`를 주면 쓰기 전에 해당 섹터를 지운다 |

::: details 실측 로그 — 펼쳐서 실제 출력 보기

```
[실측 J-10] flash write_image의 공식 문법과 경고 원문
// OpenOCD 0.12.0 공식 매뉴얼(이 컨테이너에 실제 설치된 openocd.info) 원문
-- Command: flash write_image [erase] [unlock] filename [offset] [type]
     Write the image 'filename' to the current target's flash bank(s).
     ...
          Warning: Be careful using the 'erase' flag when the flash is
          holding data you want to preserve. Portions of the flash
          outside those described in the image's sections might be
          erased with no notice.
```

:::

이 경고는 J.2.1절의 `rp2040.cfg`와 바로 연결된다. 거기 있던 `flash bank $_FLASHNAME rp2040_flash 0x10000000 ...` 선언이 그 대상이다. `flash write_image erase firmware.elf`처럼 `erase`를 붙이면 어떻게 될까. 그 이미지가 담고 있는 섹션 바깥의 플래시 영역까지 "예고 없이" 지워질 수 있다고 매뉴얼이 명시적으로 경고한다. 87.4절은 "de-brick"이라는 최후의 수단을 다뤘다. 이 경고문이 그 수단이 왜 필요한지 보여주는 이유 중 하나다.

---

## J.5 GDB와 연결하기

### 표준 연결 절차 — [일반 지식]

OpenOCD가 타깃 examine까지 성공하면 어떻게 될까. 즉 진짜 칩이 응답하면, 기본적으로 **3333번 포트**에서 GDB 원격 시리얼 프로토콜(RSP) 서버를 연다. 88.5절에서 이미 다뤘듯, JTAG는 원래 RSP를 전혀 모르는 훨씬 저수준의 프로토콜이다. OpenOCD가 "왼쪽 귀로 RSP, 오른쪽 손으로 JTAG"를 동시에 처리하는 통역사 역할을 한다.

GDB 쪽에서 접속하는 표준 절차는 이렇다. 이는 OpenOCD와 GDB 양쪽 공식 문서에 수십 년째 안정적으로 문서화된, 매우 잘 확립된 절차다. 83장에서 배운 GDB 기초와도 직결된다.

```
[일반 지식] OpenOCD + GDB 표준 연결 패턴
$ gdb-multiarch vmlinux          # 또는 arm-none-eabi-gdb, 대상 아키텍처에 맞는 GDB
(gdb) target remote localhost:3333       # 또는 target extended-remote localhost:3333
(gdb) monitor reset halt                 # OpenOCD 쪽 명령을 GDB의 monitor로 그대로 전달
(gdb) load                               # 87장에서 다룬 load_image와 내부적으로 동일
(gdb) break some_function
(gdb) continue
```

`target remote`와 `target extended-remote`의 차이, `monitor` 명령으로 OpenOCD 쪽 Tcl 명령을 그대로 전달하는 방법, `gdb_memory_map`으로 플래시 영역을 자동 보호하는 방법은 87.2절과 87장 부록(실측 87-119~122)에서 이미 매뉴얼 원문으로 깊이 다뤘다. 이 부록에서 다시 옮기지 않는다.

### 이 세션에서 실제로 확인한 것 — 포트가 비어 있을 때의 진짜 반응

이 컨테이너에는 하드웨어가 없다. 그래서 OpenOCD의 GDB 서버 자체가 열리지 않는다. 이는 J.3절에서 이미 확인했다. 그렇다면 **GDB가 열려 있지 않은 포트에 접속을 시도하면 정확히 무슨 메시지가 뜨는지** 실제로 확인해봤다. `gdb-multiarch`는 이 컨테이너에 실제로 설치되어 있다. 경로는 `/usr/bin/gdb-multiarch`이며, 83장에서 이미 확인한 바로 그 바이너리다.

::: details 실측 로그 — 펼쳐서 실제 출력 보기

```
[실측 J-11] 아무도 듣고 있지 않은 3333번 포트에 GDB로 접속 시도
// [실측] code/appJ/04_gdb_connect_refused.log
$ gdb-multiarch -q -ex "target remote localhost:3333" -ex "quit"
could not connect: Connection refused.
```

:::

`Connection refused`는 "포트 자체가 비어 있다"(즉 OpenOCD의 GDB 서버가 아예 시작되지 않았다)는 뜻이다. J.3절의 표에서 확인한 그대로다. 만약 실제 보드에서 이 메시지를 본다면, 이는 GDB나 배선 문제가 아니라 **OpenOCD 자신이 타깃 examine에 실패해서 GDB 서버까지 도달하지 못했다는 뜻**이다. 진단 순서는 항상 "OpenOCD 로그를 먼저 확인 → examine 성공 여부 확인 → 그다음에야 GDB 연결을 의심"이어야 한다는 실전 교훈이, 이 하나의 재현 가능한 실험으로 확인된다.

---

## J.6 BDI-2000 개요

> 이 절의 모든 설정 예시는 **[비검증 예시]** 로 표시한다. 이 세션에는 Abatron BDI-2000의 실물도, 공식 매뉴얼 원문에 다시 접근할 방법도 없다. 아래 내용은 BDI-2000이 오랫동안 임베디드 업계에서 표준적으로 알려져 온 **일반적인 제품 구조**를 설명하는 것이지, 이 세션에서 새로 검증한 사실이 아니다. 이미 87.2절이 이 제품의 공식 매뉴얼을 인용해 더 깊이 다뤘으므로, 그 내용을 요약해서 재구성한다.

### BDI-2000이란 무엇인가

**BDI-2000**은 스위스 Abatron AG가 만든 독립형 JTAG 디버그 박스다. BDI는 "Background Debug Interface"의 약자다. OpenOCD와 근본적으로 다른 점은 하나다. **JTAG 신호를 만드는 지능이 호스트 PC의 소프트웨어가 아니라, 그 박스 자신에 내장된 마이크로컨트롤러·펌웨어 안에 있다**는 것이다. 개발자의 PC는 이 박스와 이더넷(10BASE-T)으로만 연결한다.

### 자기소개서 — 빠른 참조표 (87.2절 요약 재구성)

| 항목 | 내용 |
|---|---|
| 제조사 | Abatron AG(스위스) |
| 정체 | 자체 CPU·펌웨어를 내장한 전용 하드웨어 박스 |
| 호스트 연결 | 이더넷(10BASE-T) |
| GDB 지원 | 표준 GDB 원격 프로토콜을 그대로 지원(`target remote <박스IP>:2001`) |
| 저수준 조작 | 텔넷 인터페이스로 별도 명령 가능 |
| 설정 파일 형식 | 텍스트 파일 하나, 구획(section)으로 구분 |
| 지원 아키텍처(제품군별) | PowerPC·ARM7/9·MIPS 등 |
| 후속 제품 | BDI3000 등(더 최신 아키텍처 지원 확장) |

### 일반적인 설정 파일 구조 — [비검증 예시]

BDI 계열 제품의 설정 파일은 텍스트 파일 하나로 이뤄진다. 전통적으로 여러 구획으로 나뉜다고 알려져 있다. **아래는 그 일반적인 구조를 보여주기 위한 예시이며, 실제 장비로 검증하지 않았**다. 구체적인 키워드·문법은 제품 세대·대상 아키텍처마다 다를 수 있다. 실제 사용 시에는 반드시 Abatron이 그 제품과 함께 배포하는 공식 매뉴얼을 확인해야 한다.

```
# [비검증 예시] BDI 계열 설정 파일의 일반적인 구획 구조를 보여주기 위한 것
# 실제 장비로 검증하지 않음 — 정확한 키워드는 반드시 공식 매뉴얼로 확인할 것

[INIT]
  ; 리셋될 때마다 실행되는 초기화 명령들이 여기 들어간다고 알려져 있다
  ; (메모리 컨트롤러 초기화, JTAG 클록 속도 지정 등)

[TARGET]
  ; 대상 CPU 종류, 엔디언, 브레이크포인트 방식 등을 지정하는 구획으로 알려져 있다

[HOST]
  ; 박스 자신의 IP 주소, 다운로드할 실행 파일 경로 등을 지정하는 구획으로 알려져 있다

[FLASH]
  ; 대상 보드의 플래시 메모리 종류·크기를 지정해 프로그래밍에 쓰는 구획으로 알려져 있다

[REGS]
  ; 사용자가 이름을 붙여 접근할 레지스터를 정의하는 구획으로 알려져 있다
```

### 일반적인 사용 절차 — [일반 지식]

BDI 계열 제품을 쓰는 작업 흐름은 대체로 다음 순서를 따른다고 널리 알려져 있다.

1. 설정 파일을 작성해 박스에 올린다(제품에 따라 TFTP·시리얼·전용 유틸리티 등 방법이 다르다).
2. 박스를 대상 보드의 JTAG 헤더에 연결하고, 박스 자신은 이더넷으로 개발 PC와 연결한다.
3. 박스의 펌웨어가 설정 파일의 `[TARGET]`·`[INIT]` 구획을 읽어 대상 CPU와의 JTAG 통신을 스스로 확립한다.
4. 개발 PC에서 GDB를 실행하고 `target remote <박스 IP>:<포트>`로 접속한다.
5. 그 이후로는 일반적인 GDB 세션과 동일하게 `break`·`step`·`continue`를 쓴다. 다만 그 뒤에서 실제로 JTAG 신호를 만들어내는 것은 GDB도, 개발 PC도 아니라 그 박스 자신이다.

### OpenOCD와 근본적으로 다른 지점

87.2절이 이미 자동차 정비 도구 비유로 이 차이를 설명했다("범용 OBD-II 스캐너+무료 소프트웨어" 대 "이더넷으로 붙는 전용 진단 박스"). 이 부록에서는 그 차이를 표 하나로 압축한다.

| | BDI-2000 | OpenOCD |
|---|---|---|
| JTAG 신호를 만드는 지능이 있는 곳 | 박스 안의 전용 펌웨어 | 호스트 PC 위의 소프트웨어 |
| 어댑터 자체의 가격 | 상용(수백~수천 달러대로 알려짐) | 저가 USB 동글이면 충분(수십 달러대도 흔함) |
| 소프트웨어 라이선스 | 하드웨어 구매에 포함 | GPL, 무료 |
| 설정 변경의 유연성 | 정해진 구획 문법 안에서 키-값 설정 | Tcl 스크립트 전체(반복문·조건문 등)를 자유롭게 사용(87.2절 실측 87-104~106) |
| 새 칩 지원 속도 | 제조사가 펌웨어를 갱신해야 함 | 커뮤니티가 `.cfg` 파일을 기여하면 바로 지원(J.2절에서 확인한 821개 파일이 그 결과) |

---

## J.7 OpenOCD vs BDI-2000, 언제 뭘 쓰나

87.2절은 BDI-2000·OpenOCD·TRACE32 세 가지를 놓고 "문제 상황별 추천 표"를 이미 만들었다. 이 부록은 이 appendix 제목이 가리키는 **두 도구만 좁혀서** 결정을 돕는 표를 따로 만든다.

| 상황 | 추천 | 이유 |
|---|---|---|
| 개인 프로젝트, 취미·학습용 라즈베리 파이/피코 브링업 | **OpenOCD** | 무료, 어댑터도 저렴, J.2절 카탈로그처럼 이미 준비된 설정 파일이 방대함 |
| 오픈소스 SoC·최신 RISC-V 실험 | **OpenOCD** | 최신 오픈 아키텍처는 BDI 계열보다 OpenOCD 커뮤니티가 먼저 지원하는 경우가 많음 |
| 오래된 PowerPC 기반 통신 장비의 유지보수(레거시 프로젝트) | **BDI-2000/BDI3000** | 해당 제품군을 오래전부터 지원해온 전용 하드웨어. 기존 프로젝트가 이미 이 워크플로로 구축돼 있을 가능성이 큼 |
| 여러 대의 보드를 자동화된 CI 파이프라인으로 검사 | **OpenOCD** | 텍스트 명령·Tcl 스크립트로 완전 자동화가 쉬움. 라이선스 비용도 대수만큼 늘지 않음 |
| 안정적인 이더넷 기반 원격 디버깅 워크플로가 이미 조직 표준으로 굳어 있는 경우 | **BDI-2000/BDI3000** | 텔넷 인터페이스와 독립 펌웨어로 오랫동안 검증된 워크플로. 조직 전체의 설정을 새로 바꿀 이유가 약함 |
| 디버거 자체의 설정 파일을 팀원 여러 명이 함께 버전 관리(git)하고 싶을 때 | **OpenOCD** | 텍스트 `.cfg` 파일이 그대로 git으로 관리하기 좋은 형태(87.2절 Tcl 구조 참고) |
| 예산이 있고, 향후 더 다양한 상용 아키텍처(자동차·항공우주급 프로토콜 포함)까지 아우를 필요가 있을 때 | 이 표의 범위 밖 | TRACE32를 검토할 상황. 87.2절 참고 |

---

## 이 부록에서 확인한 것과 확인하지 못한 것

| 항목 | 확인 방식 |
|---|---|
| OpenOCD 배포판의 실제 설정 파일 개수(interface 136·target 306·board 379개) | **실측** — `find` 명령으로 직접 셈(J.2절) |
| RP2040(라즈베리 파이 피코) 실제 target/board 설정 파일 전문 | **실측** — 배포판에 실제로 포함된 `rp2040.cfg`, `pico-debug.cfg` 원문 그대로 인용(J.2.1절) |
| 실제 J-Link·CMSIS-DAP·FTDI 드라이버가 "USB 장치 없음"에서 남기는 서로 다른 오류 메시지 | **실측** — 세 가지 모두 이 세션에서 직접 실행(J.3절) |
| `dummy` 어댑터가 SWD 전용 타깃(RP2040)에서는 JTAG 타깃(BCM2837)과 다르게, 더 이른 단계에서 실패한다는 것 | **실측** — 이 부록에서 새로 실행해 확인(J.3절) |
| OpenOCD의 GDB 서버(3333번 포트)가 타깃 examine 성공 전에는 열리지 않는다는 것 | **실측** — 로그에 해당 줄이 없음을 직접 확인 + GDB로 접속 시도해 `Connection refused` 확인(J.3·J.5절) |
| `flash write_image`, `halt`, `reg`, `bp`, `wp` 등 명령 문법 | **실측** — 이 컨테이너에 실제 설치된 OpenOCD 0.12.0 공식 매뉴얼 원문(J.4절) |
| 실제 물리 JTAG/SWD 어댑터로 진짜 칩과 통신하기(리셋·정지·레지스터 읽기) | **못 했다** — 물리 하드웨어 부재. J.1·J.3절에서 명확히 선을 그음 |
| GDB가 실제로 OpenOCD에 붙어서 `break`·`step`·`load`를 수행하는 살아있는 세션 | **못 했다** — 대신 "포트가 비어 있을 때"의 정직한 실패만 실측(J.5절). 살아있는 세션의 표준 절차는 [일반 지식]으로 서술 |
| BDI-2000 실기 조작, 설정 파일 정확한 키워드 문법 | **못 했다** — 상용 하드웨어이며 이 세션에서 공식 매뉴얼 원문 재확인 불가. 일반적으로 알려진 구조만 서술하고, 예시는 전부 [비검증 예시]로 표시(J.6절) |
| TRACE32 | **다루지 않음** — 이 부록의 범위 밖(87.2절 참고) |

**결론적으로 이 부록의 성격을 한 문장으로 요약하면 이렇다.** OpenOCD와 관련된 모든 내용 — 설정 파일 구조, 실제 배포 파일, 명령 문법, 실패 메시지 — 은 이 세션에서 직접 실행하거나 실제 설치된 문서에서 그대로 인용해 검증했다. 반면 BDI-2000은 이 컨테이너에 존재할 수 없는 상용 하드웨어이므로, 일반적으로 알려진 개념과 구조만 정직하게 서술하고 구체적인 설정 예시는 전부 검증되지 않았다고 명시했다. 실제로 BDI-2000을 쓰게 된다면, 이 부록이 아니라 Abatron이 그 제품과 함께 제공하는 공식 매뉴얼을 최종 근거로 삼아야 한다.

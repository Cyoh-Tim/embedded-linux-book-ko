---
title: "부록A ARMv7(A32) 어셈블리 명령어 레퍼런스"
appendixLetter: "A"
prevTitle: "107장 첫 패치 보내기"
prevLink: "/chapters/ch107"
nextTitle: "부록B ARMv8(A64) 어셈블리 명령어 레퍼런스"
nextLink: "/appendix/appB"
---
## 이 부록을 사용하는 법

이 부록은 **찾아보는 책**입니다. 처음부터 끝까지 읽으라고 쓴 것이 아닙니다. 어셈블리 코드를 읽거나 쓰다가 "이 명령어가 정확히 뭘 하지?"라는 질문이 생겼을 때 펼쳐 보라고 쓴 것입니다. 그래서 설명보다 표가 많고, 이야기보다 실제로 조립해 본 결과가 많습니다.

명령어의 **개념**과 **왜 그렇게 생겼는지**는 이미 9~28장(2부, Arm 아키텍처)에서 다뤘습니다. 특히 다음 장들이 이 부록과 짝을 이룹니다.

- **12장 어셈블리 두 걸음** — `CMP`·`TST` 같은 비교 명령어, `B`·`BL`·`BX`·`BLX`, 조건부 코드, `MRS`·`MSR`, `SVC`를 이야기와 실행 결과로 배웁니다. 이 부록은 그 명령어들의 문법과 인코딩을 빠르게 찾아보는 용도로 씁니다.
- **14장 ARMv7 동작 모드**, **16장 익셉션이란 무엇인가**, **17장 ARMv7 익셉션** — CPSR의 비트 구조, 모드 번호, 익셉션 진입 절차를 다룹니다.
- **20장 AAPCS 기초**, **21장 ARMv7 AAPCS** — 함수를 부르고 돌아오는 약속, `r0`~`r3`로 인자를 넘기는 규칙, `SP`·`LR`·`PUSH`·`POP`로 스택 프레임을 짜는 법을 다룹니다.
- **23장 메모리 모델과 배리어** — `DMB`·`DSB`·`ISB`가 **왜** 필요한지, 리오더링이 무엇인지를 다룹니다. 이 부록은 그 세 명령어의 **정확한 문법**만 정리합니다.
- **부록C 레지스터 레퍼런스** — 범용 레지스터·특수 레지스터의 전체 목록과 역할은 그쪽이 더 자세히 다룹니다. 이 부록에서는 명령어 문법에 필요한 만큼만 짧게 언급합니다.

### 표기 규칙

이 부록의 모든 명령어 설명은 다음 형식을 따릅니다.

```
{cond}       조건부 코드(EQ, NE, GT ...). 생략하면 AL(항상 실행)이다.
{S}          결과 플래그(N·Z·C·V)를 갱신할지 정하는 접미사. 있으면 갱신한다.
Rd, Rn, Rm   레지스터. d=destination(목적지), n=첫째 피연산자, m=둘째 피연산자.
#imm         즉시값(상수).
<Operand2>   두 번째 피연산자. 레지스터 하나, 시프트가 걸린 레지스터, 또는 즉시값이 올 수 있다.
```

그리고 모든 인코딩·동작 설명 앞에는 정확성의 근거를 표시합니다.

| 표시 | 뜻 |
|---|---|
| ✅ 실측 | 이 샌드박스에서 `arm-linux-gnueabihf-as`로 실제 조립하고 `objdump -d`로 실제 역어셈블해 확인했다. |
| 📘 확립된 사실 | Arm 아키텍처의 안정적인 사실(예: 범용 레지스터가 16개다)로, 검증할 필요 없이 참일 정도로 잘 알려져 있다. |
| ⚠️ 정직한 한계 | 이 부록에서 다 다루지 못했거나, 확인하지 못한 부분. 어디를 더 봐야 하는지 알려 준다. |

모든 예제의 소스와 실제 `objdump` 출력 전체는 `/home/claude/book/code/appA/` 밑에 저장해 두었습니다. 이 부록에 실린 것은 그중 핵심만 뽑은 것입니다.

### 예제를 직접 돌려 보는 법

이 부록의 모든 예제는 다음 세 줄로 똑같이 재현할 수 있습니다. 이 부록에 나오는 16진수 인코딩은 전부 이 명령으로 실제로 얻은 것입니다.

```
$ arm-linux-gnueabihf-as -o test.o test.s
$ arm-linux-gnueabihf-objdump -d test.o
```

---

## A.1 데이터 처리 명령어 (Data Processing)

### A.1.1 기본형과 세 자리 형식

ARM의 데이터 처리 명령어는 대부분 **세 자리 형식(three-operand form)** 을 씁니다. "목적지, 첫째 피연산자, 둘째 피연산자" 순서입니다. x86은 "목적지에 곱한다"처럼 씁니다. ARM은 "이 둘을 계산해서 저기에 넣어라"라고 씁니다.

```
{opcode}{cond}{S}  Rd, Rn, <Operand2>      @ Rd = Rn opcode Operand2
{opcode}{cond}{S}  Rd, <Operand2>          @ 단항: Rd = opcode Operand2  (MOV, MVN)
```

| 명령어 | 뜻 | 하는 일 | 실측 |
|---|---|---|---|
| `MOV` | MOVe | `Rd = Operand2` | ✅ |
| `MVN` | MoVe Not | `Rd = ~Operand2` | ✅ |
| `ADD` | ADD | `Rd = Rn + Operand2` | ✅ |
| `SUB` | SUBtract | `Rd = Rn - Operand2` | ✅ |
| `RSB` | Reverse SuBtract | `Rd = Operand2 - Rn` (피연산자가 뒤바뀐 뺄셈) | ✅ |
| `ADC` | ADd with Carry | `Rd = Rn + Operand2 + C` | ✅ |
| `SBC` | SuBtract with Carry | `Rd = Rn - Operand2 - !C` | ✅ |
| `RSC` | Reverse Subtract with Carry | `Rd = Operand2 - Rn - !C` | ✅ |
| `AND` | bitwise AND | `Rd = Rn & Operand2` | ✅ |
| `ORR` | bitwise OR | `Rd = Rn \| Operand2` | ✅ |
| `EOR` | bitwise Exclusive OR | `Rd = Rn ^ Operand2` | ✅ |
| `BIC` | BIt Clear | `Rd = Rn & ~Operand2` ("Operand2가 1인 비트만 지운다") | ✅ |
| `CMP` | CoMPare | `Rn - Operand2` 계산만 하고 플래그만 남긴다 | ✅ |
| `CMN` | CoMpare Negative | `Rn + Operand2` 계산만 하고 플래그만 남긴다 | ✅ |
| `TST` | TeST | `Rn & Operand2` 계산만 하고 플래그만 남긴다 | ✅ |
| `TEQ` | Test EQuivalence | `Rn ^ Operand2` 계산만 하고 플래그만 남긴다 | ✅ |

`CMP`·`CMN`·`TST`·`TEQ`는 결과를 레지스터에 쓰지 않고 플래그만 남깁니다. 그래서 이 네 명령어에는 `S` 접미사가 없습니다. **항상** 플래그를 갱신하도록 인코딩 자체에 고정되어 있기 때문입니다. `CMP`의 상세한 사용법과 조건부 코드로 이어지는 흐름은 12.1절에서 이미 실행 결과로 확인했으니, 여기서는 문법만 정리합니다.

**✅ 실측 — 조립 결과** (`/home/claude/book/code/appA/01_dataproc.s`)

```
$ arm-linux-gnueabihf-objdump -d 01_dataproc.o
   0:	e3a00005 	mov	r0, #5
   4:	e3a01a01 	mov	r1, #4096	@ 0x1000
  14:	e0810002 	add	r0, r1, r2
  18:	e2810064 	add	r0, r1, #100	@ 0x64
  1c:	e0910002 	adds	r0, r1, r2
  20:	e0410002 	sub	r0, r1, r2
  24:	e2610000 	rsb	r0, r1, #0
  34:	e0010002 	and	r0, r1, r2
  38:	e1810002 	orr	r0, r1, r2
  3c:	e0210002 	eor	r0, r1, r2
  40:	e1c10002 	bic	r0, r1, r2
  44:	e1510002 	cmp	r1, r2
  48:	e1710002 	cmn	r1, r2
  4c:	e1110002 	tst	r1, r2
  50:	e1310002 	teq	r1, r2
```

`CMP r1, r2`(`e1510002`)와 `SUB r0, r1, r2`(`e0410002`)를 인코딩 비트로 비교해 보면, 상위 4비트 opcode 필드가 `CMP`는 `1010`, `SUB`는 `0010`으로 서로 다른 명령어입니다. 즉 `CMP`는 "S 접미사가 붙은 SUB"가 아니라 **아예 다른 명령어**입니다. 다만 계산 과정과 남기는 플래그의 의미는 `SUBS`와 동일합니다. 이 둘의 차이는 A.14절에서 다시 정리합니다.

### A.1.2 배럴 시프터 — x86 개발자를 가장 놀라게 하는 것

ARM 데이터 처리 명령어의 두 번째 피연산자(Operand2)는 그냥 레지스터 하나가 아닙니다. **레지스터에 시프트를 건 결과**가 올 수도 있습니다. 이 시프트 회로를 **배럴 시프터(barrel shifter)** 라고 부릅니다. x86에는 없는 개념이라 처음 보면 대부분 놀랍니다. "덧셈 명령어인데 왜 시프트가 같이 들어가 있지?"라는 의문이 드는 게 정상입니다.

| 시프트 | 풀이름 | 뜻 |
|---|---|---|
| `LSL #n` | Logical Shift Left | 왼쪽으로 n비트 밀고, 빈자리는 0으로 채운다. `x * 2^n`과 같다 |
| `LSR #n` | Logical Shift Right | 오른쪽으로 n비트 밀고, 빈자리는 0으로 채운다. 부호 없는 나눗셈 `x / 2^n` |
| `ASR #n` | Arithmetic Shift Right | 오른쪽으로 n비트 밀고, 빈자리는 **부호 비트**로 채운다. 부호 있는 나눗셈 |
| `ROR #n` | ROtate Right | 오른쪽으로 n비트 돌린다. 밀려난 비트가 반대쪽으로 다시 들어온다 |
| `RRX` | Rotate Right with eXtend | Carry 플래그까지 포함해서 33비트를 오른쪽으로 1비트 돌린다 |

시프트량은 즉시값(`#n`, 0~31)일 수도 있습니다. 레지스터(`Rs`)일 수도 있습니다. 즉 `MOV r0, r1, LSL r2`처럼 "시프트할 양조차 실행 중에 정해지는" 코드도 한 명령어로 쓸 수 있습니다.

**✅ 실측 — `MOV r0, r1, LSL #2`의 진짜 정체**

```
$ arm-linux-gnueabihf-objdump -d 01_dataproc.o
  54:	e1a00101 	lsl	r0, r1, #2
  58:	e1a00121 	lsr	r0, r1, #2
  5c:	e1a00141 	asr	r0, r1, #2
  60:	e1a00161 	ror	r0, r1, #2
  64:	e1a00061 	rrx	r0, r1
  68:	e1a00211 	lsl	r0, r1, r2
```

소스 코드에는 `MOV r0, r1, LSL #2`라고 적었습니다. `objdump`는 `lsl r0, r1, #2`로 보여 줍니다. 겁먹을 필요 없습니다. **이 둘은 완전히 같은 명령어**입니다. ARM의 진짜 인코딩은 "MOV에 시프트를 건 것"입니다. 위 다섯 줄 모두 opcode가 `e1a0...`로 MOV와 동일합니다. `LSL`·`LSR`·`ASR`·`ROR`·`RRX`는 그것을 더 읽기 쉽게 부르는 **별명(alias mnemonic)** 일 뿐입니다. GNU 어셈블러는 어느 쪽으로 써도 받아 줍니다. `objdump`는 항상 별명 쪽으로 출력합니다. 그래서 커널 소스에서 `LSL Rd, Rm, #n`을 봐도 놀랄 필요가 없습니다. `MOV Rd, Rm, LSL #n`을 봐도 마찬가지입니다. 같은 명령어를 다르게 쓴 것뿐입니다.

그리고 `ADD r0, r1, r2, LSL #3` 같은 조합도 한 명령어입니다. "r2를 8배 한 다음 r1과 더해서 r0에 넣어라"는 뜻입니다. 배열 인덱싱(`base + index*8`)을 곱셈 명령어 없이 한 줄로 처리할 때 아주 자주 쓰입니다.

```
$ arm-linux-gnueabihf-objdump -d 01_dataproc.o
  6c:	e0810182 	add	r0, r1, r2, lsl #3
```

### A.1.3 32비트 상수 만들기 — MOVW·MOVT

ARM 명령어는 32비트 고정 길이입니다. 그런데 명령어 하나 안에 32비트짜리 즉시값을 통째로 넣을 자리가 없습니다. 그래서 큰 상수를 레지스터에 넣을 때는 두 가지 방법을 씁니다.

1. **`MOVW`/`MOVT` 한 쌍**: `MOVW`로 하위 16비트를, `MOVT`로 상위 16비트를 채운다.
2. **`LDR Rd, =value` 의사명령어(pseudo-instruction)**: 값을 메모리(리터럴 풀)에 박아 놓고 `LDR`로 읽어 온다. A.4.4절에서 자세히 다룹니다.

**✅ 실측**

```
$ arm-linux-gnueabihf-objdump -d 01_dataproc.o
   8:	e30a2bcd 	movw	r2, #43981	@ 0xabcd
   c:	e3412234 	movt	r2, #4660	@ 0x1234
```

`MOVW r2, #0xABCD`가 r2의 하위 16비트를 `0xABCD`로 채우고 상위 16비트를 0으로 지웁니다. 이어서 `MOVT r2, #0x1234`가 상위 16비트만 `0x1234`로 덮어씁니다(하위 16비트는 건드리지 않습니다). 두 줄을 합치면 `r2 = 0x1234ABCD`가 됩니다.

---

## A.2 곱셈 명령어 (Multiply)

| 명령어 | 하는 일 | 결과 크기 |
|---|---|---|
| `MUL Rd, Rn, Rm` | `Rd = Rn * Rm` | 32비트(하위만) |
| `MLA Rd, Rn, Rm, Ra` | `Rd = Rn * Rm + Ra` | 32비트(하위만) |
| `MLS Rd, Rn, Rm, Ra` | `Rd = Ra - Rn * Rm` | 32비트(하위만) |
| `UMULL RdLo, RdHi, Rn, Rm` | `{RdHi:RdLo} = Rn * Rm` (부호 없음) | 64비트 |
| `UMLAL RdLo, RdHi, Rn, Rm` | `{RdHi:RdLo} += Rn * Rm` (부호 없음) | 64비트 |
| `SMULL RdLo, RdHi, Rn, Rm` | `{RdHi:RdLo} = Rn * Rm` (부호 있음) | 64비트 |
| `SMLAL RdLo, RdHi, Rn, Rm` | `{RdHi:RdLo} += Rn * Rm` (부호 있음) | 64비트 |

32비트 곱하기 32비트는 최대 64비트 결과가 나올 수 있습니다. `MUL`·`MLA`·`MLS`는 그중 **하위 32비트만** 남기고 버리는 명령어입니다. 그래서 오버플로가 나도 모릅니다. `UMULL`·`SMULL` 계열은 다릅니다. 이들은 64비트 결과를 레지스터 두 개에 온전히 나눠 담습니다. `U`는 부호 없는(unsigned) 곱셈입니다. `S`는 부호 있는(signed) 곱셈입니다.

**✅ 실측** (`/home/claude/book/code/appA/02_multiply.s`)

```
$ arm-linux-gnueabihf-objdump -d 02_multiply.o
   0:	e0000291 	mul	r0, r1, r2
   4:	e0100291 	muls	r0, r1, r2
   8:	e0203291 	mla	r0, r1, r2, r3
   c:	e0603291 	mls	r0, r1, r2, r3
  10:	e0810392 	umull	r0, r1, r2, r3
  14:	e0a10392 	umlal	r0, r1, r2, r3
  18:	e0c10392 	smull	r0, r1, r2, r3
  1c:	e0e10392 	smlal	r0, r1, r2, r3
```

> **⚠️ 정직한 한계 — 나눗셈 명령어(SDIV/UDIV)**
> ARMv7-A의 일부 구현은 `SDIV`·`UDIV`를 하드웨어로 지원합니다. Cortex-A7·A15 이상 등, `armv7ve`/정수 나눗셈 확장이 있는 코어가 그렇습니다. 하지만 모든 ARMv7-A 코어에 있는 것은 아니라서, 이 부록의 기본 조립 옵션(`-march` 지정 없음)으로는 조립되지 않았습니다. 나눗셈 지원 여부가 코어마다 다르다는 사실만 여기 적어 두고, 정확한 인코딩은 다루지 않습니다. 나눗셈이 없는 코어에서는 컴파일러가 `__aeabi_idiv` 같은 라이브러리 함수 호출로 대신 번역합니다.

---

## A.3 단일 레지스터 Load/Store

### A.3.1 종류와 크기

| 명령어 | 크기 | 부호 확장 | 방향 |
|---|---|---|---|
| `LDR` | 32비트(워드) | - | 메모리 → 레지스터 |
| `STR` | 32비트(워드) | - | 레지스터 → 메모리 |
| `LDRB` | 8비트(바이트) | 없음(0으로 확장) | 메모리 → 레지스터 |
| `STRB` | 8비트(바이트) | - | 레지스터 → 메모리 |
| `LDRH` | 16비트(하프워드) | 없음(0으로 확장) | 메모리 → 레지스터 |
| `STRH` | 16비트(하프워드) | - | 레지스터 → 메모리 |
| `LDRSB` | 8비트 | **있음**(부호 확장) | 메모리 → 레지스터 |
| `LDRSH` | 16비트 | **있음**(부호 확장) | 메모리 → 레지스터 |
| `LDRD` | 64비트(레지스터 두 개) | - | 메모리 → 레지스터 쌍 |
| `STRD` | 64비트(레지스터 두 개) | - | 레지스터 쌍 → 메모리 |

`LDRB`로 읽으면 나머지 상위 24비트는 그냥 0으로 채웁니다. 원래 값이 음수였던 `signed char`를 읽을 때는 `LDRSB`를 써야 부호가 제대로 확장됩니다. 이 차이를 헷갈리면 "분명 -1을 저장했는데 읽어 보니 255가 됐다"는 버그가 생깁니다.

### A.3.2 주소 지정 방식 — offset·pre-indexed·post-indexed

ARM의 Load/Store는 베이스 레지스터에 오프셋을 계산해서 주소를 만듭니다. 이때 **베이스 레지스터 자체를 갱신하느냐**에 따라 세 가지 방식이 있습니다.

| 방식 | 문법 | 실제로 접근하는 주소 | 베이스 레지스터는? |
|---|---|---|---|
| 오프셋(offset) | `LDR r0, [r1, #4]` | `r1 + 4` | 그대로(안 바뀜) |
| 프리인덱스(pre-indexed) | `LDR r0, [r1, #4]!` | `r1 + 4` | `r1 = r1 + 4`로 갱신됨 (`!`가 그 표시) |
| 포스트인덱스(post-indexed) | `LDR r0, [r1], #4` | `r1` (더하기 전 원래 값) | `r1 = r1 + 4`로 갱신됨(접근 **후**) |

**✅ 실측** (`/home/claude/book/code/appA/03_loadstore.s`)

```
$ arm-linux-gnueabihf-objdump -d 03_loadstore.o
   0:	e5910000 	ldr	r0, [r1]
   4:	e5910004 	ldr	r0, [r1, #4]
   8:	e5110004 	ldr	r0, [r1, #-4]
   c:	e5b10004 	ldr	r0, [r1, #4]!
  10:	e4910004 	ldr	r0, [r1], #4
  14:	e7910002 	ldr	r0, [r1, r2]
  18:	e7910102 	ldr	r0, [r1, r2, lsl #2]
```

`[r1, #4]`(오프셋), `[r1, #4]!`(프리인덱스), `[r1], #4`(포스트인덱스) 세 줄의 인코딩(`e5910004` vs `e5b10004` vs `e4910004`)이 서로 다릅니다. 프리인덱스는 오프셋 인코딩에 **W(writeback) 비트 하나만 켜진** 형태입니다(`e591...`→`e5b1...`, 상위 니블이 `5`에서 `5`+`writeback` 비트로 바뀜). 포스트인덱스는 아예 다른 P(pre/post)비트 인코딩을 씁니다(`e491...`, 최상위 니블이 `4`). `[r1, r2, LSL #2]`처럼 레지스터 오프셋에 배럴 시프터를 거는 것도 가능합니다. 배열 원소 크기가 4바이트일 때 인덱스 접근(`arr[i]`)을 이 한 줄로 계산합니다.

이 세 방식은 실제로 함수 프롤로그·에필로그에서 쓰입니다. `STR`로 지역변수를 저장하거나, 반복문에서 포인터를 전진시키는 식입니다. 21장에서 이미 실행 결과로 확인했습니다.

### A.3.3 LDR/STR의 의사명령어 — `LDR Rd, =value`

A.1.3절에서 본 것처럼, 32비트 즉시값을 레지스터에 한 번에 넣을 자리가 명령어 안에 없습니다. `LDR Rd, =value`는 어셈블러가 대신 처리해 주는 **의사명령어(pseudo-instruction)** 입니다. "이 값을 근처 메모리(리터럴 풀literal pool)에 박아 두고, PC 상대 주소로 읽어 와라"로 번역됩니다.

**✅ 실측** (`/home/claude/book/code/appA/03_loadstore.s`, `.pool`로 리터럴 풀 위치를 강제 지정)

```asm
    LDR     r0, =0x12345678
    LDR     r0, =msg
    LDR     r0, =0x1000
.pool
msg:
    .asciz "hi"
```

```
$ arm-linux-gnueabihf-objdump -d 03_loadstore.o
  44:	e59f0004 	ldr	r0, [pc, #4]	@ 50 <_start+0x50>
  48:	e59f0004 	ldr	r0, [pc, #4]	@ 54 <_start+0x54>
  4c:	e3a00a01 	mov	r0, #4096	@ 0x1000
  50:	12345678 	.word	0x12345678
  54:	00000058 	.word	0x00000058
```

세 가지를 확인할 수 있습니다.

1. `LDR r0, =0x12345678`는 진짜로 `LDR r0, [pc, #4]`로 바뀌었고, 그 4바이트 뒤 자리(`0x50`)에 `0x12345678`이라는 원본 값이 그대로 박혀 있습니다. 이게 리터럴 풀입니다.
2. `LDR r0, =msg`도 같은 방식입니다. 단, 박히는 값이 `msg`라는 **심볼의 주소**(`0x00000058`)입니다.
3. **`LDR r0, =0x1000`은 리터럴 풀을 아예 쓰지 않고 `MOV r0, #4096`으로 바뀌었습니다.** "이 값은 `MOV`의 즉시값 인코딩으로 바로 표현할 수 있다"고 어셈블러가 판단한 것입니다. 메모리 접근 없이 더 빠른 명령어로 대신 넣어 주는 최적화입니다. 즉 `LDR Rd, =value`는 값의 크기에 따라 실제로 나오는 기계어가 달라질 수 있습니다. `objdump`로 확인하기 전까지는 몇 바이트짜리 명령어가 나올지 장담할 수 없습니다.

리터럴 풀은 보통 함수 뒤나 `.pool` 지시어를 만나는 곳에 놓입니다. `.pool`을 안 쓰면 어셈블러가 알아서 적당한 자리(대개 다음 무조건 분기 뒤나 섹션 끝)에 묻어 둡니다.

### A.3.4 배타적 접근 — LDREX/STREX

멀티코어에서 "읽고-바꾸고-쓰기"를 원자적으로 하기 위한 명령어입니다. 왜 필요한지는 **23장 메모리 모델과 배리어**에서 개념을 다룹니다. 스핀락에서 어떻게 쓰이는지도 거기서 다룹니다. 여기서는 문법만 정리합니다.

| 명령어 | 하는 일 |
|---|---|
| `LDREX Rt, [Rn]` | `Rn`이 가리키는 주소를 읽고, 그 주소에 "배타적 모니터(exclusive monitor)"를 건다 |
| `STREX Rd, Rt, [Rn]` | 모니터가 아직 걸려 있으면 값을 쓰고 `Rd=0`(성공), 그사이 다른 코어가 건드렸으면 안 쓰고 `Rd=1`(실패) |
| `LDREXB`/`STREXB` | 바이트 단위 |
| `LDREXH`/`STREXH` | 하프워드 단위 |
| `LDREXD`/`STREXD` | 더블워드(64비트) 단위 |
| `CLREX` | 현재 코어가 걸어 둔 배타적 모니터를 그냥 풀어 버린다(문맥 전환 등에서 사용) |

**✅ 실측** (`/home/claude/book/code/appA/10_bitfield_extra.s`)

```
$ arm-linux-gnueabihf-objdump -d 10_bitfield_extra.o
  34:	f57ff01f 	clrex
  38:	e1910f9f 	ldrex	r0, [r1]
  3c:	e1810f92 	strex	r0, r2, [r1]
  40:	e1d10f9f 	ldrexb	r0, [r1]
  44:	e1c10f92 	strexb	r0, r2, [r1]
```

리눅스 커널도 실제로 이 명령어 한 쌍으로 스핀락과 원자적 연산을 만듭니다. "실패하면 다시 시도"하는 재시도 루프(`STREX` 결과가 1이면 `LDREX`부터 다시)가 전형적인 패턴입니다. 이 재시도 루프의 구체적인 코드는 23.7절 케이스 스터디에서 다룹니다. `STREX` 앞뒤에 배리어가 필요한 이유도 거기서 다룹니다.

---

## A.4 다중 레지스터 Load/Store (LDM/STM)

### A.4.1 네 가지 주소 지정 모드

`LDM`/`STM`은 레지스터 여러 개를 한 번에 메모리에 올리거나 내립니다. 베이스 레지스터를 어느 방향으로, 접근 **전에** 움직이는지 **후에** 움직이는지에 따라 네 가지 모드가 있습니다.

| 접미사 | 풀이름 | P비트 | U비트 | 뜻 |
|---|---|---|---|---|
| `IA` | Increment After | 0 | 1 | 접근한 **뒤** 주소를 올린다(기본값) |
| `IB` | Increment Before | 1 | 1 | 주소를 **먼저** 올리고 접근한다 |
| `DA` | Decrement After | 0 | 0 | 접근한 **뒤** 주소를 내린다 |
| `DB` | Decrement Before | 1 | 0 | 주소를 **먼저** 내리고 접근한다 |

### A.4.2 스택 관용 이름 — EA/FA/ED/FD, 그리고 STM과 LDM에서 방향이 반대인 이유

`IA`/`IB`/`DA`/`DB`는 하드웨어 입장의 이름이고, 사람이 "스택에 넣는다/꺼낸다"고 생각할 때는 다른 이름이 더 직관적입니다. 그래서 Arm은 스택 방향을 뜻하는 관용 이름(`FD`·`ED`·`FA`·`EA`)도 같이 제공합니다.

- **Full(가득 참)**: 스택 포인터가 마지막으로 채워진 칸을 가리킨다.
- **Empty(비어 있음)**: 스택 포인터가 다음에 채울 빈 칸을 가리킨다.
- **Ascending(오름차순)**: 스택이 위쪽(높은 주소)으로 자란다.
- **Descending(내림차순)**: 스택이 아래쪽(낮은 주소)으로 자란다. **AAPCS가 쓰는 방식**이 이것입니다(20.3절 참고).

여기서 초보자가 가장 많이 놀라는 지점이 있습니다. **같은 이름(FD 등)이라도 STM이냐 LDM이냐에 따라 실제 방향(IA/IB/DA/DB)이 정반대**입니다. 값을 넣을 때 내려가던 스택은, 꺼낼 때는 다시 올라와야 하기 때문입니다. 짐작이 아니라 실제로 조립해서 확인했습니다.

**✅ 실측 — STM과 LDM에서 같은 글자가 다른 주소 모드로 번역된다** (`/home/claude/book/code/appA/09_ldm_stm_full.s`)

```
$ arm-linux-gnueabihf-objdump -d 09_ldm_stm_full.o
   0:	e8a000f0 	stmia	r0!, {r4, r5, r6, r7}    ← STMEA는 이 IA로 번역된다
   4:	e9a000f0 	stmib	r0!, {r4, r5, r6, r7}    ← STMFA는 이 IB로 번역된다
   8:	e82000f0 	stmda	r0!, {r4, r5, r6, r7}    ← STMED는 이 DA로 번역된다
   c:	e92000f0 	stmdb	r0!, {r4, r5, r6, r7}    ← STMFD는 이 DB로 번역된다
  20:	e8b000f0 	ldm	r0!, {r4, r5, r6, r7}    ← LDMFD는 이 IA로 번역된다
  24:	e9b000f0 	ldmib	r0!, {r4, r5, r6, r7}    ← LDMED는 이 IB로 번역된다
  28:	e83000f0 	ldmda	r0!, {r4, r5, r6, r7}    ← LDMFA는 이 DA로 번역된다
  2c:	e93000f0 	ldmdb	r0!, {r4, r5, r6, r7}    ← LDMEA는 이 DB로 번역된다
```

정리하면 이렇습니다.

| 스택 이름 | STM(넣을 때) | LDM(꺼낼 때) |
|---|---|---|
| `FD` (Full Descending) | `DB` | `IA` |
| `ED` (Empty Descending) | `DA` | `IB` |
| `FA` (Full Ascending) | `IB` | `DA` |
| `EA` (Empty Ascending) | `IA` | `DB` |

AAPCS(그리고 리눅스 커널)는 **Full Descending** 스택을 씁니다. 그래서 실제 코드에서 보는 것은 거의 항상 `STMFD`(=`STMDB`)와 `LDMFD`(=`LDMIA`) 이 두 쌍뿐입니다. 나머지 6개 이름은 이론상 존재하지만 실무에서는 거의 보이지 않습니다.

### A.4.3 PUSH·POP — STMFD/LDMFD의 별명

`PUSH`/`POP`은 스택 포인터(`sp`, `r13`)를 베이스로 쓰는 `STMFD sp!`/`LDMFD sp!`를 짧게 쓴 별명입니다. 21.2절에서 이미 실행 결과로 확인했습니다. 여기서는 인코딩이 **정말로 같은지**를 다시 짚습니다.

**✅ 실측**

```
$ arm-linux-gnueabihf-objdump -d 04_loadstore_multi.o
   0:	e92d40f0 	push	{r4, r5, r6, r7, lr}
   4:	e8bd80f0 	pop	{r4, r5, r6, r7, pc}
   8:	e92d40f0 	push	{r4, r5, r6, r7, lr}     ← STMFD sp!, {...} 를 조립한 결과
   c:	e8bd80f0 	pop	{r4, r5, r6, r7, pc}      ← LDMFD sp!, {...} 를 조립한 결과
```

`PUSH {r4-r7, lr}`과 `STMFD sp!, {r4-r7, lr}`의 기계어가 `e92d40f0`으로 **완전히 동일**합니다. `objdump`는 베이스가 `sp`이고 접근 방식이 Full Descending일 때 항상 `push`/`pop`이라는 더 친숙한 이름으로 출력합니다. 즉 `PUSH`/`POP`은 새 명령어가 아니라, 자주 쓰는 패턴에 붙인 이름표일 뿐입니다. 레지스터 리스트가 하나뿐일 때는 `LDM`/`STM` 인코딩 대신 단일 `LDR`/`STR` 인코딩으로 바뀌기도 합니다.

```
$ arm-linux-gnueabihf-objdump -d 04_loadstore_multi.o
  28:	e52d0004 	push	{r0}		@ (str r0, [sp, #-4]!)
  2c:	e49d0004 	pop	{r0}		@ (ldr r0, [sp], #4)
```

### A.4.4 리눅스 커널의 실제 사용 예

`/tmp/linux-src/arch/arm/kernel/entry-armv.S`에서 실제로 찾은 코드입니다.

```
$ grep -n "stmfd\|ldmfd" arch/arm/kernel/entry-armv.S
324:	stmfd	sp!, {r1 - r2}
329:	ldmfd	sp!, {r1 - r2}
683:	stmfd	sp!, {r4, r5, r6, r7}
695:	ldmfd	sp!, {r4, r5, r6, r7}
708:	stmfd	sp!, {r4, r5, r6, lr}
716:	ldmfd	sp!, {r4, r5, r6, pc}
```

`{..., lr}`로 저장하고 `{..., pc}`로 복구하는 패턴이 보입니다. 이게 바로 "저장할 때는 돌아갈 주소(`lr`)를 함께 저장해 두고, 복구할 때는 그 값을 `pc`에 직접 넣어서 복귀와 동시에 점프한다"는 함수 에필로그 관용구입니다. 21.2절에서 배운 `pop {fp, pc}`와 같은 원리입니다.

---

## A.5 분기 명령어 (Branch)

`B`·`BL`·`BX`·`BLX`가 A32에서 언제, 왜 쓰이는지, 그리고 A64의 `B`·`BL`·`BR`·`BLR`·`RET`과 어떻게 대응하는지는 **12.2절**의 표와 실행 예제에서 이미 다뤘습니다. 이 절에서는 그 표를 반복하지 않고, 인코딩 수준의 사실 두 가지만 추가합니다.

### A.5.1 분기 오프셋과 PC+8 규칙

ARM 상태(A32)에서 명령어를 실행할 때, 그 명령어 자신이 읽는 `PC` 값은 **자기 주소 + 8**입니다. 파이프라인(가져오기→해석→실행)이 3단계이기 때문입니다. 실행 단계에 있는 명령어 기준으로 이미 2개 더 앞선 주소를 페치하고 있습니다. `B`/`BL`의 분기 대상 주소는 이 `PC+8`을 기준으로 상대 오프셋을 더해서 계산됩니다.

**✅ 실측 — 인코딩에서 거꾸로 계산해 보기**

```
$ arm-linux-gnueabihf-objdump -d 05_branch_cond.o
   0:	ea000018 	b	68 <target>
```

`ea000018`의 하위 24비트(imm24)는 `0x000018`(십진수 24)입니다. Arm 매뉴얼의 규칙대로 계산하면 이렇습니다.

```
목표 주소 = (자기 주소 + 8) + (imm24를 부호 확장한 뒤 2비트 왼쪽으로 시프트한 값)
         = (0x00 + 8) + (24 * 4)
         = 8 + 96
         = 104 = 0x68
```

`objdump`가 알려 준 `68 <target>`과 정확히 일치합니다. `ADR` 의사명령어의 결과에서도 같은 규칙이 드러납니다.

```
$ arm-linux-gnueabihf-objdump -d 12_misc2.o
   c:	e28f0004 	add	r0, pc, #4      ← ADR r0, target (target은 0x18)
```

`ADR`이 있는 주소는 `0xc`입니다. 그 자리에서 `PC`를 읽으면 `0xc + 8 = 0x14`이고, 거기에 `#4`를 더하면 `0x18`, 즉 `target`의 주소와 맞습니다. 손으로 `PC`를 계산에 쓸 때(직접 만든 점프 테이블 등)는 이 "+8"을 반드시 기억해야 합니다. 보통은 어셈블러(`ADR`, `LDR =`, `B`)가 대신 계산해 주므로 직접 셈할 일은 드뭅니다.

### A.5.2 BLX(즉시값)은 조건부로 쓸 수 없다

`BLX label`(레지스터가 아니라 라벨을 목적지로 쓰는 형태)은 A32에서 Thumb 상태로 전환하며 호출하는 명령어입니다. 상태 전환이 걸려 있어서, 이 형태만은 **조건부 코드를 붙일 수 없고 항상 무조건 실행**됩니다. 인코딩에서도 이 사실이 드러납니다.

```
$ arm-linux-gnueabihf-objdump -d 05_branch_cond.o
   4:	eb000017 	bl	68 <target>       ← BL은 cond 필드가 1110(AL)
   c:	fa000015 	blx	68 <target>      ← BLX(즉시값)는 cond 필드 자리가 1111(무조건)
```

`BL`의 최상위 니블은 `e`(`1110`=AL)인데, `BLX`(즉시값 형태)의 최상위 니블은 `f`(`1111`)입니다. 이 `1111`은 조건부 코드가 아니라 **"무조건 실행 명령어 전용 인코딩 공간"** 을 나타내는 특별한 값입니다. A.7.3절에서 이 공간을 다시 설명합니다.

---

## A.6 조건부 코드와 조건부 실행

### A.6.1 16개 조건부 코드 전체 표

조건부 코드가 무엇이고 왜 있는지는 **12.1절**에서 실행 결과로 확인했습니다. 부호 있는 비교와 부호 없는 비교가 왜 다른 답을 내는지도 마찬가지입니다. 이 표는 그 내용에 **인코딩 값**을 추가한 참조용입니다.

| 이름 | cond 필드(4비트) | 16진수 | 플래그 조건 | 뜻 |
|---|---|---|---|---|
| `EQ` | `0000` | `0x0` | `Z==1` | 같다 |
| `NE` | `0001` | `0x1` | `Z==0` | 다르다 |
| `CS`/`HS` | `0010` | `0x2` | `C==1` | 부호 없이 크거나 같다 |
| `CC`/`LO` | `0011` | `0x3` | `C==0` | 부호 없이 작다 |
| `MI` | `0100` | `0x4` | `N==1` | 음수 |
| `PL` | `0101` | `0x5` | `N==0` | 0 또는 양수 |
| `VS` | `0110` | `0x6` | `V==1` | 오버플로 있음 |
| `VC` | `0111` | `0x7` | `V==0` | 오버플로 없음 |
| `HI` | `1000` | `0x8` | `C==1 && Z==0` | 부호 없이 크다 |
| `LS` | `1001` | `0x9` | `C==0 \|\| Z==1` | 부호 없이 작거나 같다 |
| `GE` | `1010` | `0xA` | `N==V` | 부호 있게 크거나 같다 |
| `LT` | `1011` | `0xB` | `N!=V` | 부호 있게 작다 |
| `GT` | `1100` | `0xC` | `Z==0 && N==V` | 부호 있게 크다 |
| `LE` | `1101` | `0xD` | `Z==1 \|\| N!=V` | 부호 있게 작거나 같다 |
| `AL` | `1110` | `0xE` | (항상 참) | 무조건(생략 시 기본값) |
| (예약/무조건 전용) | `1111` | `0xF` | - | A.6.3절 참고 |

이 표는 명령어의 최상위 4비트(bit[31:28])에 그대로 들어갑니다. A.5.2절에서 `BL`의 `eb000017`은 cond가 `1110`이었습니다. `BLX`의 `fa000015`는 cond 자리가 `1111`이었습니다. 이것이 그 증거입니다.

**✅ 실측 — 15개 조건부 분기 전체를 한 번에 조립해서 cond 필드 확인** (`/home/claude/book/code/appA/05_branch_cond.s`)

```
$ arm-linux-gnueabihf-objdump -d 05_branch_cond.o
  2c:	0a00000d 	beq	68 <target>
  30:	1a00000c 	bne	68 <target>
  34:	ca00000b 	bgt	68 <target>
  38:	ba00000a 	blt	68 <target>
  3c:	aa000009 	bge	68 <target>
  40:	da000008 	ble	68 <target>
  44:	2a000007 	bcs	68 <target>
  48:	3a000006 	bcc	68 <target>
  4c:	4a000005 	bmi	68 <target>
  50:	5a000004 	bpl	68 <target>
  54:	6a000003 	bvs	68 <target>
  58:	7a000002 	bvc	68 <target>
  5c:	8a000001 	bhi	68 <target>
  60:	9a000000 	bls	68 <target>
  64:	eaffffff 	b	68 <target>       ← BAL은 조건부 코드 없이 그냥 b로 출력된다
```

각 줄의 최상위 16진수 니블이 위 표의 16진수 열과 정확히 일치합니다. 예를 들어 `beq`는 `0`이고 `bne`는 `1`입니다. `bgt`는 `c`이고 `blt`는 `b`입니다. `BAL`(무조건)은 어차피 조건이 없는 `B`와 똑같은 뜻입니다. 그래서 `objdump`는 그냥 `b`로 보여 줍니다.

### A.6.2 조건부 실행 — 분기 없이 조건 처리하기

A32의 독특한 특징은 **거의 모든 명령어**에 조건부 코드를 붙일 수 있다는 점입니다. "조건부 분기"가 아니라 "조건부 실행" 자체가 명령어 단위로 가능합니다. `ADDEQ`는 "EQ일 때만 더하고, 아니면 아무것도 안 한다"는 뜻입니다. 12.1절의 `MOVGT`/`MOVLE` 예제(분기 없이 `max(25, 40)` 고르기)가 이미 이걸 실행 결과로 보여 주었습니다.

**✅ 실측**

```
$ arm-linux-gnueabihf-objdump -d 05_branch_cond.o
  14:	e1500001 	cmp	r0, r1
  18:	02822001 	addeq	r2, r2, #1
  1c:	12822002 	addne	r2, r2, #2
  20:	c2822003 	addgt	r2, r2, #3
  24:	d2822004 	addle	r2, r2, #4
  28:	03a00001 	moveq	r0, #1
```

`ADDEQ`의 최상위 니블이 `0`(EQ), `ADDNE`가 `1`(NE), `ADDGT`가 `c`(GT), `ADDLE`가 `d`(LE)입니다. 같은 `ADD` 명령어에 조건부 코드 필드만 다르게 들어간 것을 볼 수 있습니다. 분기가 하나도 없어서 파이프라인을 비우지(flush) 않아도 됩니다. 다만 짧은 코드에서만 이득이고, 몸통이 긴 블록에는 오히려 `B`가 낫습니다. Thumb-2의 `IT` 명령어(A.11절)도 같은 목적을 다른 방식으로 구현한 것입니다.

### A.6.3 예약 공간(0b1111) — "무조건 실행 전용" 명령어들

cond 필드가 `1111`인 자리는 원래 예약되어 있었습니다. 하지만 ARMv5 이후로 **"조건부로 실행할 수 없는 명령어"** 전용 공간으로 쓰입니다. `DMB`·`DSB`·`ISB`(A.9절)와 `BLX label`(A.5.2절)이 여기 해당합니다.

**✅ 실측 — DMB는 cond 필드가 항상 0xF다**

```
$ arm-linux-gnueabihf-objdump -d 06_status_misc.o
  18:	f57ff05f 	dmb	sy
```

`f57ff05f`의 최상위 니블이 `f`입니다. `DMBEQ`처럼 조건을 붙이려고 하면 어셈블러가 거부합니다. 메모리 배리어는 실행 흐름과 상관없이 하드웨어 순서를 강제해야 하는 명령어입니다. 그래서 애초에 "조건에 따라 걸렀다 안 걸렀다" 하는 개념 자체가 성립하지 않습니다.

---

## A.7 상태 레지스터 접근 (MRS/MSR)

`CPSR`이 무엇이고 각 비트가 무슨 뜻인지는 **10장·14장**에서 다룹니다. 유저 모드에서 `MSR`로 CPSR의 어느 부분을 실제로 바꿀 수 있는지는 **12.5절**에서 실행 결과로 이미 확인했습니다(요약: control 바이트는 조용히 무시되고, flags 바이트는 바뀝니다). 여기서는 문법만 정리합니다.

| 명령어 | 문법 | 하는 일 |
|---|---|---|
| `MRS` | `MRS Rd, CPSR` 또는 `MRS Rd, SPSR` | 상태 레지스터 전체를 일반 레지스터로 읽어 온다 |
| `MSR` | `MSR CPSR_<field>, Rn` 또는 `MSR CPSR_<field>, #imm` | 상태 레지스터의 일부 필드에 쓴다 |

`<field>`는 CPSR의 32비트를 4개의 8비트 바이트로 나눈 것 중 어디에 쓸지 고르는 접미사입니다. 여러 개를 동시에 골라도 됩니다(`_fc`처럼).

| 필드 문자 | 뜻 | 비트 위치 | 들어 있는 것 |
|---|---|---|---|
| `c` | control | [7:0] | 인터럽트 마스크(I·F), 모드 번호(M[4:0]) |
| `x` | extension | [15:8] | (ARMv7에서는 대부분 예약됨) |
| `s` | status | [23:16] | (ARMv7에서는 대부분 예약됨) |
| `f` | flags | [31:24] | 조건 플래그(N·Z·C·V), Q 비트 |

**✅ 실측** (`/home/claude/book/code/appA/06_status_misc.s`)

```
$ arm-linux-gnueabihf-objdump -d 06_status_misc.o
   0:	e10f0000 	mrs	r0, CPSR
   4:	e14f0000 	mrs	r0, SPSR
   8:	e121f000 	msr	CPSR_c, r0
   c:	e128f000 	msr	CPSR_f, r0
  10:	e129f000 	msr	CPSR_fc, r0
  14:	e161f000 	msr	SPSR_c, r0
```

CPSR의 전체 비트 배치는 **14장 ARMv7 동작 모드**와 **부록C 레지스터 레퍼런스**를 참고하세요. 모드 번호가 정확히 어느 비트인지, I·F·T 비트가 무엇인지가 거기 나옵니다. 이 부록에서는 접근 명령어의 문법까지만 다룹니다.

---

## A.8 메모리 배리어 명령어 (DMB/DSB/ISB)

**이 세 명령어가 왜 필요한지**(리오더링이 왜 일어나는지, 어떤 상황에서 어떤 배리어를 골라야 하는지)는 **23장 메모리 모델과 배리어**, 특히 23.5절·23.6절에서 개념과 실행 결과로 자세히 다룹니다. 여기서는 문법과 옵션 키워드만 정리합니다.

```
DMB {option}      @ Data Memory Barrier — 메모리 접근 순서만 강제한다
DSB {option}      @ Data Synchronization Barrier — 앞선 메모리 접근이 끝날 때까지 기다린다
ISB {option}      @ Instruction Synchronization Barrier — 파이프라인을 비우고 명령어를 다시 가져온다
```

`option`을 생략하면 `SY`(전체 시스템, System)가 기본값입니다.

**✅ 실측 — 옵션별 인코딩과, 어셈블러 입력과 objdump 출력 이름이 다른 경우** (`/home/claude/book/code/appA/13_dmb_options.s`)

```
$ arm-linux-gnueabihf-objdump -d 13_dmb_options.o
   0:	f57ff05f 	dmb	sy
   4:	f57ff05e 	dmb	st
   8:	f57ff05b 	dmb	ish
   c:	f57ff05a 	dmb	ishst
  10:	f57ff057 	dmb	un        ← 소스에는 NSH라고 썼다
  14:	f57ff056 	dmb	unst      ← 소스에는 NSHST라고 썼다
  18:	f57ff053 	dmb	osh
  1c:	f57ff052 	dmb	oshst
```

여기서 정직하게 짚어야 할 점이 하나 있습니다. 소스 코드에는 `DMB NSH`·`DMB NSHST`라고 썼습니다. `objdump`는 `un`·`unst`로 출력합니다. 인코딩 값(옵션 필드 `0111`, `0110`)은 완전히 같습니다. 그저 이 binutils 버전의 역어셈블러가 예전 이름("Un-shareable"의 약자 `un`)으로 출력할 뿐입니다. Arm 공식 매뉴얼은 이 도메인을 Non-shareable(`NSH`)이라고 부릅니다. 즉 어느 이름을 봐도 같은 것을 가리킨다는 것만 기억하면 됩니다.

`DSB`도 옵션 종류는 동일합니다.

```
$ arm-linux-gnueabihf-objdump -d 13_dmb_options.o
  20:	f57ff04f 	dsb	sy
  24:	f57ff04e 	dsb	st
  28:	f57ff04b 	dsb	ish
  2c:	f57ff04a 	dsb	ishst
  38:	f57ff043 	dsb	osh
  3c:	f57ff042 	dsb	oshst
  40:	f57ff06f 	isb	sy
```

리눅스 커널 헤더에서 실제로 어떤 옵션을 쓰는지 확인할 수 있습니다. 헤더 경로는 `/tmp/linux-src/arch/arm/include/asm/barrier.h`입니다.

```
$ grep -n "dmb\|dsb\|isb" arch/arm/include/asm/barrier.h
19:#define isb(option) __asm__ __volatile__ ("isb " #option : : : "memory")
20:#define dsb(option) __asm__ __volatile__ ("dsb " #option : : : "memory")
21:#define dmb(option) __asm__ __volatile__ ("dmb " #option : : : "memory")
65:#define rmb()		dsb()
67:#define dma_rmb()	dmb(osh)
68:#define dma_wmb()	dmb(oshst)
77:#define __smp_mb()	dmb(ish)
79:#define __smp_wmb()	dmb(ishst)
```

CPU 사이의 동기화(`__smp_*`)에는 Inner Shareable(`ish`)을 씁니다. DMA 장치와의 동기화(`dma_*`)에는 Outer Shareable(`osh`)을 쓰는 것이 보입니다. 어느 도메인을 고를지의 기준은 23.6절에서 자세히 설명합니다.

> **⚠️ 정직한 한계 — 구형 코어에서의 MCR 기반 배리어**
> 위 헤더 118~140번째 줄 근처를 보면 `ARM_V6`(ARMv6) 전용 코드 경로가 있습니다. 거기서는 `DMB`/`DSB`/`ISB` 명령어 대신 `MCR p15, 0, %0, c7, c10, 5` 같은 코프로세서 명령어로 같은 일을 합니다. `DMB`/`DSB`/`ISB`는 ARMv7부터 정식 명령어로 추가된 것입니다. 그 이전 아키텍처(ARMv6 이하)는 CP15 코프로세서 명령어로 흉내 냈습니다. 이 부록은 ARMv7 기준이므로 ARMv6 인코딩은 실측하지 않았습니다.

---

## A.9 코프로세서 명령어 (MCR/MRC)

ARM은 프로세서 상태 제어의 상당 부분을 **코프로세서(coprocessor)** 라는 별도 레지스터 뱅크로 뺐습니다. 그중 `p15`(CP15, 시스템 제어 코프로세서)가 MMU·캐시·TLB 설정을 담당합니다. MMU·캐시 설정의 개념은 관련 장(가상 메모리·캐시를 다루는 장)에서 다룹니다. 여기서는 명령어 문법만 정리합니다.

| 명령어 | 문법 | 하는 일 |
|---|---|---|
| `MCR` | `MCR p<cp>, <op1>, Rt, Crn, Crm, <op2>` | 일반 레지스터 `Rt`의 값을 코프로세서 레지스터에 쓴다(ARM → Coprocessor) |
| `MRC` | `MRC p<cp>, <op1>, Rt, Crn, Crm, <op2>` | 코프로세서 레지스터 값을 일반 레지스터 `Rt`로 읽어 온다(Coprocessor → ARM) |

`p<cp>`는 코프로세서 번호(시스템 제어는 항상 `p15`), `Crn`·`Crm`은 코프로세서 안의 "레지스터 번호"(`c0`~`c15`), `op1`·`op2`는 그 레지스터의 세부 기능을 고르는 부가 숫자입니다. `MCR`인지 `MRC`인지는 이름 순서로 외우면 헷갈리지 않습니다. **M-C-R**(Move to Coprocessor from aRm)과 **M-R-C**(Move to aRm from Coprocessor)입니다.

**✅ 실측**

```
$ arm-linux-gnueabihf-objdump -d 06_status_misc.o
  38:	ee070fba 	mcr	15, 0, r0, cr7, cr10, {5}
  3c:	ee100f10 	mrc	15, 0, r0, cr0, cr0, {0}
```

리눅스 커널의 실제 CP15 사용 예입니다. 출처는 `/tmp/linux-src/arch/arm/mm/proc-v7.S`입니다.

```
$ grep -n "mcr\s*p15\|mrc\s*p15" arch/arm/mm/proc-v7.S
34:	mrc	p15, 0, r0, c1, c0, 0		@ ctrl register
37:	mcr	p15, 0, r0, c1, c0, 0		@ disable caches
57:	mrc	p15, 0, r2, c1, c0, 0		@ ctrl register
60:	mcr	p15, 0, r2, c1, c0, 0		@ disable MMU
88:2:	mcr	p15, 0, r0, c7, c10, 1		@ clean D entry
118:	mcr	p15, 0, r3, c7, c5, 0		@ ICIALLU
123:	mcr	p15, 0, r3, c7, c5, 6		@ flush BTAC/BTB
136:	mrc	p15, 0, r4, c13, c0, 0	@ FCSE/PID
137:	mrc	p15, 0, r5, c13, c0, 3	@ User r/o thread ID
140:	mrc	p15, 0, r6, c3, c0, 0	@ Domain ID
```

`mrc p15, 0, r0, c1, c0, 0`로 "제어 레지스터(SCTLR)"를 읽습니다. 원하는 비트를 손으로 바꿉니다. 그리고 `mcr p15, 0, r0, c1, c0, 0`로 다시 써서 MMU나 캐시를 켜고 끕니다. 이 "읽고-바꾸고-쓰기" 패턴이 CP15를 다루는 코드에서 가장 흔한 관용구입니다.

> **⚠️ 정직한 한계 — CP15 레지스터 전체 목록**
> `c0`~`c15`, `op1`, `op2` 조합으로 만들 수 있는 CP15 레지스터는 수십 개가 넘고, 코어 구현에 따라 달라지는 것도 있습니다. 이 부록은 `MCR`/`MRC` **명령어 자체의 문법**만 검증했습니다. 개별 CP15 레지스터의 의미는 두 곳을 근거로 확인하시길 권합니다. Arm Architecture Reference Manual ARMv7-A/R(통칭 "ARM ARM")의 B4장, 또는 실제로 그 레지스터를 쓰는 커널 코드의 주석입니다.
>
> `MCRR`/`MRRC`(64비트를 두 레지스터로 주고받는 형태)와 `CDP`(코프로세서 데이터 처리)도 CP15 명령어군에 속하지만, 이 부록에서는 실측하지 않았습니다.

---

## A.10 비트 조작·확장·기타 유용한 명령어

ARMv7에서 자주 쓰이는, 그러나 앞의 큰 분류에 딱 들어맞지 않는 명령어들을 모았습니다.

| 명령어 | 하는 일 | 쓰임 |
|---|---|---|
| `CLZ Rd, Rm` | Count Leading Zeros. `Rm`의 최상위 비트부터 0이 몇 개 연속되는지 센다 | 최상위 설정 비트 찾기, log2 근사, 우선순위 인코더 |
| `BFC Rd, #lsb, #width` | Bit Field Clear. `Rd`의 `[lsb, lsb+width)` 비트를 0으로 지운다 | 레지스터 값의 특정 필드만 지울 때 |
| `BFI Rd, Rn, #lsb, #width` | Bit Field Insert. `Rn`의 하위 `width`비트를 `Rd`의 `[lsb, lsb+width)` 자리에 끼워 넣는다 | 특정 필드만 갈아 끼울 때 |
| `UBFX Rd, Rn, #lsb, #width` | Unsigned Bit Field Extract. `Rn`에서 필드를 뽑아 0으로 확장한다 | 비트 필드 읽기 |
| `SBFX Rd, Rn, #lsb, #width` | Signed Bit Field Extract. `Rn`에서 필드를 뽑아 부호 확장한다 | 부호 있는 비트 필드 읽기 |
| `REV Rd, Rm` | 32비트 전체의 바이트 순서를 뒤집는다 | 엔디언 변환(빅↔리틀) |
| `REV16 Rd, Rm` | 16비트씩 끊어서 바이트 순서를 뒤집는다 | 하프워드 단위 엔디언 변환 |
| `RBIT Rd, Rm` | 32비트 전체의 **비트** 순서를 뒤집는다(바이트가 아니라 비트) | 일부 통신·CRC 계산 |
| `SXTB`/`UXTB Rd, Rm{, ROR #n}` | 바이트 하나를 부호/0 확장해서 32비트로 만든다(먼저 `n`비트 회전 가능) | 좁은 타입을 레지스터 폭으로 확장 |
| `SXTH`/`UXTH Rd, Rm{, ROR #n}` | 하프워드 하나를 부호/0 확장한다 | 좁은 타입을 레지스터 폭으로 확장 |
| `NOP` | 아무것도 안 한다(실제로는 `MOV r0, r0`의 별명) | 정렬용 채움, 타이밍 조정 |
| `WFI` | Wait For Interrupt. 인터럽트가 올 때까지 저전력 대기 | 유휴(idle) 루프 |
| `WFE` | Wait For Event. 이벤트가 올 때까지 저전력 대기 | 스핀락 대기, 저전력 동기화 |
| `SEV` | Send Event. 다른 코어의 `WFE` 대기를 깨운다 | `WFE`와 짝을 이루는 동기화 |
| `SVC #imm` | 시스템 콜 트랩(구 `SWI`) | 12.4절에서 자세히 다룸 |

**✅ 실측** (`/home/claude/book/code/appA/10_bitfield_extra.s`)

```
$ arm-linux-gnueabihf-objdump -d 10_bitfield_extra.o
   0:	e16f0f11 	clz	r0, r1
   4:	e7cb021f 	bfc	r0, #4, #8
   8:	e7cb0211 	bfi	r0, r1, #4, #8
   c:	e7e70251 	ubfx	r0, r1, #4, #8
  10:	e7a70251 	sbfx	r0, r1, #4, #8
  14:	e6bf0f31 	rev	r0, r1
  18:	e6bf0fb1 	rev16	r0, r1
  1c:	e6ff0f31 	rbit	r0, r1
  20:	e6af0071 	sxtb	r0, r1
  24:	e6bf0071 	sxth	r0, r1
  28:	e6ef0071 	uxtb	r0, r1
  2c:	e6ff0071 	uxth	r0, r1
  30:	e6af0471 	sxtb	r0, r1, ror #8
```

```
$ arm-linux-gnueabihf-objdump -d 06_status_misc.o
  40:	e1a00000 	nop			@ (mov r0, r0)
  44:	e320f003 	wfi
  48:	e320f002 	wfe
  4c:	e320f004 	sev
  50:	ef000000 	svc	0x00000000
  54:	ef900123 	svc	0x00900123
```

`SVC`의 하위 24비트가 즉시값 그대로 인코딩에 들어가는 것도 확인됩니다(`ef900123`의 하위 24비트가 정확히 `0x900123`). 리눅스에서는 이 즉시값을 실제로 쓰지 않습니다(항상 `SVC #0`). 시스템 콜 번호는 대신 `r7`에 따로 담습니다. 이 규칙은 12.4절과 20~21장에서 다룹니다.

---

## A.11 Thumb/Thumb-2 짧은 참고

Thumb은 같은 ARM 코어가 실행할 수 있는 **16비트(일부는 32비트) 명령어 집합**입니다. 코드 크기가 작아진다는 장점이 있습니다. Thumb 전체를 이 부록에서 다루지는 않습니다. A32와 가장 크게 다른 점 하나만 짚습니다. **Thumb(T32)의 좁은 16비트 명령어는 대부분 조건부 코드를 붙일 수 없습니**다. A32는 명령어마다 `EQ`·`GT` 같은 접미사를 자유롭게 붙입니다. Thumb-2는 그 대신 `IT`(If-Then)라는 별도 명령어를 씁니다. `IT`는 **뒤따르는 최대 4개 명령어**에 조건을 미리 선언합니다.

```
IT{x{y{z}}}  cond        @ 뒤따르는 1~4개 명령어의 조건을 미리 정한다
                          @ x·y·z는 각각 T(then, cond와 같은 조건) 또는 E(else, 반대 조건)
```

**✅ 실측** (`/home/claude/book/code/appA/07_thumb_it.s`, `.thumb` 모드로 조립)

```
$ arm-linux-gnueabihf-objdump -d 07_thumb_it.o
   0:	4288      	cmp	r0, r1
   2:	bf0c      	ite	eq
   4:	2201      	moveq	r2, #1
   6:	2202      	movne	r2, #2
   8:	2800      	cmp	r0, #0
   a:	bfc2      	ittt	gt
   c:	3001      	addgt	r0, #1
   e:	3101      	addgt	r1, #1
  10:	3a01      	subgt	r2, #1
```

`ITE EQ`는 "다음 두 명령어 중 첫째는 EQ일 때, 둘째는 반대(NE)일 때 실행하라"는 뜻입니다. 실제로 `MOVEQ`·`MOVNE`가 그 뒤에 바로 옵니다. `ITTT GT`는 "다음 세 명령어 모두 GT일 때 실행하라"는 뜻이고, 실제로 `ADDGT`·`ADDGT`·`SUBGT` 세 줄이 뒤따릅니다. `IT` 블록 안에 있는 명령어에는 반드시 정해진 조건부 코드 접미사를 정확히 붙여 써야 합니다. 어셈블러가 `IT`가 선언한 조건과 실제로 뒤따르는 명령어의 접미사가 맞는지 검사합니다.

또한 Thumb-2는 32비트 폭 명령어도 섞어 씁니다. 아래 `ADD r0, r1, r2`는 좁은 16비트로 표현할 수 없는 형태입니다. 그래서 어셈블러가 자동으로 32비트 Thumb-2 인코딩(`.w` 접미사)을 골랐습니다.

```
$ arm-linux-gnueabihf-objdump -d 07_thumb_it.o
  12:	0088      	lsls	r0, r1, #2
  14:	1888      	adds	r0, r1, r2
  16:	eb01 0002 	add.w	r0, r1, r2
  1a:	e7ff      	b.n	1c <target>
```

`ADDS r0, r1, r2`(16비트, `1888`)와 `ADD r0, r1, r2`(32비트, `eb01 0002`)를 나란히 놓아 봅시다. Thumb-2에서는 **같은 뜻의 명령어라도 플래그를 갱신하느냐**(`S` 접미사가 실질적으로 강제되느냐)에 따라 인코딩 길이가 달라집니다. 어떤 경우는 16비트로 압축되고, 어떤 경우는 32비트로 늘어납니다.

> **⚠️ 정직한 한계 — Thumb/Thumb-2 전체 명령어 집합**
> 이 부록은 A32(ARM 상태) 명령어를 중심으로 다룹니다. Thumb의 16비트 좁은 인코딩은 A32와 다른 별도의 인코딩 표를 가지고 있고, 그 전부를 다루지는 않았습니다. Thumb 전용 세부 문법이 필요하면 Arm Architecture Reference Manual의 Thumb 인코딩 장을 참고하시길 권합니다.

---

## A.12 VFP/NEON 아주 간단히

부동소수점과 SIMD(NEON)는 ARMv7-A에서 **선택 사항(옵션)** 확장입니다. 코어에 따라 없을 수도 있습니다. 이 부록은 명령어 레퍼런스이지 부동소수점 프로그래밍 가이드가 아닙니다. 그래서 존재를 알려 주는 최소한의 예시만 싣고, 자세한 것은 정직하게 ARM 공식 매뉴얼로 넘깁니다.

**✅ 실측 — VFP 스칼라 명령어 최소 예제** (`/home/claude/book/code/appA/11_vfp_neon_brief.s`, `-mfpu=neon` 옵션으로 조립)

```
$ arm-linux-gnueabihf-as -mfpu=neon -o test.o test.s
$ arm-linux-gnueabihf-objdump -d test.o
   0:	eeb70a00 	vmov.f32	s0, #112	@ 0x3f800000  1.0
   4:	ee301a20 	vadd.f32	s2, s0, s1
   8:	ed900a00 	vldr	s0, [r0]
   c:	ed800a00 	vstr	s0, [r0]
  10:	ee100a10 	vmov	r0, s0
  14:	eebd0ac0 	vcvt.s32.f32	s0, s0
```

`s0`~`s31`은 단정도(32비트) 부동소수점 레지스터입니다. `VLDR`/`VSTR`은 `LDR`/`STR`과 비슷한 모양으로 부동소수점 레지스터를 메모리와 주고받고, `VMOV`는 부동소수점 레지스터와 일반 레지스터 사이를 오갑니다. `VCVT`는 정수↔부동소수점 변환입니다.

> **⚠️ 정직한 한계 — NEON을 포함한 전체 부동소수점/SIMD 명령어**
> NEON(SIMD, `q0`~`q15`·`d0`~`d31` 레지스터를 쓰는 벡터 연산)은 명령어 수가 아주 많습니다. 데이터 타입(정수/부동소수점, 폭, 부호 유무)별로 인코딩도 세밀하게 갈라집니다. 이 부록에서는 의도적으로 그 전체를 다루지 않았습니다. 확인하지 않은 인코딩을 기억만으로 적어 놓는 것이 이 책의 원칙에 어긋나기 때문입니다. NEON을 실제로 쓸 계획이라면 Arm Architecture Reference Manual ARMv7-A/R의 A7장(부동소수점)·A8장(NEON)을 근거로 삼으시길 권합니다. 또는 Arm이 공개한 NEON Programmer's Guide도 좋습니다.

---

## A.13 자주 헷갈리는 것

### LDR (레지스터 로드) vs `LDR Rd, =value` (의사명령어)

이름은 같지만 완전히 다른 두 가지입니다. `LDR r0, [r1]`은 진짜 메모리 접근 명령어입니다. `LDR r0, =0x12345678`은 의사명령어입니다. 어셈블러가 "필요하면 리터럴 풀을 만들고, 아니면 `MOV`로 바꿔치기"까지 해 줍니다. A.3.3절에서 실측한 대로, `=` 뒤의 값에 따라 실제로 나오는 기계어의 **개수와 종류가 달라집니**다. 디스어셈블리를 보기 전까지 몇 바이트인지 장담하면 안 됩니다.

### STMFD vs STMDB (그리고 LDMFD vs LDMIA)

이름은 다르지만 **똑같은 명령어**입니다. A.4.2절에서 실측한 대로, `STMFD sp!, {...}`와 `STMDB sp!, {...}`는 완전히 같은 기계어를 만듭니다. 바이트 단위로 비교해도 `e92d...`로 정확히 일치합니다. `FD`는 "Full Descending 스택 관점"에서 붙인 이름입니다. `DB`는 "Decrement Before 주소 지정 관점"에서 붙인 이름입니다. 어셈블러 입장에서는 둘 다 하나의 인코딩일 뿐입니다. `LDMFD`/`LDMIA`도 마찬가지입니다.

### CMP vs SUBS

둘 다 "빼기"를 계산합니다. 그리고 똑같은 방식으로 플래그(N·Z·C·V)를 남깁니다. 차이는 딱 하나, **결과를 레지스터에 쓰느냐**입니다. `CMP Rn, Op2`는 결과를 버리고 플래그만 남깁니다. `SUBS Rd, Rn, Op2`는 결과를 `Rd`에 쓰면서 플래그도 남깁니다. "값은 그대로 두고 크기만 비교하고 싶다"면 `CMP`, "빼기 결과도 실제로 쓰고 싶다"면 `SUBS`를 씁니다. 다만 A.1.1절에서 확인한 대로 이 둘은 별개의 인코딩입니다. opcode 필드 자체가 다릅니다. `CMP`는 `1010`이고 `SUB`는 `0010`입니다. 그래서 "`CMP`는 결과를 버리는 `SUBS`의 특수한 경우"라고 외우면 안 됩니다. 대신 "계산과 플래그 규칙은 같지만 인코딩이 다른 남남"이라고 기억하는 편이 정확합니다.

### MOV Rd, Rn, LSL #n vs LSL Rd, Rn, #n

A.1.2절에서 실측한 대로 이 둘은 **완전히 같은 인코딩**입니다. `LSL`·`LSR`·`ASR`·`ROR`·`RRX`는 "시프트가 걸린 `MOV`"를 더 읽기 쉽게 부르는 별명일 뿐입니다. `objdump`는 항상 별명 쪽으로 보여 줍니다.

### CMP의 피연산자 순서, 부호 있는/없는 조건

12.1절에서 실행 결과로 이미 확인한 함정입니다. `CMP r0, r1` 다음의 `BGT`는 "r0이 r1보다 크냐"를 묻습니다. 앞에 쓴 것이 주인공입니다(`Rn - Op2`를 계산하기 때문입니다). 그리고 크기·주소·개수처럼 음수가 없는 값은 `HS`/`LO`/`HI`/`LS`(부호 없음)로 비교해야 합니다. 부호 있는 정수는 `GE`/`LT`/`GT`/`LE`(부호 있음)로 비교해야 합니다. 이 둘을 섞어 쓰면 버그가 생깁니다. 값이 아주 커졌을 때만 나타나서, 찾기가 아주 어려운 버그입니다.

---

## A.14 이 부록에서 다루지 않은 것 — 정직한 한계 총정리

- **CP15 레지스터 하나하나의 의미**: `MCR`/`MRC` 명령어 문법만 다뤘고, 개별 시스템 레지스터의 비트 배치는 다루지 않았습니다. (A.9절)
- **ARMv6 이하에서의 코프로세서 기반 배리어 인코딩**: ARMv7의 `DMB`/`DSB`/`ISB`만 실측했습니다. (A.8절)
- **정수 나눗셈(SDIV/UDIV)**: 코어에 따라 있고 없고가 갈려서 이 부록의 기본 조립 환경에서는 조립되지 않았습니다. (A.2절)
- **NEON SIMD 명령어 전체**: 명령어 수가 매우 많고, 확인하지 않은 인코딩을 적지 않는다는 원칙에 따라 최소한의 VFP 스칼라 예제만 실었습니다. (A.12절)
- **Thumb/Thumb-2의 전체 16비트 인코딩 표**: A32와 다른 명령어 하나만(`IT`) 짚었습니다. (A.11절)
- **`MCRR`/`MRRC`/`CDP` 코프로세서 명령어**: 존재만 언급했고 실측하지 않았습니다. (A.9절)

이 목록에 없는 나머지는 전부 이 샌드박스에서 실제로 확인한 결과입니다. `arm-linux-gnueabihf-as`로 조립하고 `arm-linux-gnueabihf-objdump -d`로 역어셈블했습니다. 표시가 안 된 인코딩 값은 없습니다.

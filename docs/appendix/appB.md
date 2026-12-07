---
title: "부록B ARMv8(A64) 어셈블리 명령어 레퍼런스"
appendixLetter: "B"
prevTitle: "부록A ARMv7(A32) 어셈블리 명령어 레퍼런스"
prevLink: "/appendix/appA"
nextTitle: "부록C ARMv7·ARMv8 레지스터 레퍼런스"
nextLink: "/appendix/appC"
---
## 이 부록을 읽는 법

이 부록은 **찾아보는 책**입니다. 11~13장, 15장, 18장, 20~22장, 23장에서 A64 어셈블리를 이미 배웠습니다. 그 장들은 "왜 이렇게 생겼는가"를 비유와 실습으로 설명했습니다. 이 부록은 그 반대입니다. **비유 없이, 명령어 하나하나를 표로 정리**했습니다. 2부(9~28장)를 공부하다가 "이 명령어 문법이 정확히 뭐였지?"라는 순간에 바로 펼쳐 볼 수 있게 만들었습니다.

몇 가지 약속을 먼저 정합니다.

- **A64(ARMv8 64비트)만 다룹니다.** A32(ARMv7 32비트) 명령어는 부록A(다른 저자가 씁니다)를 보세요. 이 부록 맨 끝 B.11절에 A32와 A64를 나란히 비교하는 표를 실어 두었으니, 두 부록을 같이 읽는 독자는 거기서 시작해도 됩니다.
- **모든 기계어 인코딩은 이 샌드박스에서 실제로 조립하고 역어셈블해서 확인했습니다.** 사용한 도구는 `aarch64-linux-gnu-as`와 `aarch64-linux-gnu-objdump`, 버전은 둘 다 **GNU Binutils 2.42**입니다. 표에 나오는 16진수 기계어는 전부 실제 출력값을 그대로 옮긴 것이지, 손으로 계산하거나 기억에서 끌어온 것이 아닙니다. 검증하지 못한 것은 "검증하지 못했다"고 솔직히 적었습니다(B.13절).
- 표기 규칙: `Xd`/`Xn`/`Xm`은 64비트 레지스터, `Wd`/`Wn`/`Wm`은 32비트 레지스터입니다. `#imm`은 즉시값(상수), `<cond>`는 조건부 코드(B.8절), `<label>`은 분기 대상 라벨입니다. `Xd|Wd`처럼 적으면 그 자리에 64비트 레지스터나 32비트 레지스터나 둘 다 넣을 수 있다는 뜻입니다.
- 이 부록에 나온 명령어의 "왜"는 대부분 다음 장에 있습니다. **개념은 그 장에서, 정확한 문법은 이 부록에서** 확인하는 식으로 같이 쓰세요.

| 이미 배운 장 | 이 부록과의 관계 |
|---|---|
| 11장 어셈블리 첫걸음 | MOV/MOVZ/MOVN/MOVK, 산술·논리, LDR/STR, LDP/STP의 첫 소개 |
| 12장 어셈블리 두걸음 | CMP/CMN/TST, 조건부 코드, B/BL/BR/BLR/RET, B.cond, CBZ/CBNZ/TBZ/TBNZ, CSEL |
| 13장 인라인 어셈블리 | C 안에서 이 명령어들을 쓰는 문법 |
| 15장 ARMv8 익셉션 레벨 | ERET·SVC·HVC·SMC가 EL을 어떻게 오르내리는지 |
| 18장 ARMv8 익셉션 | 익셉션이 나는 순간 하드웨어가 하는 일, ESR_EL1 해독 |
| 20~22장 AAPCS | 레지스터의 "역할"(인자·리턴값·callee-saved), 스택 정렬 규칙 |
| 23장 메모리 모델과 배리어 | DMB/DSB/ISB의 정확한 의미와 도메인 옵션 |
| 25~28장 MMU·트러스트존·가상화·CCA | TLBI/DC/AT/시스템 레지스터가 실제로 하는 일 |
| 45장 커널 동기화 1 | LDXR/STXR/LDAXR/STLXR로 스핀락이 만들어지는 과정 |
| 49장 시스템 콜 | SVC 전후의 레지스터 약속(x8=번호, x0~x5=인자, x0=리턴값) |

레지스터 하나하나의 이름과 AAPCS에서의 역할은 **부록C 레지스터 레퍼런스**에서 표로 정리합니다. 어느 레지스터가 caller-saved인지 같은 세부 내용도 거기 있습니다. 이 부록은 "이 명령어가 레지스터를 어떻게 받는가"까지만 다룹니다.

---

## B.1 레지스터 표기 — Xn과 Wn은 "같은 레지스터의 두 얼굴"

A64에는 범용 레지스터가 32개 있습니다. `X0`~`X30`이 64비트 전체입니다. `X31`이라는 번호는 문맥에 따라 스택 포인터(`SP`)거나 제로 레지스터(`XZR`)를 가리킵니다. 어느 쪽을 가리키는지는 명령어마다 다르며, 부록C에서 명령어별로 정리합니다.

핵심은 이겁니다. **`Xn`과 `Wn`은 서로 다른 레지스터가 아닙니**다. 같은 물리 레지스터를 64비트로 보느냐 32비트로 보느냐의 차이일 뿐입니다. `W0`은 `X0`의 **하위 32비트**입니다.

| 레지스터 이름 | 폭 | 가리키는 것 |
|---|---|---|
| `X0` ~ `X30` | 64비트 | 범용 레지스터 전체 |
| `W0` ~ `W30` | 32비트 | 같은 레지스터의 하위 32비트 |
| `SP` | 64비트 | 스택 포인터 (익셉션 레벨마다 SP_EL0~SP_EL3로 뱅크드, 22장) |
| `XZR` | 64비트 | 제로 레지스터. 읽으면 항상 0, 쓰면 그냥 버려진다 |
| `WZR` | 32비트 | XZR의 32비트 뷰. 역시 항상 0 |

### 확인 — Wn으로 연산하면 상위 32비트가 지워진다

이게 A64 초보자가 가장 자주 놀라는 규칙입니다. **목적지가 `Wd`인 명령어**는 결과를 32비트로 계산합니다. 그 결과를 대응하는 `Xd`에 넣을 때는 상위 32비트를 전부 0으로 채웁니다. "이어 붙이기"가 아니라 "덮어쓰기"입니다.

```asm
// regwidth_run.s — x0을 전부 1로 채운 뒤 w0으로 1을 더해 본다
    mov     x0, #-1                 // x0 = 0xFFFFFFFFFFFFFFFF
    add     w0, w0, #1              // ★ w0(32비트 뷰)로 연산
```

```
$ aarch64-linux-gnu-as -o t.o t.s && aarch64-linux-gnu-ld -static -o t t.o
$ qemu-aarch64-static ./t
x0 = 0xFFFFFFFFFFFFFFFF 로 시작
add w0, w0, #1  실행 후 x0 = 0x0000000000000000
```

`0xFFFFFFFF + 1`을 32비트로 계산하면 `0x100000000`인데 32비트를 넘는 자리올림은 버려지므로 결과는 `0x00000000`입니다. 그리고 이 `0x00000000`을 `x0`에 넣을 때 **상위 32비트도 몽땅 0으로 채워졌습니다.** 만약 "이어 붙이기"였다면 `x0`의 상위 32비트는 그대로 `0xFFFFFFFF`로 남아 결과가 `0xFFFFFFFF00000000`이어야 했겠지만, 실제로는 그렇지 않습니다.

같은 규칙이 기계어 인코딩에도 그대로 드러납니다.

```
$ aarch64-linux-gnu-as -o t.o t.s && aarch64-linux-gnu-objdump -d t.o
   0:	92800000 	mov	x0, #0xffffffffffffffff    	// #-1
   4:	52800041 	mov	w1, #0x2
   8:	52800062 	mov	w2, #0x3
   c:	0b020020 	add	w0, w1, w2
  10:	8b1f03e3 	add	x3, xzr, xzr
  14:	2a1f03e4 	mov	w4, wzr
```

이 규칙 때문에 컴파일러가 만든 코드에도 구분이 남습니다. **C의 `int`(32비트) 변수를 다루는 코드에는 `Wn` 레지스터가 나옵니**다. **`long`이나 포인터(64비트)를 다루는 코드에는 `Xn` 레지스터가 나옵니**다. 83~89장에서 GDB나 `objdump`로 커널·앱 코드를 읽을 때 유용한 단서입니다. `w0`이 보이면 "아, 이건 32비트 값을 다루는구나"라고 바로 읽어낼 수 있습니다.

> **더 깊이 — XZR과 WZR도 같은 관계다**
>
> `XZR`에 쓰면 그냥 버려지고, 읽으면 항상 0이 나옵니다. `WZR`도 마찬가지입니다. 유일한 차이는 폭뿐입니다. 12.1절에서 봤듯이, A64의 `CMP`/`CMN`/`TST`는 전부 "목적지를 XZR/WZR로 준 SUBS/ADDS/ANDS"의 별명(alias)입니다. 제로 레지스터가 있어서 가능한 설계입니다.

---

## B.2 데이터 처리 명령어

### B.2.1 값 옮기기 — MOV·MOVZ·MOVN·MOVK·MVN

A32는 즉시값을 "8비트 + 짝수 자리 회전"이라는 바렐 시프터 방식으로 명령어에 욱여넣었습니다. 자세한 내용은 부록A를 참고하세요. **A64는 이 방식을 버리고, 대신 16비트씩 네 조각으로 나눠서 채우는 방식을 택했습니**다.

| 명령어 | 뜻 | 동작 |
|---|---|---|
| `MOVZ Xd, #imm16, LSL #shift` | MOVe Zero | `Xd = (imm16 << shift)`, 나머지 비트는 전부 0 (`shift`는 0/16/32/48 중 하나) |
| `MOVN Xd, #imm16, LSL #shift` | MOVe Not | `Xd = ~(imm16 << shift)` |
| `MOVK Xd, #imm16, LSL #shift` | MOVe Keep | 그 16비트 조각만 바꾸고 **나머지 비트는 그대로 둔다** |
| `MOV Xd, Xn` | (별명) | 레지스터 그대로 복사. 실제로는 `ORR Xd, XZR, Xn`으로 조립된다 |
| `MOV Xd, #imm` | (별명) | 상황에 맞는 `MOVZ`/`MOVN`/`ORR(즉시값)` 중 하나로 자동 치환된다 |
| `MVN Xd, Xn` (또는 시프트형) | MoVe Not | `Xd = ~Xn`. **레지스터만 받는다** |

64비트 임의의 상수를 만들려면 `MOVZ` 한 번으로 한 조각을 채우고 `MOVK`로 나머지 세 조각을 채웁니다.

```asm
// 예: 0x1111222233334444를 x0에 싣는다
    movz    x0, #0x1111, lsl #48     // x0 = 0x1111_0000_0000_0000
    movk    x0, #0x2222, lsl #32     // x0 = 0x1111_2222_0000_0000
    movk    x0, #0x3333, lsl #16     // x0 = 0x1111_2222_3333_0000
    movk    x0, #0x4444, lsl #0      // x0 = 0x1111_2222_3333_4444
```

```
$ aarch64-linux-gnu-as -o t.o t.s && aarch64-linux-gnu-objdump -d t.o
   0:	d2e22220 	mov	x0, #0x1111000000000000    ← MOVZ를 "mov"라고 역어셈블한다(정규형 별명)
   4:	f2c44440 	movk	x0, #0x2222, lsl #32
   8:	f2a66660 	movk	x0, #0x3333, lsl #16
   c:	f2888880 	movk	x0, #0x4444
```

> **틀리기 쉬운 곳 — `mov x0, #큰수`가 항상 되는 건 아니다**
>
> `mov` 의사명령은 **명령어 한 줄로 표현 가능한 값에만** 씁니다. 네 조각이 전부 서로 다른 값이면 어셈블러가 자동으로 MOVZ+MOVK 세 줄로 풀어 주지 않고, 그냥 에러를 냅니다. 실제로 확인했습니다.
> ```
> $ echo 'mov x1, #0x1122334455667788' | ... as ...
> Error: immediate cannot be moved by a single instruction
> ```
> 이럴 때는 위 예제처럼 `MOVZ`+`MOVK` 세 줄을 손으로 쓰거나, 11장에서 배운 `ldr x0, =값`(리터럴 풀 방식)을 쓰면 됩니다. 반대로 16비트 조각 하나만 0이 아니면(`mov x2, #0x12340000` 같은 경우) `mov` 한 줄로 충분합니다. 어셈블러가 실제로 `MOVZ` 한 줄로 만들어 줍니다.

> **틀리기 쉬운 곳 — MVN과 MOVN은 다른 명령어다** (11장에서 이미 배운 함정, 여기서 문법만 다시 정리)
>
> `MVN`은 **레지스터**를 뒤집고, `MOVN`은 **16비트 즉시값**을 뒤집어 넣습니다. `mvn x0, #0xFF` 같은 코드는 A64에 없습니다.

### B.2.2 산술 — ADD·SUB·ADC·SBC·NEG·NGC

| 명령어 | 동작 | 플래그 갱신(`S` 접미사 있는 버전) |
|---|---|---|
| `ADD Xd, Xn, Xm\|#imm` | `Xd = Xn + operand` | `ADDS`는 NZCV 갱신 |
| `SUB Xd, Xn, Xm\|#imm` | `Xd = Xn - operand` | `SUBS`는 NZCV 갱신 |
| `ADC Xd, Xn, Xm` | `Xd = Xn + Xm + C` (캐리 포함 덧셈) | `ADCS`는 NZCV 갱신 |
| `SBC Xd, Xn, Xm` | `Xd = Xn - Xm - (1-C)` (캐리 포함 뺄셈) | `SBCS`는 NZCV 갱신 |
| `NEG Xd, Xm` | `Xd = -Xm` (별명: `SUB Xd, XZR, Xm`) | `NEGS`는 NZCV 갱신 |
| `NGC Xd, Xm` | `Xd = ~Xm + C` (별명: `SBC Xd, XZR, Xm`) | `NGCS`는 NZCV 갱신 |
| `CMP Xn, Xm\|#imm` | (별명) `SUBS XZR, Xn, operand` — 결과 버리고 플래그만 | 12.1절에서 실제로 증명했다 |
| `CMN Xn, Xm\|#imm` | (별명) `ADDS XZR, Xn, operand` | 위와 동일 |

`ADC`/`SBC`는 32비트 CPU에서 64비트, 128비트 정수를 여러 레지스터로 쪼개 더할 때 씁니다(예: 128비트 덧셈 = `ADDS` 한 번 + `ADC` 한 번).

**즉시값 자리는 12비트뿐입니다.** `ADD`/`SUB`의 즉시값은 "0~4095" 더하기 "LSL #12(선택)"의 조합만 됩니다. 실제로 확인했습니다.

```
$ ... add x0, x1, #4095       ->  913ffc20  add x0, x1, #0xfff        (성공)
$ ... add x0, x1, #1, lsl #12 ->  91400420  add x0, x1, #0x1, lsl #12 (4096을 이렇게 표현, 성공)
$ ... sub x0, x1, #4095, lsl #12 -> d17ffc20  sub x0, x1, #0xfff, lsl #12 (성공)
$ ... add x0, x1, #5000
Error: immediate out of range     ← 4095보다 크고 12비트 시프트로도 못 만드는 값
```

### B.2.3 논리 연산 — AND·ORR·EOR·BIC·ORN·EON, 그리고 TST

| 명령어 | 동작 | 비고 |
|---|---|---|
| `AND Xd, Xn, Xm\|#imm` | `Xd = Xn & operand` | `ANDS`는 NZ 갱신(C=0, V 불변) |
| `ORR Xd, Xn, Xm\|#imm` | `Xd = Xn \| operand` | |
| `EOR Xd, Xn, Xm\|#imm` | `Xd = Xn ^ operand` | |
| `BIC Xd, Xn, Xm` | `Xd = Xn & ~Xm` (비트 클리어) | `BICS`는 NZ 갱신. **즉시값 형태는 없다** |
| `ORN Xd, Xn, Xm` | `Xd = Xn \| ~Xm` | A32(ARM 모드)에는 없고 A64에만 있다 |
| `EON Xd, Xn, Xm` | `Xd = Xn ^ ~Xm` | A64 전용 |
| `TST Xn, Xm\|#imm` | (별명) `ANDS XZR, Xn, operand` | 결과 버리고 플래그만 |

```
$ ... adc x0,x1,x2 / adcs / sbc / sbcs / bic / bics / orn / eon / ands / and(imm) / orr(imm) / eor(imm)
   0:	9a020020 	adc	x0, x1, x2
   4:	ba020020 	adcs	x0, x1, x2
   8:	da020020 	sbc	x0, x1, x2
   c:	fa020020 	sbcs	x0, x1, x2
  10:	8a220020 	bic	x0, x1, x2
  14:	ea220020 	bics	x0, x1, x2
  18:	aa220020 	orn	x0, x1, x2
  1c:	ca220020 	eon	x0, x1, x2
  20:	ea020020 	ands	x0, x1, x2
  24:	92401c20 	and	x0, x1, #0xff
  28:	b2401c20 	orr	x0, x1, #0xff
  2c:	d2401c20 	eor	x0, x1, #0xff
```

> **틀리기 쉬운 곳 — 논리 즉시값은 아무 값이나 되는 게 아니다**
>
> `AND`/`ORR`/`EOR`의 즉시값은 11장에서 예고했듯 **"일정한 간격으로 반복되는 비트 패턴"만** 인코딩할 수 있습니다. 내부적으로 "비트마스크 즉시값"이라는 전용 인코딩을 쓰기 때문입니다. `#0xff`처럼 깔끔한 값은 되지만, 임의의 값은 안 될 수 있습니다. 안 되면 `MOV`(또는 `MOVZ`+`MOVK`)로 레지스터에 값을 만든 뒤 레지스터 형태로 연산해야 합니다.

> **honest 주의 — A64에는 `TEQ`가 없다**
>
> 12.1절의 A32 조건부 코드 표에는 `CMP`·`CMN`·`TST`·`TEQ` 네 개가 나왔습니다. 그런데 **A64에는 `TEQ`가 없습니다.** 실제로 확인했습니다.
> ```
> $ ... teq x0, x1
> Error: unknown mnemonic `teq' -- `teq x0,x1'
> ```
> A64에서 "XOR해서 완전히 같은지" 보고 싶으면 두 가지 길이 있습니다. `EOR Xd, Xn, Xm` 다음에 `CBZ Xd, 라벨`(0이면 같다)을 쓰거나, `EORS`로 플래그를 세우고 `B.EQ`를 씁니다. TEQ 하나로 하던 일을 두 줄로 나눠 하는 셈입니다.

### B.2.4 시프트-레지스터형과 확장-레지스터형 — 두 번째 피연산자를 가공해서 넣기

A64의 데이터 처리 명령어 대부분은 두 번째 소스 레지스터를 **그대로 쓰지 않고 가공해서** 쓸 수 있습니다. `ADD`, `SUB`, `AND`, `ORR`, `CMP` 등이 그렇습니다. 방식은 두 가지입니다.

**① 시프트-레지스터형(shifted register)** — 논리·산술 연산에서 쓴다. 두 레지스터의 폭이 같아야 한다.

| 문법 | 뜻 |
|---|---|
| `..., Xm, LSL #n` | `Xm`을 왼쪽으로 `n`비트 민다 |
| `..., Xm, LSR #n` | 오른쪽으로 밀고 왼쪽은 0으로 채운다(논리 시프트) |
| `..., Xm, ASR #n` | 오른쪽으로 밀고 왼쪽은 부호 비트로 채운다(산술 시프트) |
| `..., Xm, ROR #n` | 오른쪽으로 회전시킨다. **논리 연산(AND/ORR/EOR류)에서만 허용**, ADD/SUB류에는 못 쓴다 |

**② 확장-레지스터형(extended register)** — 주로 덧셈·뺄셈에서, **서로 폭이 다른 레지스터를 섞을 때** 쓴다. 포인터 연산에서 32비트 인덱스를 64비트 주소에 더할 때 자주 나온다.

| 문법 | 뜻 |
|---|---|
| `..., Wm, UXTW #n` | `Wm`을 0으로 채워 64비트로 확장한 뒤 `n`비트 시프트 |
| `..., Wm, SXTW #n` | `Wm`을 부호 확장한 뒤 `n`비트 시프트 |
| `..., Xm, UXTX #n` (또는 `LSL #n`) | 확장 없이 시프트만. SP를 오퍼랜드로 쓸 때 필요한 형태 |

```
$ ... (모두 실제로 조립·역어셈블함)
   0:	8b020c20 	add	x0, x1, x2, lsl #3
   4:	cb421020 	sub	x0, x1, x2, lsr #4
   8:	8b820820 	add	x0, x1, x2, asr #2
   c:	aac22020 	orr	x0, x1, x2, ror #8
  10:	8b224020 	add	x0, x1, w2, uxtw
  14:	8b22c820 	add	x0, x1, w2, sxtw #2
  18:	8b2363ff 	add	sp, sp, x3            ← "add sp,sp,x3,uxtx"라고 썼는데 기본형은 접미사 없이 찍힌다
  1c:	eb01041f 	cmp	x0, x1, lsl #1
```

`add x0, x1, x2, lsl #3`처럼 "레지스터 + (레지스터 << 3)" 형태는 **배열 인덱싱**에서 컴파일러가 즐겨 씁니다. 원소 크기가 8바이트일 때 인덱스에 8을 곱해 더하는 식입니다.

### B.2.5 시프트·비트필드 명령어 — LSL/LSR/ASR/ROR(즉시값형)와 그 사촌들

11장에서 "논리 시프트는 LSR, 산술 시프트는 ASR"이라고 배웠습니다. **A64에서 이 시프트 명령어들은 사실 전부 비트필드 명령어의 별명(alias)입니다.**

| 명령어 | 진짜 정체 | 동작 |
|---|---|---|
| `LSL Xd, Xn, #n` | `UBFM`의 별명 | 왼쪽 시프트, 오른쪽은 0으로 채운다 |
| `LSR Xd, Xn, #n` | `UBFM`의 별명 | 오른쪽 시프트, 왼쪽은 0으로 채운다 |
| `ASR Xd, Xn, #n` | `SBFM`의 별명 | 오른쪽 시프트, 왼쪽은 부호 비트로 채운다 |
| `ROR Xd, Xn, #n` | `EXTR Xd,Xn,Xn,#n`의 별명 | 오른쪽으로 회전 |
| `UBFX Xd, Xn, #lsb, #width` | (원형) | `Xn`의 `lsb`번 비트부터 `width`비트를 뽑아 **부호 없이** `Xd` 하위에 넣는다 |
| `SBFX Xd, Xn, #lsb, #width` | (원형) | 위와 같되 **부호 있게** 확장한다 |
| `BFI Xd, Xn, #lsb, #width` | (원형) | `Xn`의 하위 `width`비트를 `Xd`의 `lsb`번 위치에 끼워 넣는다(나머지 비트는 유지) |
| `UBFIZ`/`SBFIZ Xd, Xn, #lsb, #width` | (원형) | `BFI`와 비슷하지만 `Xd`의 나머지 비트를 0으로 지운다 |
| `EXTR Xd, Xn, Xm, #n` | (원형) | `{Xn:Xm}`을 이어붙인 128비트에서 오른쪽으로 `n`비트 민 뒤 하위 64비트를 뽑는다 |
| `CLZ Xd, Xn` | Count Leading Zeros | 최상위부터 0이 몇 개 연속하는지 센다 |
| `CLS Xd, Xn` | Count Leading Sign bits | 맨 위 부호 비트를 제외하고, 그것과 같은 비트가 몇 개 연속하는지 센다 |
| `RBIT Xd, Xn` | Reverse BITs | 비트 순서를 통째로 뒤집는다 |
| `REV Xd, Xn` | REVerse bytes | 바이트 순서를 뒤집는다(엔디안 변환) |
| `REV16 Wd, Wn` | | 16비트 단위로 바이트를 뒤집는다 |
| `REV32 Xd, Xn` | | 32비트 단위로 바이트를 뒤집는다 |

```
$ ... (전부 실제로 조립·역어셈블함)
   c:	d37cec20 	lsl	x0, x1, #4
  10:	d344fc20 	lsr	x0, x1, #4
  14:	9344fc20 	asr	x0, x1, #4
  18:	93c11020 	ror	x0, x1, #4
  1c:	d3442c20 	ubfx	x0, x1, #4, #8
  20:	93442c20 	sbfx	x0, x1, #4, #8
  24:	b37c1c20 	bfi	x0, x1, #4, #8
  28:	d37c1c20 	ubfiz	x0, x1, #4, #8
  2c:	93c24020 	extr	x0, x1, x2, #16
  30:	dac01020 	clz	x0, x1
  34:	dac00020 	rbit	x0, x1
  38:	dac00c20 	rev	x0, x1
  ...
  40:	dac01420 	cls	x0, x1
  44:	5ac01420 	cls	w0, w1
  48:	5ac00420 	rev16	w0, w1
  4c:	dac00820 	rev32	x0, x1
```

`CLZ`는 부동소수점 정규화, 최상위 비트가 켜진 자리 찾기(비트맵 할당자) 같은 곳에서 커널 코드에 자주 나옵니다. `RBIT`+`CLZ` 조합으로 "가장 낮은 비트가 1인 자리"를 찾는 관용구도 흔합니다.

### B.2.6 주소 생성 — ADR·ADRP

| 명령어 | 도달 범위 | 용도 |
|---|---|---|
| `ADR Xd, label` | PC 기준 **±1MB** | 가까운 라벨의 정확한 주소를 통째로 구한다 |
| `ADRP Xd, label` | PC 기준 **±4GB**, 단 **4KB 페이지 단위**로만 | 먼 심볼의 "페이지 시작 주소"만 구한다. 페이지 안 오프셋은 `:lo12:`와 `ADD`/`LDR`로 따로 더한다 |

`ADRP`+`:lo12:`+`ADD`(또는 `LDR`) 조합은 10장·22장에서 이미 여러 번 실제로 조립하고 링크해서 확인했습니다(예제 12-4, 22-1 등). 정적 오브젝트 파일 하나만 조립하면 재배치 정보가 아직 안 풀립니다. 그래서 역어셈블 결과가 `0 <_start>`처럼 임시값으로 찍힙니다. 진짜 주소를 보려면 반드시 **링크까지 마친 실행 파일**로 확인해야 합니다.

```
$ ... adr x0, label / adrp x0, label   (링크 전 .o라서 대상 주소가 아직 확정되지 않았다)
   c:	100001e0 	adr	x0, 48 <label>
  10:	90000000 	adrp	x0, 0 <_start>     ← 재배치 대기 중. 링크 후에는 실제 페이지 주소가 나온다
```

---

## B.3 곱셈과 나눗셈

**A64가 A32와 가장 크게 갈라지는 지점 중 하나입니다.** 고전 A32(ARMv7)에는 정수 나눗셈 명령어가 아예 없어서 컴파일러가 소프트웨어 루틴(`__aeabi_idiv` 같은)을 호출해야 했습니다(부록A 참고). **A64는 처음부터 진짜 하드웨어 나눗셈 명령어를 갖고 태어났습니다.**

| 명령어 | 동작 |
|---|---|
| `MUL Xd, Xn, Xm` | `Xd = (Xn * Xm)`의 하위 64비트. (별명: `MADD Xd,Xn,Xm,XZR`) |
| `MADD Xd, Xn, Xm, Xa` | `Xd = Xa + Xn*Xm` (곱하고 더하기, FMA와 비슷) |
| `MSUB Xd, Xn, Xm, Xa` | `Xd = Xa - Xn*Xm` |
| `MNEG Xd, Xn, Xm` | `Xd = -(Xn*Xm)`. (별명: `MSUB Xd,Xn,Xm,XZR`) |
| `SMULL Xd, Wn, Wm` | 32×32 **부호 있는** 곱셈 → 64비트 결과 (자리올림 안 잘림) |
| `UMULL Xd, Wn, Wm` | 32×32 **부호 없는** 곱셈 → 64비트 |
| `SMULH Xd, Xn, Xm` | 64×64 부호 있는 곱셈의 **상위** 64비트 (128비트 곱의 윗절반) |
| `UMULH Xd, Xn, Xm` | 64×64 부호 없는 곱셈의 상위 64비트 |
| `SMADDL/SMSUBL/UMADDL/UMSUBL Xd,Wn,Wm,Xa` | 32×32→64비트 곱셈 결과를 `Xa`에 더하거나 뺀다 |
| `SDIV Xd, Xn, Xm` | **부호 있는** 정수 나눗셈. 몫만 남고 나머지는 버린다(0쪽으로 자름) |
| `UDIV Xd, Xn, Xm` | **부호 없는** 정수 나눗셈 |

`Wn`으로 쓰면 32비트 나눗셈(`SDIV`/`UDIV Wd,Wn,Wm`)이 됩니다.

```
$ ... (전부 실제로 조립·역어셈블함)
   0:	9b027c20 	mul	x0, x1, x2
   4:	9b020c20 	madd	x0, x1, x2, x3
   8:	9b028c20 	msub	x0, x1, x2, x3
   c:	9b02fc20 	mneg	x0, x1, x2
  10:	9b227c20 	smull	x0, w1, w2
  14:	9ba27c20 	umull	x0, w1, w2
  18:	9b427c20 	smulh	x0, x1, x2
  1c:	9bc27c20 	umulh	x0, x1, x2
  20:	9ac20c20 	sdiv	x0, x1, x2
  24:	9ac20820 	udiv	x0, x1, x2
  28:	1ac20c20 	sdiv	w0, w1, w2
  2c:	1ac20820 	udiv	w0, w1, w2

$ ...(SMADDL 계열)
   0:	9b220c20 	smaddl	x0, w1, w2, x3
   4:	9b228c20 	smsubl	x0, w1, w2, x3
   8:	9ba20c20 	umaddl	x0, w1, w2, x3
   c:	9ba28c20 	umsubl	x0, w1, w2, x3
```

### 확인 — 0으로 나누면 정말 죽지 않고 0이 나오는가

"트랩 없이 0을 돌려준다"는 것은 잘 알려진 사양이지만, 말로만 전하지 않고 실제로 실행해서 확인했습니다.

```asm
    mov     x1, #10
    mov     x2, #0
    udiv    x0, x1, x2               // 트랩 없이 그냥 실행된다
    sdiv    x0, x1, x2
```

```
$ qemu-aarch64-static ./divzero_run
10 UDIV 0 = 0x0000000000000000
10 SDIV 0 = 0x0000000000000000
$ echo "종료 코드: $?"
종료 코드: 0
```

죽지 않았고, 종료 코드도 정상(0)이었습니다. **`UDIV`/`SDIV`가 0으로 나누면 익셉션 없이 결과를 그냥 0으로 정의한다**는 아키텍처 규칙이 실제로 확인됩니다. 이건 C의 정수 나눗셈이 0으로 나누면 정의되지 않은 동작인 것과는 다른 이야기입니다. C 컴파일러는 대개 `SDIV`/`UDIV` 앞뒤로 0인지 검사하는 코드를 따로 끼워 넣습니다. 순수하게 **명령어 자체**는 안전합니다.

---

## B.4 로드/스토어 단일 명령어

### 종류와 폭

| 명령어 | 읽고 쓰는 크기 | 부호 확장 |
|---|---|---|
| `LDR`/`STR Xt, [...]` | 8바이트(64비트) | — |
| `LDR`/`STR Wt, [...]` | 4바이트(32비트) | — |
| `LDRB`/`STRB Wt, [...]` | 1바이트 | 없음(항상 0으로 채워 32비트로) |
| `LDRH`/`STRH Wt, [...]` | 2바이트 | 없음 |
| `LDRSB Xt\|Wt, [...]` | 1바이트 읽고 | **부호 있게** 64 또는 32비트로 확장 |
| `LDRSH Xt\|Wt, [...]` | 2바이트 읽고 | 부호 있게 확장 |
| `LDRSW Xt, [...]` | 4바이트 읽고 | 부호 있게 64비트로 확장. (부호 없이 확장하고 싶으면 그냥 `LDR Wt,...`를 쓴다) |

### 주소 지정 방식(addressing mode)

| 문법 | 이름 | 언제 주소가 바뀌나 |
|---|---|---|
| `[Xn]` | 베이스만 | 안 바뀐다 |
| `[Xn, #imm]` | 오프셋(unsigned scaled) | 안 바뀐다. `imm`은 접근 크기의 배수여야 한다(64비트면 8의 배수, 범위 0~32760) |
| `[Xn, #imm]!` | **프리인덱스** | 먼저 `Xn += imm`, 그 바뀐 주소로 접근 |
| `[Xn], #imm` | **포스트인덱스** | 먼저 그 주소로 접근, 그 다음 `Xn += imm` |
| `[Xn, Xm]` | 레지스터 오프셋 | 안 바뀐다 |
| `[Xn, Xm, LSL #n]` | 레지스터 오프셋 + 스케일 | 배열 인덱싱에 흔하다(원소 크기만큼 시프트) |
| `[Xn, Wm, SXTW #n]` | 32비트 인덱스 확장 + 스케일 | 32비트 인덱스 변수를 그대로 쓸 때 |
| `label` (LDR만) | PC상대 리터럴 | 리터럴 풀에서 값을 읽어온다(±1MB) |

```
$ ... (전부 실제로 조립·역어셈블함)
   0:	f9400020 	ldr	x0, [x1]
   4:	f9400820 	ldr	x0, [x1, #16]
   8:	f8410c20 	ldr	x0, [x1, #16]!
   c:	f8410420 	ldr	x0, [x1], #16
  10:	f8626820 	ldr	x0, [x1, x2]
  14:	f8627820 	ldr	x0, [x1, x2, lsl #3]
  18:	f862d820 	ldr	x0, [x1, w2, sxtw #3]
  1c:	580001a0 	ldr	x0, 50 <label>
  20:	39400420 	ldrb	w0, [x1, #1]
  24:	39000420 	strb	w0, [x1, #1]
  28:	79400420 	ldrh	w0, [x1, #2]
  2c:	79000420 	strh	w0, [x1, #2]
  30:	39800020 	ldrsb	x0, [x1]
  34:	39c00020 	ldrsb	w0, [x1]
  38:	79800020 	ldrsh	x0, [x1]
  3c:	b9800020 	ldrsw	x0, [x1]
```

### LDUR·STUR — "정렬 안 된 오프셋"이 필요할 때

위 표의 `[Xn, #imm]` 오프셋은 접근 크기의 배수여야 한다는 제약이 있습니다. **그 배수가 아닌 임의의 작은 오프셋을 쓰고 싶으면 `LDUR`/`STUR`을 씁니**다. `LDUR`/`STUR`는 LoaD/STore Unscaled Register의 줄임말입니다. 부호 있는 9비트 범위라 -256~255까지 됩니다.

```
$ ... ldur x0, [x1, #-8]  /  stur x0, [x1, #-8]  /  ldur w0, [x1, #3]
   0:	f85f8020 	ldur	x0, [x1, #-8]
   4:	f81f8020 	stur	x0, [x1, #-8]
   8:	b8403020 	ldur	w0, [x1, #3]
```

재밌는 사실이 하나 있습니다. **`LDR`이라고 써도 오프셋이 8의 배수가 아니면서 -256~255 범위 안이면 어셈블러가 알아서 바꿔 줍니**다. `LDUR` 인코딩으로 자동 전환됩니다. 직접 확인했습니다.

```
$ ... ldr x0, [x1, #3]     (3은 8의 배수가 아니다)
   0:	f8403020 	ldur	x0, [x1, #3]    ← "ldr"이라고 썼는데 LDUR로 조립됐다

$ ... ldr x0, [x1, #256]   (256 = 8의 배수, unsigned-scaled 범위 안)
   0:	f9408020 	ldr	x0, [x1, #256]  ← 이번엔 진짜 LDR

$ ... ldr x0, [x1, #4097]  (8의 배수도 아니고 LDUR 범위(±255)도 넘는다)
Error: immediate offset out of range
```

이 자동 전환 덕분에 손으로 어셈블리를 쓸 때는 `LDR`/`STR`만 기억해도 어지간한 경우는 다 됩니다. 다만 `objdump`로 남이 쓴(또는 컴파일러가 생성한) 코드를 읽을 때는 사정이 다릅니다. **`LDUR`이 나와도 당황하지 말아야 합니**다. "그냥 정렬 안 된 LDR이구나"라고 읽으면 됩니다.

---

## B.5 로드/스토어 페어 — LDP·STP

**A64에서 가장 자주 보게 될 명령어**입니다. A32의 `PUSH`/`POP`/`LDM`/`STM`(레지스터를 몇 개든 한 번에 옮기는 명령어, 부록A 참고)이 A64에는 없습니다. 대신 **딱 두 개씩** 옮기는 `LDP`/`STP`가 그 자리를 대신합니다. 22.2절에서 실제로 확인한 내용을 여기서는 문법 표로만 정리합니다.

| 문법 | 이름 | SP(또는 베이스)가 언제 바뀌나 |
|---|---|---|
| `STP Xt1, Xt2, [Xn, #imm]!` | 프리인덱스 | 먼저 `Xn += imm`, 그 자리에 두 레지스터 저장 |
| `LDP Xt1, Xt2, [Xn], #imm` | 포스트인덱스 | 먼저 두 레지스터를 읽고, 그 다음 `Xn += imm` |
| `STP`/`LDP Xt1, Xt2, [Xn, #imm]` | 오프셋만 | 베이스 안 바뀜 |
| `STP`/`LDP Wt1, Wt2, [Xn, ...]` | 32비트 버전 | Wt 쌍도 된다 |

```
$ ... (전부 실제로 조립·역어셈블함)
   0:	a9bf7bfd 	stp	x29, x30, [sp, #-16]!   ← 함수 프롤로그의 정석
   4:	a8c17bfd 	ldp	x29, x30, [sp], #16     ← 함수 에필로그의 정석
   8:	a90207e0 	stp	x0, x1, [sp, #32]
   c:	a94207e0 	ldp	x0, x1, [sp, #32]
  10:	29bf07e0 	stp	w0, w1, [sp, #-8]!
  14:	28c107e0 	ldp	w0, w1, [sp], #8
  18:	a9000440 	stp	x0, x1, [x2]             ← 베이스로 SP가 아닌 임의 레지스터도 가능
```

`stp x29, x30, [sp, #-16]!` / `ldp x29, x30, [sp], #16`은 22.2~22.3절에서 이미 실제 링크·실행까지 마치고 확인한 코드입니다. 실제 리눅스 커널의 익셉션 진입 코드(`arch/arm64/kernel/entry.S`)에도 그대로 나옵니다.

```
$ grep -n "stp\|ldp" arch/arm64/kernel/entry.S | head
205:	stp	x0, x1, [sp, #16 * 0]
206:	stp	x2, x3, [sp, #16 * 1]
...
219:	stp	x28, x29, [sp, #16 * 14]      ← 익셉션이 나면 레지스터 30개를 STP 15번으로 저장한다
284:	stp	lr, x21, [sp, #S_LR]
356:	ldp	x21, x22, [sp, #S_PC]         // load ELR, SPSR
```

커널이 익셉션 진입 시 범용 레지스터 전부를 저장할 때가 그런 예입니다. `STR`를 30번 쓰는 대신 `STP`를 15번만 씁니다. 명령어 개수가 절반으로 줄어듭니다. CPU 입장에서도 8바이트씩 30번 드나드는 것보다 16바이트씩 15번 드나드는 편이 더 빠릅니다.

> **더 깊이 — LDP/STP의 오프셋도 스케일드다**
>
> `LDP`/`STP`의 `#imm`은 쌍의 폭(64비트 쌍이면 8, 32비트 쌍이면 4)의 배수로, 부호 있는 7비트 필드에 들어갑니다. 그래서 64비트 쌍은 대략 ±512바이트, 32비트 쌍은 대략 ±256바이트까지만 오프셋을 줄 수 있습니다. `LDP`/`STP`에는 `LDUR`/`STUR` 같은 "언스케일드 짝"이 없습니다. 범위를 넘으면 베이스 레지스터 자체를 미리 옮겨야 합니다.

---

## B.6 배타적·원자적 로드-스토어

45장에서 스핀락과 원자적 연산이 실제로 이 명령어들로 만들어지는 것을 깊이 다뤘습니다. 여기서는 문법만 정리합니다.

### 배타적 접근(LL/SC, Load-Link/Store-Conditional 방식)

| 명령어 | 의미론 | 동작 |
|---|---|---|
| `LDXR Wt\|Xt, [Xn]` | 순서 보장 없음 | 배타적 로드. 이 주소를 "감시 중"으로 표시한다 |
| `STXR Ws, Wt\|Xt, [Xn]` | 순서 보장 없음 | 배타적 스토어. 감시가 안 깨졌으면 성공(`Ws=0`), 깨졌으면 실패(`Ws=1`, 값을 안 쓴다) |
| `LDAXR Wt\|Xt, [Xn]` | **acquire** | LDXR + 이후 메모리 접근이 이 로드보다 먼저 보이지 않게 막는다 |
| `STLXR Ws, Wt\|Xt, [Xn]` | **release** | STXR + 이전 메모리 접근이 이 스토어보다 늦게 보이지 않게 막는다 |
| `LDAR Wt\|Xt, [Xn]` | acquire | 배타성 없이 acquire만 하는 로드 |
| `STLR Wt\|Xt, [Xn]` | release | 배타성 없이 release만 하는 스토어. **`spin_unlock()`의 정체**(45장) |
| `CLREX` | — | 배타적 감시를 손으로 지운다 |

```
$ ... (전부 실제로 조립·역어셈블함)
   0:	885f7c20 	ldxr	w0, [x1]
   4:	88027c20 	stxr	w2, w0, [x1]
   8:	885ffc20 	ldaxr	w0, [x1]
   c:	8802fc20 	stlxr	w2, w0, [x1]
  10:	88dffc20 	ldar	w0, [x1]
  14:	889ffc20 	stlr	w0, [x1]
  18:	d5033f5f 	clrex
```

전형적인 "원자적으로 1 더하기" 관용구는 이렇습니다. 45장에서 실제 커널 코드로 확인한 것과 같은 패턴입니다.

```asm
1:  ldxr    w3, [x5]        // ① 배타적으로 읽는다
    add     w3, w3, #1      // ② 더한다 (레지스터 위에서, 아직 메모리에 안 씀)
    stxr    w4, w3, [x5]    // ③ 배타적으로 쓴다. 성공하면 w4=0
    cbnz    w4, 1b          // ④ 실패(누가 끼어들었다)했으면 처음부터 재시도
```

### LSE 원자적 명령어(ARMv8.1 이상)

ARMv8.1부터 "대형 시스템 확장(LSE, Large System Extensions)"이라는 확장이 추가되었습니다. 위의 LDXR/STXR 재시도 루프를 **명령어 한 줄로 대신하는** 원자적 연산입니다. 45장 표(45.7절)에서 이미 "LDXR+ADD+STXR+CBNZ 네 줄 vs LDADD 한 줄"로 비교한 그 명령어들입니다.

| 명령어 | 동작 |
|---|---|
| `LDADD Ws\|Xs, Wt\|Xt, [Xn]` | `[Xn] += Ws` (원자적), 이전 값을 `Wt`에 돌려준다 |
| `LDADDA`/`LDADDL`/`LDADDAL` | 각각 acquire / release / acquire+release 버전 |
| `SWP Ws, Wt, [Xn]` | `[Xn]`과 `Ws`를 원자적으로 맞바꾼다. 이전 값이 `Wt`에 |
| `CAS Ws, Wt, [Xn]` | `[Xn] == Ws`이면 `[Xn] = Wt` (compare-and-swap). `Ws`엔 원래 값이 돌아온다 |

```
$ aarch64-linux-gnu-as -march=armv8.1-a -o t.o t.s && aarch64-linux-gnu-objdump -d t.o
  1c:	b8200022 	ldadd	w0, w2, [x1]
  20:	b8a00022 	ldadda	w0, w2, [x1]
  24:	b8600022 	ldaddl	w0, w2, [x1]
  28:	b8e00022 	ldaddal	w0, w2, [x1]
  2c:	b8208022 	swp	w0, w2, [x1]
  30:	88a07c22 	cas	w0, w2, [x1]
```

**honest 주의**: 이 명령어들은 `-march=armv8.1-a` 이상을 명시해야 조립됩니다. 이 샌드박스의 기본 `aarch64-linux-gnu-as` 설정으로는(별도 `-march` 없이) 다음처럼 거부당합니다.

```
$ aarch64-linux-gnu-as -o t.o t.s
Error: selected processor does not support `ldadd w0,w2,[x1]'
```

즉 LSE 명령어는 **모든 A64 CPU가 아니라 ARMv8.1 이상을 지원하는 CPU에서만** 동작합니다. 커널이 `CONFIG_ARM64_USE_LSE_ATOMICS`를 켜더라도 이 명령어를 곧장 쓰지는 않습니다. 실제로 이 명령어를 쓸지 LDXR/STXR 루프를 쓸지는 그때그때 다릅니다. 부팅 시점에 CPU 기능을 감지해서 런타임에 고릅니다. 자세한 내용은 45.5절을 참고하세요.

---

## B.7 분기 명령어

12.2절과 12.3절에서 이미 깊이 다뤘습니다(BL/LR의 관계, 함수 포인터, 점프 테이블, 도달 거리 제한까지 전부 실제로 조립·실행해서 확인했습니다). 여기서는 표로만 정리합니다.

| 명령어 | 어디로 뛰나 | 돌아올 주소(LR)를 남기나 | 조건을 걸 수 있나 |
|---|---|---|---|
| `B label` | 명령어에 박힌 상대 주소 | 아니오 | `B.cond`로 조건부 가능 |
| `BL label` | 명령어에 박힌 상대 주소 | **예**(X30에) | 없음 |
| `BR Xn` | 레지스터 값 | 아니오 | 없음 |
| `BLR Xn` | 레지스터 값 | 예 | 없음 |
| `RET` (`RET Xn`) | X30(생략 시) 또는 지정 레지스터 | 아니오 | 없음. `BR X30`의 별명 |
| `B.cond label` | 명령어에 박힌 상대 주소, **도달 거리 ±1MB** | 아니오 | 조건부 코드(B.8절) |
| `CBZ Xn\|Wn, label` | 상대 주소, ±1MB | 아니오 | `Xn == 0`일 때만 |
| `CBNZ Xn\|Wn, label` | 상대 주소, ±1MB | 아니오 | `Xn != 0`일 때만 |
| `TBZ Xn\|Wn, #bit, label` | 상대 주소, **±32KB만** | 아니오 | 지정한 비트가 0일 때만 |
| `TBNZ Xn\|Wn, #bit, label` | 상대 주소, ±32KB만 | 아니오 | 지정한 비트가 1일 때만 |

**도달 거리**(12.2절 "더 깊이" 박스에서 이미 직접 조립해서 검증한 값): `B`/`BL`은 약 ±128MB, `B.cond`/`CBZ`/`CBNZ`는 약 ±1MB, `TBZ`/`TBNZ`는 약 ±32KB. 범위를 넘으면 어셈블러(또는 링커)가 `branch out of range`/`relocation truncated to fit` 에러를 냅니다.

### CBZ/CBNZ, TBZ/TBNZ — "비교하지 않고 곧장 묻는다"

A32는 조건 분기 전에 반드시 `CMP`/`TST` 같은 비교 명령어로 플래그를 먼저 만들어야 했습니다. **A64는 "0인지"와 "비트 하나가 켜졌는지"라는 아주 흔한 두 가지 질문을 위해 전용 명령어를 따로 만들었습니**다. 비교 명령어 없이 곧장 묻고 바로 뛸 수 있습니다.

```
$ ... cbz x0, L1 / cbnz w1, L1 / tbz x2, #5, L1 / tbnz w3, #31, L1
   0:	b4000080 	cbz	x0, 10 <L1>
   4:	35000061 	cbnz	w1, 10 <L1>
   8:	36280042 	tbz	w2, #5, 10 <L1>     ← "tbz x2,#5,..."라고 썼는데 비트가 32 미만이라 w2로 찍힌다
   c:	37f80023 	tbnz	w3, #31, 10 <L1>
```

> **honest 주의 — TBZ/TBNZ의 비트 32~63은 반드시 Xn으로 써야 한다**
>
> `TBZ`/`TBNZ`는 검사할 비트 번호가 **0~31**이면 항상 `Wt`(32비트 뷰)로 역어셈블되고, `x2`라고 써도 결과는 같습니다. 하지만 비트 번호가 **32~63**이면 반드시 `Xt`(64비트 레지스터)로 써야 하며, `Wt`로 쓰면 에러가 납니다. 직접 확인했습니다.
> ```
> $ ... tbz x2, #31, L1   ->  36f80042  tbz w2, #31, ...   (0~31: w로 찍힘)
> $ ... tbz x2, #32, L1   ->  b6000022  tbz x2, #32, ...   (32~63: x여야 함)
> $ ... tbz w2, #32, L1
> Error: immediate value out of range 0 to 31 at operand 2
> ```

**함수 포인터**(`BLR`)와 **switch문의 점프 테이블**(`BR`)은 12.2절 예제 12-4에서 이미 실제로 실행까지 확인했습니다. 한 줄 `blr x9`가 `x9`에 담긴 값에 따라 서로 다른 함수를 불렀습니다. VFS(51장)와 캐릭터 드라이버(57장)의 함수 오퍼레이션 구조체 호출이 전부 이 `BLR` 한 줄로 귀결됩니다.

---

## B.8 조건부 코드

이 표는 12.1절에서 처음 소개했고, A32와 A64가 완전히 공유합니다. 플래그의 의미가 같기 때문입니다. 찾아보기 편하도록 여기 다시 싣습니다.

| 이름 | 풀이름 | 플래그 조건 | 사람 말로 (직전 `CMP a, b` 기준) |
|---|---|---|---|
| `EQ` | Equal | `Z == 1` | a == b |
| `NE` | Not Equal | `Z == 0` | a != b |
| `CS`/`HS` | Carry Set / Higher or Same | `C == 1` | (부호 없이) a >= b |
| `CC`/`LO` | Carry Clear / LOwer | `C == 0` | (부호 없이) a < b |
| `MI` | MInus | `N == 1` | 결과가 음수 |
| `PL` | PLus | `N == 0` | 결과가 0 또는 양수 |
| `VS` | oVerflow Set | `V == 1` | 부호 있는 계산이 넘쳤다 |
| `VC` | oVerflow Clear | `V == 0` | 넘치지 않았다 |
| `HI` | HIgher | `C==1 && Z==0` | (부호 없이) a > b |
| `LS` | Lower or Same | `C==0 \|\| Z==1` | (부호 없이) a <= b |
| `GE` | Greater or Equal | `N == V` | (부호 있게) a >= b |
| `LT` | Less Than | `N != V` | (부호 있게) a < b |
| `GT` | Greater Than | `Z==0 && N==V` | (부호 있게) a > b |
| `LE` | Less or Equal | `Z==1 \|\| N!=V` | (부호 있게) a <= b |
| `AL` | ALways | 항상 참 | 무조건 |

**A32와 다른 점은 문법뿐입니다.** A32는 `BEQ`처럼 붙여 쓰지만, **A64는 `B.EQ`처럼 점을 찍습니다.** 그리고 A64는 **분기·CSEL류를 뺀 나머지 명령어에는 조건부 코드를 못 붙입니다**(A32의 `MOVGT` 같은 조건부 실행이 A64에는 없습니다 — 12.3절과 B.11절 참고). 실제로 확인했습니다.

```
$ ... addgt x0, x1, x2
Error: unknown mnemonic `addgt' -- `addgt x0,x1,x2'
$ ... movgt x0, x1
Error: unknown mnemonic `movgt' -- `movgt x0,x1'
```

---

## B.9 조건부 선택 명령어 — CSEL과 그 가족

A64가 조건부 실행을 없앤 대신 마련한 것이 **조건부 선택(conditional select)** 명령어군입니다. 분기 없이, 조건에 따라 값을 "고르기"만 합니다. 12.3절에서 `CSEL`을 실제로 실행해 확인했습니다. 여기서는 전체 가족을 정리합니다.

| 명령어 | 뜻 | `cond`가 참이면 | `cond`가 거짓이면 |
|---|---|---|---|
| `CSEL Xd, Xn, Xm, cond` | Conditional SELect | `Xd = Xn` | `Xd = Xm` |
| `CSINC Xd, Xn, Xm, cond` | ...and INCrement | `Xd = Xn` | `Xd = Xm + 1` |
| `CSINV Xd, Xn, Xm, cond` | ...and INVert | `Xd = Xn` | `Xd = ~Xm` |
| `CSNEG Xd, Xn, Xm, cond` | ...and NEGate | `Xd = Xn` | `Xd = -Xm` |
| `CSET Xd, cond` | (별명, `CSINC Xd,XZR,XZR,invert(cond)`) | `Xd = 1` | `Xd = 0` |
| `CSETM Xd, cond` | (별명, `CSINV Xd,XZR,XZR,invert(cond)`) | `Xd = all-1(-1)` | `Xd = 0` |
| `CINC Xd, Xn, cond` | (별명, `CSINC Xd,Xn,Xn,invert(cond)`) | `Xd = Xn+1` | `Xd = Xn` |
| `CINV Xd, Xn, cond` | (별명) | `Xd = ~Xn` | `Xd = Xn` |
| `CNEG Xd, Xn, cond` | (별명) | `Xd = -Xn` | `Xd = Xn` |
| `CCMP Xn, Xm\|#imm, #nzcv, cond` | Conditional CoMPare | 진짜로 `Xn`과 비교해서 NZCV 갱신 | NZCV에 `#nzcv`를 강제로 집어넣는다 |
| `CCMN Xn, Xm\|#imm, #nzcv, cond` | 위와 같되 덧셈 기준 비교 | 진짜로 비교 | NZCV에 `#nzcv` 강제 대입 |

```
$ ... (전부 실제로 조립·역어셈블함, cmp x0,x1로 플래그를 만든 뒤)
   4:	9a840062 	csel	x2, x3, x4, eq
   8:	9a840462 	csinc	x2, x3, x4, eq
   c:	da840062 	csinv	x2, x3, x4, eq
  10:	da840462 	csneg	x2, x3, x4, eq
  14:	9a9f17e2 	cset	x2, eq
  18:	da9f13e2 	csetm	x2, eq
  1c:	9a831462 	cinc	x2, x3, eq
  20:	da831062 	cinv	x2, x3, eq
  24:	da831462 	cneg	x2, x3, eq
  28:	fa410004 	ccmp	x0, x1, #0x4, eq
  2c:	ba451802 	ccmn	x0, #0x5, #0x2, ne
```

`CSEL`이 C의 삼항 연산자(`a > b ? a : b`)를 그대로 옮긴 것이라면, **`CCMP`는 `&&`를 옮긴 것**입니다. `if (a == b && c < d)`처럼 조건을 두 개 이어 붙일 때 씁니다. 첫 비교가 거짓이면 두 번째 비교를 아예 하지 않습니다. 대신 "거짓"에 해당하는 NZCV 값을 강제로 밀어 넣습니다. 그러면 뒤따르는 `B.cond` 하나로 두 조건을 한꺼번에 판정할 수 있습니다. 분기 두 개를 분기 하나로 줄이는 컴파일러 최적화에 자주 나옵니다.

12.3절 예제 12-8에서 `CSEL x9, x4, x5, gt`로 `max(25,40)`을 분기 없이 구한 것을 실제 실행 결과(`0x28` = 40)로 이미 확인했습니다. 여기서는 CSEL 가족의 전체 문법만 보탰습니다.

---

## B.10 시스템 명령어

### B.10.1 익셉션 관련 — SVC·HVC·SMC·ERET·BRK

15.5절(ERET·SVC·HVC·SMC)과 18장에서 개념과 EL 전이를 실제로 확인했습니다. 문법만 정리합니다.

| 명령어 | 뜻 | 어디서 EL이 어디로 바뀌나 |
|---|---|---|
| `SVC #imm` | SuperVisor Call | EL0 → EL1 (또는 EL1 → EL1, 커널 자기 자신). 리눅스 시스템 콜의 문(49장) |
| `HVC #imm` | HyperVisor Call | EL1 → EL2. 게스트 커널이 하이퍼바이저를 부를 때(27장) |
| `SMC #imm` | Secure Monitor Call | 논시큐어 EL1/EL3 → EL3. 트러스트존 진입로(26장) |
| `ERET` | ExceptionReturn | `ELR_ELx`가 가리키는 주소로, `SPSR_ELx`가 담은 상태로 한 번에 복귀. **낮은 EL로 내려가는 유일한 문**(15.3절) |
| `BRK #imm` | BReaKpoint | 디버그 익셉션을 스스로 일으킨다. GDB의 소프트웨어 브레이크포인트가 이걸로 만들어진다(83·86장) |

```
$ ... (전부 실제로 조립·역어셈블함)
   0:	d4000001 	svc	#0x0
   4:	d4024681 	svc	#0x1234
   8:	d4000002 	hvc	#0x0
   c:	d4000003 	smc	#0x0
  10:	d69f03e0 	eret
  2c:	d4200000 	brk	#0x0
```

`SVC #imm`의 즉시값은 **CPU가 무시합니다.** 실제 시스템 콜 번호는 항상 `x8` 레지스터에 담아서 넘깁니다(49장에서 실측: `mov x8, #64` / `svc #0`). 즉시값 자리는 커널이 원한다면 소프트웨어적으로 활용할 수 있는 여분의 정보일 뿐, 리눅스는 그냥 `#0`으로 통일해서 씁니다.

### B.10.2 시스템 레지스터 접근 — MRS·MSR

15.4절에서 `CurrentEL`, `SPSR_ELx`, `ELR_ELx`를 이 명령어로 읽고 쓰는 것을 실제로 확인했습니다.

| 문법 | 방향 |
|---|---|
| `MRS Xt, <시스템레지스터>` | Move to Register from System register. 시스템 레지스터 → 범용 레지스터 |
| `MSR <시스템레지스터>, Xt` | Move to System register from Register. 반대 방향 |
| `MSR <PSTATE필드>, #imm` | `DAIFSet`/`DAIFClr`처럼 즉시값을 직접 받는 특수 형태도 있다 |

```
$ ... (전부 실제로 조립·역어셈블함)
  50:	d53b4200 	mrs	x0, nzcv
  54:	d51b4200 	msr	nzcv, x0
  58:	d5384240 	mrs	x0, currentel
  5c:	d5384100 	mrs	x0, sp_el0
  60:	d53b4220 	mrs	x0, daif
  64:	d5034fdf 	msr	daifset, #0xf
  68:	d5034fff 	msr	daifclr, #0xf
  6c:	d5381000 	mrs	x0, sctlr_el1
  70:	d5181000 	msr	sctlr_el1, x0
  74:	d5382000 	mrs	x0, ttbr0_el1
  78:	d53bd040 	mrs	x0, tpidr_el0
  7c:	d51bd040 	msr	tpidr_el0, x0
```

**어셈블러 문법으로는 EL0 프로그램에서도 `mrs x0, sp_el0` 같은 줄이 그냥 조립됩니다.** 하지만 15.4절에서 실제로 실행해 확인했듯, **조립은 성공해도 실행은 실패합니다.** EL0에는 그 레지스터를 읽을 권한이 없어서, 실행하는 순간 CPU가 익셉션을 일으켜 프로세스가 죽습니다(신호 4, SIGILL). "문법이 맞는다"와 "그 권한 레벨에서 실행해도 된다"는 완전히 다른 이야기라는 것을, 어셈블러가 아니라 CPU 자신이 실행 시점에 판정합니다.

어느 시스템 레지스터가 어느 EL에서만 접근 가능한지는 15장·18장·25~28장, 그리고 부록C에서 자세히 다룹니다. 각 레지스터의 비트 필드가 무엇을 뜻하는지도 마찬가지입니다. 이 부록은 **`MRS`/`MSR`이라는 명령어의 문법**까지만 책임집니다.

### B.10.3 메모리 배리어 — DMB·DSB·ISB

23.5절에서 세 배리어의 정확한 차이(재정렬 방지 범위, 완료 대기 여부, 파이프라인 플러시)를 깊이 다뤘습니다. 여기서는 문법과 옵션만 정리합니다.

| 명령어 | 문법 | 뜻 |
|---|---|---|
| `DMB <option>` | Data Memory Barrier | 이 줄 앞뒤의 메모리 접근 **순서**만 정리한다(완료까지 기다리진 않는다) |
| `DSB <option>` | Data Synchronization Barrier | 이 줄 앞의 메모리 접근이 **완료될 때까지 기다린다** |
| `ISB` (또는 `ISB SY`) | Instruction Synchronization Barrier | 파이프라인에 미리 읽어 둔 명령어를 버리고 새로 가져오게 한다 |

`<option>`은 어느 범위까지 순서를 맞출지 정하는 도메인입니다. 자주 쓰는 것만 추립니다(전체 도메인 표와 "어느 것을 골라야 하나"는 23.6절 참고).

| 옵션 | 뜻 |
|---|---|
| `SY` (생략 시 기본값) | 시스템 전체(모든 코어, 모든 장치) |
| `ISH` | Inner Shareable — SMP 코어들끼리만 |
| `ISHST` | Inner Shareable, **스토어만** |
| `ISHLD` | Inner Shareable, **로드만** |

```
$ ... (전부 실제로 조립·역어셈블함)
  30:	d5033fbf 	dmb	sy
  34:	d5033bbf 	dmb	ish
  38:	d5033abf 	dmb	ishst
  3c:	d50339bf 	dmb	ishld
  40:	d5033f9f 	dsb	sy
  44:	d5033b9f 	dsb	ish
  48:	d5033fdf 	isb
  4c:	d5033fdf 	isb	sy            ← "isb"와 "isb sy"는 완전히 같은 기계어
```

이 명령어들이 실제로 무엇을 막는지는 23.3~23.6절에서 실행 가능한 예제로 이미 검증했습니다. 컴파일러 재정렬, CPU 비순차 실행, 캐시 일관성과의 관계가 그 내용입니다.

### B.10.4 캐시·TLB·주소 변환 유지보수 — DC·IC·TLBI·AT

24장(캐시), 25장(MMU와 주소 변환)에서 이 명령어들이 왜 필요한지 다뤘습니다. 대부분 **EL1 이상**에서만 의미가 있고, 커널·부트로더 코드에서 봅니다.

| 명령어 | 뜻 | 관련 장 |
|---|---|---|
| `DC CVAC, Xt` | Data Cache Clean by VA to PoC — 캐시 내용을 메모리(일관성 지점)까지 밀어낸다 | 24장 |
| `DC CIVAC, Xt` | Clean and Invalidate — 밀어내고 그 캐시 라인도 무효화 | 24장 |
| `DC IVAC, Xt` | Invalidate by VA to PoC — 그냥 무효화만(내용 버림, EL1 이상) | 24장 |
| `IC IALLU` | Instruction cache Invalidate ALl to PoU — 명령어 캐시 전체 무효화 | 24장 |
| `IC IVAU, Xt` | Invalidate by VA to PoU — 명령어 캐시를 주소 하나만 무효화 | 24장 |
| `TLBI VMALLE1` | TLB Invalidate — 현재 EL1&0의 모든 엔트리. 문맥 전환·페이지 테이블 변경 후에 쓴다 | 25장 |
| `TLBI VAE1, Xt` | TLB Invalidate — 특정 가상 주소 하나만 | 25장 |
| `AT S1E1R, Xt` | Address Translation — EL1 읽기 권한 기준으로 변환 결과를 `PAR_EL1`에 남긴다 | 25장 |

```
$ ... (전부 실제로 조립·역어셈블함)
   0:	d50b7e20 	dc	civac, x0
   4:	d50b7a20 	dc	cvac, x0
   8:	d5087620 	dc	ivac, x0
   c:	d508751f 	ic	iallu
  10:	d50b7520 	ic	ivau, x0
  14:	d508871f 	tlbi	vmalle1
  18:	d5088720 	tlbi	vae1, x0
  1c:	d5087800 	at	s1e1r, x0
```

`TLBI`는 **트러스트존(26장)·가상화(27장)·CCA(28장)** 에서도 계속 등장합니다. 매번 "누구의 TLB를 지우는가"라는 형태로 나타나며, `TLBI VMALLS12E1`처럼 EL2용 변형도 있습니다. 이 부록은 명령어 문법까지만 다루고, 정확히 언제 어떤 TLBI를 써야 하는지는 해당 장의 몫입니다.

### B.10.5 기타 시스템 명령어

| 명령어 | 뜻 |
|---|---|
| `NOP` | 아무 일도 하지 않는다(명령어 정렬, 타이밍 맞추기용) |
| `WFI` | Wait For Interrupt — 인터럽트가 올 때까지 저전력 대기 |
| `WFE` | Wait For Event — 이벤트가 올 때까지 저전력 대기 (스핀락 대기 루프에서도 쓴다) |
| `SEV` / `SEVL` | Send EVent(Local) — 대기 중인 다른 코어(SEV)나 자기 자신(SEVL)에게 이벤트를 보낸다 |
| `YIELD` | 지금 하드웨어 스레드를 양보한다(멀티스레딩 CPU에서 힌트) |

```
$ ... (전부 실제로 조립·역어셈블함)
  14:	d503201f 	nop
  18:	d503207f 	wfi
  1c:	d503205f 	wfe
  20:	d503209f 	sev
  24:	d50320bf 	sevl
  28:	d503203f 	yield
```

---

## B.11 A32와 A64, 가장 크게 다른 점

11~13장, 20~22장에서 곳곳에 흩어져 나온 차이점들이 있습니다. 두 부록을 같이 읽는 독자를 위해 한 표로 모았습니다. 왼쪽 항목은 부록A(A32)에서, 오른쪽은 이 부록(A64)에서 각각 실제로 확인한 내용입니다.

| 항목 | A32(ARMv7) | A64(ARMv8) |
|---|---|---|
| 레지스터 폭 | R0~R15, 전부 32비트 | X0~X30, 64비트와 32비트(Wn) 뷰를 오간다 |
| 제로 레지스터 | 없다 | `XZR`/`WZR` 있다. `CMP`/`MOV Xd,Xn` 등 여러 별명의 기반 |
| 큰 즉시값 만들기 | 바렐 시프터(8비트+회전) 또는 `MOVW`+`MOVT` | `MOVZ`+`MOVK`(16비트씩 4조각) |
| 조건부 실행 | **거의 모든 명령어**에 조건부 코드를 붙인다(`MOVGT` 등) | **없다.** 분기와 CSEL류에만 조건을 건다 |
| 조건 분기 문법 | `BEQ`, `BGT` (붙여 쓴다) | `B.EQ`, `B.GT` (점을 찍는다) |
| 조건 없이 0/비트 검사 | 없음(항상 CMP/TST 먼저) | `CBZ`/`CBNZ`, `TBZ`/`TBNZ` 전용 명령어 |
| 정수 나눗셈 | **없다.** 소프트웨어 루틴 호출(부록A) | `SDIV`/`UDIV` 하드웨어 명령어 있다 |
| 레지스터 여러 개 한 번에 | `LDM`/`STM`/`PUSH`/`POP` (개수 제한 없음) | `LDP`/`STP` (딱 두 개씩만) |
| 간접 분기 | `BX`/`BLX Rm` | `BR`/`BLR Xn`, 복귀 전용 `RET` |
| `TEQ` | 있다 | **없다.** `EOR`+`CBZ` 또는 `EORS`+`B.EQ`로 대신한다 |
| 비교 명령어의 정체 | 전용 오퍼레이션 코드(비교와 SUBS/ADDS의 기계어가 다르다) | XZR을 목적지로 쓴 SUBS/ADDS/ANDS의 **별명**(기계어가 완전히 같다) |
| 원자적 연산 | `LDREX`/`STREX` (32비트 위주) | `LDXR`/`STXR`/`LDAXR`/`STLXR` + ARMv8.1 LSE(`LDADD`/`CAS`/`SWP` 등) |
| PC를 범용 레지스터로 | R15가 곧 PC, 직접 읽고 쓸 수 있었다 | PC를 범용 레지스터로 직접 못 읽는다. `ADR`/`ADRP`로 상대 주소만 |

가장 크게 와닿는 차이는 **"조건부 실행의 실종"** 입니다. 12.3절에서 이미 짚었듯, 요즘 CPU는 명령어를 여러 개씩 겹쳐 실행합니다. 그런 CPU 입장에서는 사정이 다릅니다. "이 명령어가 실행될지 안 될지 조건에 달려 있다"는 것이 파이프라인 설계를 복잡하게 만듭니다. A64는 이 복잡함을 걷어내는 대신, `CSEL` 같은 전용 명령어로 꼭 필요한 자리만 커버하는 쪽을 택했습니다.

---

## B.12 명령어 빠른 찾기 색인

알파벳 순으로 이 부록에 나온 모든 명령어를 모았습니다. 철자만 알고 정확한 절을 모를 때 여기서 찾으세요.

| 명령어 | 절 | 명령어 | 절 |
|---|---|---|---|
| `ADC`/`ADCS` | B.2.2 | `LDAXR` | B.6 |
| `ADD`/`ADDS` | B.2.2 | `LDP` | B.5 |
| `ADR` | B.2.6 | `LDR` | B.4 |
| `ADRP` | B.2.6 | `LDRB`/`LDRH` | B.4 |
| `AND`/`ANDS` | B.2.3 | `LDRSB`/`LDRSH`/`LDRSW` | B.4 |
| `AT` | B.10.4 | `LDUR` | B.4 |
| `B`, `B.cond` | B.7, B.8 | `LDXR` | B.6 |
| `BFI`/`UBFIZ`/`SBFIZ` | B.2.5 | `LSL`/`LSR`/`ASR`/`ROR` | B.2.5 |
| `BIC`/`BICS` | B.2.3 | `MADD`/`MSUB` | B.3 |
| `BL` | B.7 | `MNEG` | B.3 |
| `BLR` | B.7 | `MOV`(레지스터/즉시값) | B.2.1 |
| `BR` | B.7 | `MOVK`/`MOVN`/`MOVZ` | B.2.1 |
| `BRK` | B.10.1 | `MRS`/`MSR` | B.10.2 |
| `CAS` | B.6 | `MUL` | B.3 |
| `CBZ`/`CBNZ` | B.7 | `MVN` | B.2.1 |
| `CCMP`/`CCMN` | B.9 | `NEG`/`NEGS`/`NGC` | B.2.2 |
| `CINC`/`CINV`/`CNEG` | B.9 | `NOP` | B.10.5 |
| `CLREX` | B.6 | `ORN`/`ORR` | B.2.3 |
| `CLS`/`CLZ` | B.2.5 | `RBIT`/`REV`/`REV16`/`REV32` | B.2.5 |
| `CMN`/`CMP` | B.2.2 | `RET` | B.7 |
| `CSEL`/`CSET`/`CSETM` | B.9 | `SBC`/`SBCS` | B.2.2 |
| `CSINC`/`CSINV`/`CSNEG` | B.9 | `SDIV`/`UDIV` | B.3 |
| `DC`(캐시 유지보수) | B.10.4 | `SEV`/`SEVL` | B.10.5 |
| `DMB`/`DSB`/`ISB` | B.10.3 | `SMULL`/`UMULL`/`SMULH`/`UMULH` | B.3 |
| `EON`/`EOR` | B.2.3 | `SMADDL`/`SMSUBL`/`UMADDL`/`UMSUBL` | B.3 |
| `ERET` | B.10.1 | `STLR`/`STLXR` | B.6 |
| `EXTR` | B.2.5 | `STP` | B.5 |
| `HVC` | B.10.1 | `STR`/`STRB`/`STRH`/`STUR` | B.4 |
| `IC`(명령어 캐시) | B.10.4 | `STXR` | B.6 |
| `LDADD`(및 A/L/AL) | B.6 | `SUB`/`SUBS` | B.2.2 |
| `SVC` | B.10.1 | `SWP` | B.6 |
| `TBZ`/`TBNZ` | B.7 | `TLBI` | B.10.4 |
| `TST` | B.2.3 | `UBFX`/`SBFX` | B.2.5 |
| `WFE`/`WFI` | B.10.5 | `YIELD` | B.10.5 |

---

## B.13 이 부록의 범위를 벗어나는 것

솔직하게 밝혀 둡니다. 이 부록은 **범용 정수 레지스터(Xn/Wn)로 하는 A64 명령어**까지만 다룹니다. 다음은 다루지 않았고, 이 책의 다른 어떤 장도 깊이 다루지 않습니다.

- **부동소수점/SIMD(NEON) 명령어** — `Sn`/`Dn`/`Qn`/`Vn` 레지스터를 쓰는 `FADD`, `FMUL`, `FMOV`, `LD1`, `ADDV` 같은 명령어들입니다. 이 책은 커널·드라이버·시스템 프로그래밍에 집중하느라 부동소수점 연산은 범위 밖에 두었습니다.
- **SVE·SVE2(Scalable Vector Extension)** — 가변 길이 벡터 연산 확장입니다. 이 샌드박스의 `aarch64-linux-gnu-as`로 문법 정도는 조립해 볼 수 있었겠지만, 검증할 하드웨어도 없고 이 책 어디에서도 쓰지 않으므로 **의도적으로 다루지 않았습니다.** 정확한 내용이 필요하면 Arm 공식 Architecture Reference Manual(ARM DDI 0487)의 SVE 부분을 참고하세요.
- **암호화 확장(Crypto Extension)** — `AESE`/`AESD`/`SHA1H` 같은 명령어입니다. 마찬가지로 이 책의 범위 밖입니다.
- **포인터 인증(Pointer Authentication, PAC)과 분기 대상 식별(BTI)** — ARMv8.3·8.5에서 추가된 보안 확장으로, `PACIASP`/`AUTIASP`/`BTI` 같은 명령어가 있습니다. 26~28장에서 다루는 보안 아키텍처와 관련이 있지만, 이 부록에서는 명령어 문법까지 검증하지 못했습니다. 다루게 된다면 정오표나 개정판에서 실제 검증을 거쳐 추가하겠습니다.

이 부록에 실린 모든 명령어는 **B 명령어 색인(B.12절)에 있는 것이 전부**입니다. 그 하나하나는 위에서 실제 `aarch64-linux-gnu-as`/`objdump` 결과로 확인했습니다.

색인에 없는 A64 명령어를 이 책 어딘가에서 만났는데 뜻이 궁금하다면 어떻게 할까요. Arm 공식 Architecture Reference Manual을 찾아보세요. 아니면 이 부록의 방식 그대로 **직접 조립하고 역어셈블해서** 확인해 보길 권합니다. 이 책이 107장 내내 지켜온 원칙이 바로 그것입니다. **말로 듣지 말고, 실행해서 확인하라.**

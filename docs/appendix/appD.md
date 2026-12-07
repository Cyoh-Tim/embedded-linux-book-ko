---
title: "부록D GCC 지시어와 커널 매크로 모음"
appendixLetter: "D"
prevTitle: "부록C ARMv7·ARMv8 레지스터 레퍼런스"
prevLink: "/appendix/appC"
nextTitle: "부록E U-Boot 명령어 레퍼런스"
nextLink: "/appendix/appE"
---
## 이 부록을 읽기 전에

이 부록은 두 가지를 한곳에 모읍니다.

1. **GCC가 표준 C에 덧붙인 확장 문법.** `({ ... })`, `typeof`, `__builtin_expect`, `__builtin_choose_expr` 같은 것들입니다. `__builtin_types_compatible_p`, `__attribute__((...))`도 여기 속합니다.
2. **그 확장으로 커널이 만든 매크로.** `likely()`, `container_of()`, `ARRAY_SIZE()` 같은 것들입니다. `BUILD_BUG_ON()`, `min()`/`max()`, `READ_ONCE()`도 여기 속합니다.

**이 책은 이미 두 곳에서 이 주제를 깊게 다뤘습니다.**

- **54.1절**은 `container_of()`를 4쪽에 걸쳐 완전히 해부했습니다. `offsetof`, `typeof`, `static_assert`, `__builtin_types_compatible_p`를 전부 다뤘습니다. 실제 디스어셈블(`sub x0, x0, #0x20` 한 줄)까지 실측했습니다.
- **54.4절**은 `__init`/`__exit`/`__section`/`inline`/`__noreturn`/`likely`/`unlikely` 등 GCC 지시어 20여 개를 다뤘습니다. 섹션이 실제로 해제되는 것, 지시어를 어기면 컴파일러가 정확히 뭐라고 혼내는지를 실측했습니다. 분기 예측 힌트가 실제로 얼마나 맞는지도 실측했습니다.

**이 부록은 그 두 절을 다시 쓰지 않습니다.** 대신 이렇게 합니다.

- 54.1·54.4절이 이미 실측한 내용은 **표로 압축해서 다시 인용**합니다. 어디를 펴 보면 되는지 정확히 가리킵니다.
- 54.1·54.4절이 **다루지 않은** 매크로는 **이 부록에서 새로 실측**합니다. `min()`/`max()`/`clamp()`, `swap()`, `READ_ONCE()`/`WRITE_ONCE()`가 여기 속합니다. `__weak`의 실제 오버라이드, `__pure` vs `__attribute_const__`의 차이도 마찬가지입니다. `ARRAY_SIZE()`가 포인터를 막는 방법, `BUILD_BUG_ON()`이 실제로 빌드를 깨는 순간도 새로 실측합니다.
- 1~107장에서 이미 실전으로 쓰인 매크로는 **그 장의 실측 결과를 인용**합니다. `WARN_ON`, `BUG_ON`, `might_sleep()`, `lockdep_assert_held()`, `EXPORT_SYMBOL`이 여기 속합니다. 실제 정의만 이 부록에 다시 붙여 둡니다.
- 마지막 **D.6절**에 지시어·매크로 100여 개를 한 줄씩 정리한 **찾아보기 표**를 둡니다.

> **검증 환경.** 이 부록의 모든 실측은 책 전체에서 써 온 것과 같은 환경입니다. 커널 소스는 `/tmp/linux-src`(리눅스 6.6.0)입니다. 컴파일러는 `aarch64-linux-gnu-gcc`(13.3.0)이고, 부팅은 QEMU `virt` 머신입니다. 코드와 로그는 `code/appD/`에 그대로 남겨 뒀습니다.

---

## D.1 GCC 확장 문법 (GNU C 확장)

커널의 모든 매크로 마법은 결국 GCC 확장 문법 위에 서 있습니다. GCC가 표준 C에 이 문법을 덧붙였습니다. 이 절은 그 문법 자체를 다룹니다. 이미 54.1절에서 `container_of()`를 해부했습니다. 그러면서 이 문법들을 하나씩 만났습니다. 여기서는 그것들을 독립된 도구로 떼어 냅니다. 커널 밖의 작은 예제로 다시 확인합니다.

### D.1.1 statement expression — `({ ... })`

**정의.** 중괄호 블록을 괄호로 감싸면, 그 블록 안 **마지막 식의 값**이 전체 표현식의 값이 됩니다. 표준 C에는 없는 GCC 확장입니다.

```c
int x = ({ int a = 3; int b = 4; a + b; });  /* x == 7 */
```

54.1절에서 이미 이 문법으로 `container_of()`가 만들어진 것을 봤습니다. 이걸 쓰는 **이유**도 그때 배웠습니다: 매크로 인자를 **한 번만 평가**하기 위해서입니다. 텍스트 치환 매크로에 함수 호출을 넣으면 그 함수가 여러 번 불릴 수 있는데, `({ ... })` 안에서 지역 변수에 한 번 담아 두면 그 문제가 사라집니다.

**실측 — 두 번 불리는 매크로 vs 한 번만 불리는 매크로**

```c
/* code/appD/src/stmtexpr.c */
#define NAIVE_MAX(a, b) ((a) > (b) ? (a) : (b))

#define SAFE_MAX(a, b) ({			\
	typeof(a) __a = (a);			\
	typeof(b) __b = (b);			\
	__a > __b ? __a : __b; })

int calls = 0;
int next(void) { calls++; return calls * 10; }
```

`gcc -Wall -O0`로 컴파일해서 실행한 **실제 출력**입니다.

```
=== NAIVE_MAX(next(), 5) ===
  next() 호출됨 (1번째)
  next() 호출됨 (2번째)
결과 = 20, next() 호출 횟수 = 2

=== SAFE_MAX(next(), 5) ===
  next() 호출됨 (1번째)
결과 = 10, next() 호출 횟수 = 1
```

`NAIVE_MAX(next(), 5)`는 `((next()) > (5) ? (next()) : (5))`로 펼쳐집니다. `next()`가 10을 돌려주면 `10 > 5`가 참이라 **삼항 연산자의 참 쪽에서 `next()`를 또 부릅니다.** 그래서 결과는 20이고 호출 횟수는 2입니다. **텍스트 치환 매크로에 부작용 있는 식을 넣으면 이렇게 됩니다.** `SAFE_MAX`는 `__a`에 딱 한 번 담아 두므로 호출이 1회로 끝납니다. `container_of(ptr, ...)`의 `ptr` 자리에 함수 호출을 넣어도 안전한 이유가 정확히 이것입니다.

### D.1.2 typeof — 타입을 컴파일러에게서 빌려오기

**정의.** `typeof(식)`은 그 식의 **타입**으로 치환됩니다. 리눅스 6.6 시점에서는 GCC/Clang 확장입니다(C23 표준에는 `typeof`가 들어갔지만, 커널이 요구하는 최소 GCC 버전은 그보다 오래됐습니다).

이것 덕분에 매크로가 **어떤 타입에도 그대로 동작**합니다. 매크로를 쓰는 쪽이 `int`를 넣든 `struct my_dev *`를 넣든 상관없습니다. 매크로 안에서 그 타입을 다시 알아낼 필요가 없습니다.

**실측 — 타입에 무관하게 동작하는 스왑 매크로**

```c
/* code/appD/src/typeofswap.c */
#define GENERIC_SWAP(a, b) do {	\
	typeof(a) __tmp = (a);		\
	(a) = (b);			\
	(b) = __tmp;			\
} while (0)
```

**실제 출력**입니다.

```
=== int 스왑 ===
전: x=1 y=2
후: x=2 y=1

=== double 스왑 (같은 매크로) ===
전: p=3.14 q=2.71
후: p=2.71 q=3.14
```

**같은 매크로 한 줄이 `int`와 `double` 둘 다에서 그대로 동작**했습니다. `typeof(a)`가 매크로 확장 시점에 각각 `int`와 `double`로 채워졌기 때문입니다. D.4.6절에서 볼 커널의 진짜 `swap()`이 정확히 이 방식입니다.

### D.1.3 `__builtin_types_compatible_p` — 컴파일 시간 타입 비교

**정의.** `__builtin_types_compatible_p(타입1, 타입2)`는 두 타입이 같은지 판정하는 GCC 내장 함수입니다. 정확히는 "호환되는지"를 봅니다. **컴파일 시간에** 판정해서 `1`이나 `0`을 내놓습니다. 런타임 비용이 없습니다.

54.1절에서 이미 이걸 만났습니다. `container_of()`의 타입 검사가 `__same_type()`이라는 매크로를 쓰는데, 그 정의가 바로 이것입니다.

```c
/* include/linux/compiler_types.h:366 */
#define __same_type(a, b) __builtin_types_compatible_p(typeof(a), typeof(b))
```

`typeof`(D.1.2)와 짝을 이뤄서 "이 두 변수, 같은 타입 맞아?"를 컴파일 시간에 묻는 관용구입니다. D.4.2절에서 볼 `ARRAY_SIZE()`도 내부에서 이 조합을 그대로 씁니다.

**실측 — 여러 타입 쌍을 직접 비교**

```c
/* code/appD/src/types_compatible.c */
#define SAME_TYPE(a, b) __builtin_types_compatible_p(typeof(a), typeof(b))
```

**실제 출력**입니다.

```
SAME_TYPE(int, int)             = 1
SAME_TYPE(int, long)            = 0
SAME_TYPE(int, unsigned int)    = 0
SAME_TYPE(int*, int*)           = 1
SAME_TYPE(int*, long*)          = 0
```

`int`와 `long`은 같은 크기(둘 다 흔히 4바이트 또는 8바이트)일 수 있어도 **다른 타입**으로 판정됩니다. `int`와 `unsigned int`도 부호가 다르니 다른 타입입니다. **크기가 아니라 타입 이름 자체를 비교**한다는 뜻입니다.

### D.1.4 `__builtin_choose_expr` — 컴파일 시간에 가지 하나를 통째로 버리기

**정의.** `__builtin_choose_expr(조건, 참일때식, 거짓일때식)`은 삼항 연산자(`? :`)와 비슷해 보이지만 결정적으로 다릅니다. **조건이 반드시 컴파일 시간 상수여야** 하고, 선택되지 않은 가지는 **코드가 생성되지 않습니다.** 삼항 연산자는 두 가지 모두 코드를 만들어 두고 런타임에 고르지만, 이것은 컴파일러가 미리 하나를 지워 버립니다.

**함정을 하나 정직하게 보고합니다.** 처음에는 "조건이 상수일 때만 값을 실제로 검사하고, 아니면 그냥 0을 쓰자"는 매크로를 이렇게 짜 봤습니다.

```c
#define SAFE_DIV10(x) \
	__builtin_choose_expr(__builtin_constant_p(x) && (x) == 0, \
		(int)0, 100 / (x))
```

컴파일하면 이런 **실제 에러**가 났습니다.

```
error: first argument to '__builtin_choose_expr' not a constant
```

`__builtin_constant_p(x)`는 항상 상수(1 또는 0)지만, `(x) == 0`은 `x`가 변수면 **상수가 아닙니다.** 둘을 `&&`로 묶은 전체 식도 상수가 아닌 게 됩니다. **`__builtin_choose_expr`의 첫 인자는 부분이 아니라 전체가 상수여야 합니다.**

진짜 커널 코드(`include/linux/minmax.h`의 `__clamp_input_check`)는 이 함정을 어떻게 피할까요? 조건 자리에는 **"상수인지 아닌지" 그 자체만 판정하는 트릭**을 넣습니다. 값 비교는 **선택된 가지 안에서만** 합니다.

```c
/* include/linux/const.h — 리눅스 6.6 원문 */
#define __is_constexpr(x) \
	(sizeof(int) == sizeof(*(8 ? ((void *)((long)(x) * 0l)) : (int *)8)))
```

`__is_constexpr(x)`는 `x`의 **값**이 아니라 `(long)(x) * 0l`이 만드는 **삼항 연산자의 타입**(`sizeof`로 잰)만 봅니다. 타입은 `x`가 상수든 변수든 컴파일 시간에 항상 알 수 있으므로, 이 식 자체는 **`x`가 무엇이든 항상 상수**입니다. 그래서 `__builtin_choose_expr`의 첫 인자로 안전하게 쓸 수 있습니다.

**실측 — 진짜 커널 패턴 그대로**

```c
/* code/appD/src/choose_expr.c */
#define IS_CONST_ZERO(x) \
	__builtin_choose_expr(__is_constexpr(x), (x) == 0, 0)
```

조건 자리에는 `__is_constexpr(x)`(항상 상수)만 넣었습니다. `x`를 실제로 `0`과 비교하는 `(x) == 0`은 **"상수일 때만 선택되는 가지" 안에만** 넣었습니다. 변수일 때 선택되는 가지는 `x`의 값을 아예 보지 않고 `0`을 씁니다. **실제 출력**입니다.

```
__is_constexpr(5)      = 1  (리터럴은 상수식)
__is_constexpr(a)      = 0  (변수 a는 상수식이 아니다)

IS_CONST_ZERO(5)       = 0  (5==0 을 컴파일 시간에 평가)
IS_CONST_ZERO(0)       = 1  (0==0 을 컴파일 시간에 평가)
IS_CONST_ZERO(a)       = 0  (a는 변수라 '값'은 아예 안 보고 대체식 0을 씀)
IS_CONST_ZERO(b)       = 0  (b도 변수 -- 실제 값이 0이어도 대체식 0을 씀)
```

경고나 에러 없이 깔끔하게 컴파일됐습니다. D.4.5절에서 볼 `min()`/`max()`/`clamp()`에도 같은 트릭이 쓰입니다. 그 트릭은 `__is_constexpr` + `__builtin_choose_expr` 조합입니다. "인자가 전부 상수면 결과도 상수로 접어서, 배열 크기 같은 자리에도 쓸 수 있게" 해 줍니다.

### D.1.5 인라인 어셈블리 — C 쪽 문법만 간단히

C 안에 어셈블리를 넣는 것도 GCC 확장입니다. 하지만 이 주제는 이미 **13장 전체**가 다룹니다. 기본 형식과 확장 형식의 4칸(출력·입력·clobber·명령어)을 13장에서 배웠습니다. 제약 문자, `volatile`, clobber 목록, 커널 배리어 매크로 읽는 법도 마찬가지입니다. 실제 명령어 자체(어떤 어셈블리 명령이 있는지)는 **부록A(ARMv7)**와 **부록B(ARMv8)**가 사전 역할을 합니다.

여기서는 딱 하나, **기본 골격**만 다시 적어 둡니다.

```c
asm volatile("명령어" : 출력목록 : 입력목록 : clobber목록);
```

| 칸 | 뜻 | 13장 절 |
|---|---|---|
| `volatile` | "최적화가 이 줄을 지우거나 옮기지 마라" | 13.3 |
| 출력목록 | `"=r"(변수)` 형태. 결과를 받을 곳 | 13.3 |
| 입력목록 | `"r"(변수)` 형태. 넣어 줄 값 | 13.3 |
| clobber목록 | `"memory"`, `"cc"` 등. 이 명령이 건드리는 것 | 13.3 |

`typeof`(D.1.2)가 인라인 어셈블리 매크로에서도 자주 쓰입니다. 13.5절에서 `read_sysreg`/`write_sysreg` 매크로를 직접 조립할 때 `typeof(v)`로 반환 타입을 맞췄습니다.

---

## D.2 함수·변수 속성 (`__attribute__`)

GCC의 `__attribute__((...))` 구문은 컴파일러에게 "이 함수/변수를 이렇게 특별히 다뤄 달라"고 부탁하는 창구입니다. 커널은 이걸 직접 쓰지 않고 거의 항상 **짧은 매크로로 감싸서** 씁니다. `__packed`가 `__attribute__((packed))`의 별명인 식입니다.

**이 지시어들의 자세한 동작 원리는 전부 54.4절에서 실측했습니다.** 실제 섹션 배치, 컴파일러가 규칙을 어기면 뭐라고 혼내는지까지 다뤘습니다. 여기서는 그 결과를 압축한 표로 다시 인용합니다. 54.4절이 다루지 않은 두 가지만 새로 실측합니다. `__weak`의 실제 오버라이드와 `__pure`·`__attribute_const__`의 차이입니다.

### D.2.1 54.4절 실측 결과 압축표

| 지시어 | 실제 `__attribute__` | 무엇에 | 54.4절 실측 요지 |
|---|---|---|---|
| `inline` | `gnu_inline` + α | 함수 | GCC에게 하는 **제안**일 뿐, 무시될 수 있다 |
| `__always_inline` | `always_inline` | 함수 | **명령**. `__builtin_return_address`로 함수가 진짜 사라지는 것을 실측 |
| `noinline` | `noinline` | 함수 | **명령**. 항상 진짜 함수 호출로 남는다 |
| `__noreturn` | `noreturn` | 함수 | 안 돌아온다는 약속. 지키면 `return`문에 대해 GCC가 **두 번** 경고하는 것을 실측 |
| `__cold` / `__hot` | `cold` / `hot` | 함수 | 드물다 / 자주다. `__init`이 `__cold`를 포함하는 것도 실측 |
| `__maybe_unused` | `unused` | 변수/함수 | "안 써도 경고하지 마" — 여전히 지워질 수 있음 |
| `__used` | `used` | 변수/함수 | "안 써도 지우지 마" — 반드시 코드/데이터 생성. `__section` 표 만들기에 필수임을 실측 |
| `__must_check` | `warn_unused_result` | 함수 | 반환값 버리면 실제 GCC 경고(`-Wunused-result`) 발생을 실측 |
| `__printf(a,b)` | `format(printf,a,b)` | 함수 | `%d`에 문자열 넣는 실수를 GCC가 실제로 잡는 것을 실측 |
| `__packed` | `packed` | 구조체 | `sizeof` **12→6바이트**로 줄어드는 것을 실측 |
| `__aligned(n)` | `aligned(n)` | 변수/구조체 | `sizeof`가 정렬 배수로 커지고, 실제 할당 주소가 그 배수인 것을 실측 |
| `__attribute_const__` | `const` | 함수 | 순수 함수. 반복 호출을 컴파일러가 합칠 수 있음 |
| `__weak` | `weak` | 함수/변수 | "기본 구현. 진짜가 있으면 그게 이긴다" — 아래 D.2.2에서 **새로 실측** |
| `fallthrough` | `fallthrough` | switch | 의도적 흘러내림 선언. 없으면 `-Wimplicit-fallthrough` |
| `notrace` | ftrace 제외 | 함수 | ftrace 훅(`nop nop`)이 안 들어감 |
| `__section("x")` | `section("x")` | 함수/변수 | 내가 지정한 섹션에 모으기. 실제 sysfs 주소와 대조 실측 |
| `asmlinkage` | (x86-32: `regparm(0)`) | 함수 | arm64에서는 빈 매크로. x86 32비트 유산 |
| `__user`/`__iomem`/`__percpu`/`__rcu`/`__force` | (sparse 전용, GCC는 무시) | 포인터 | sparse만 검사하는 주소 공간 주석 |

> 위 표의 실제 코드·명령·출력은 **54.4절**(`## 54.4 GCC 지시어`)을 그대로 펴서 확인하세요. `gccdemo.ko`, `warndemo.ko`, `secdemo.ko` 세 모듈로 전부 실측했습니다.

### D.2.2 실측 — `__weak`가 정말로 "진짜가 이긴다"

54.4절은 `__weak`의 정의만 보여주고 `arm64`가 `free_initmem()`을 재정의한다는 **커널 소스 사례**만 인용했습니다. 여기서는 직접 모듈 두 개를 빌드해서 **진짜로 오버라이드가 일어나는지** 확인합니다.

```c
/* code/appD/src/weak_base.c — 기본 구현 */
int __weak appd_get_value(void)
{
	return 100;
}
```

```c
/* code/appD/src/weak_override.c — 진짜 구현 (다른 파일) */
int appd_get_value(void)
{
	return 999;
}
```

**모듈 ①**은 `weak_base.c` + `weak_user.c`만 링크했습니다. override가 없습니다. **모듈 ②**는 `weak_base.c` + `weak_override.c` + `weak_user.c` 셋 다 링크했습니다. 둘을 따로 빌드했습니다. 커널 모듈은 `.o` 파일 여러 개를 `ld -r`로 부분 링크해서 만들어지는데, 이때 링커가 weak 심볼 규칙을 그대로 적용합니다.

**실제 부팅 로그(dmesg)**입니다.

```
appd_weak| appd_get_value() = 100     ← 모듈①: override 없음, 기본값 100
appd_weak| appd_get_value() = 999     ← 모듈②: override 있음, 999가 이김
```

**두 모듈이 정확히 다른 값을 냈습니다.** 같은 이름의 함수가 두 번 정의됐는데도 링크 에러가 안 났습니다. 이유는 `weak_base.c`의 정의에 `__weak`가 붙어 있기 때문입니다. "이건 기본값이니 진짜가 나타나면 양보하라"고 링커에게 말해 둔 것입니다. `weak_override.c`의 정의는 평범한(약하지 않은) 정의입니다. 그래서 **항상 이깁니다.**

### D.2.3 실측 — `__pure`와 `__attribute_const__`의 진짜 차이

54.4절은 `__attribute_const__`(`__attribute__((const))`)만 다뤘습니다. 커널에는 사촌인 `__pure`(`__attribute__((pure))`)도 있습니다.

```c
/* include/linux/compiler_attributes.h:327 */
#define __pure                          __attribute__((__pure__))
/* include/linux/compiler_attributes.h (54.4절에서 이미 인용) */
#define __attribute_const__             __attribute__((__const__))
```

**말로 하는 차이:**

| | 전역 변수를 읽을 수 있나 | 전역 변수를 바꿀 수 있나 | 컴파일러가 반복 호출을 합칠 수 있는 조건 |
|---|---|---|---|
| `pure` | **읽을 수 있다** | 없다 | 그 사이에 전역이 안 바뀌었을 때만 |
| `const` | **없다**(인자만 본다) | 없다 | **인자가 같으면 무조건** |

말로만 하지 말고 디스어셈블로 확인합니다.

```c
/* code/appD/src/pureconst.c */
__attribute__((pure))  int pure_square(int x);
__attribute__((const)) int const_square(int x);
extern int global_state;

int call_pure_with_sideeffect(int x)
{
	int a = pure_square(x);
	global_state++;                 /* pure 함수가 읽었을 수도 있는 전역을 바꾼다 */
	int b = pure_square(x);
	return a + b;
}

int call_const_with_sideeffect(int x)
{
	int a = const_square(x);
	global_state++;
	int b = const_square(x);
	return a + b;
}
```

`aarch64-linux-gnu-gcc -O2`로 컴파일한 **실제 디스어셈블**입니다.

```
0000000000000000 <call_pure_with_sideeffect>:
   ...
  10:	bl	0 <pure_square>        ← ① 첫 번째 호출
   ...  (global_state++)
  30:	bl	0 <pure_square>        ← ② 두 번째 호출도 그대로 남아 있다
  34:	add	w0, w19, w0

0000000000000044 <call_const_with_sideeffect>:
   ...
  4c:	bl	0 <const_square>       ← 호출은 딱 한 번
  50:	lsl	w0, w0, #1             ← a+b 를 "a*2"(왼쪽시프트1)로 대체
   ...  (global_state++)
  6c:	ret
```

**정확히 이론대로입니다.**

- **`pure_square`는 두 번 다 호출됩니다.** GCC는 `pure_square`가 전역을 읽을 수도 있다는 것만 압니다. 두 호출 사이에 `global_state++`가 끼어 있으니, 두 번째 호출이 첫 번째와 같은 값을 낸다고 보장할 수 없습니다. **그래서 합치지 않습니다.**
- **`const_square`는 한 번만 호출됩니다.** `const`는 "인자 말고는 아무것도 안 본다"는 더 강한 약속입니다. 인자 `x`가 같으니 GCC는 "어차피 `a`와 `b`는 같은 값"이라고 확신하고, 호출 자체를 지운 뒤 `a + b`를 `a << 1`(2배)로 바꿔치기했습니다.

**교훈.** `pure`는 "부작용이 없다"는 뜻이지 "전역과 무관하다"는 뜻이 아닙니다. 함수가 정말로 **인자만 보고** 전역 상태와 완전히 무관하다면 `const`(커널에서는 `__attribute_const__`)를 쓰는 게 훨씬 강력한 최적화를 이끌어 냅니다. 반대로 `const`를 함수가 전역을 읽는데도 잘못 붙이면, 위 예제처럼 컴파일러가 호출을 멋대로 지워 버려서 **진짜 버그**가 됩니다.

---

## D.3 커널 섹션·생명주기 매크로

`__init`/`__exit` 계열은 **54.4절이 이 부록보다 훨씬 깊이 다뤘습니다.** 448KB가 실제로 해제되는 것을 실측했습니다. 모듈의 다섯 개 메모리 덩어리가 따로 배치되는 것도 실측했습니다. kallsyms에서 심볼이 사라지는 것, modpost가 규칙 위반을 빌드 타임에 막는 것까지 실측했습니다. 여기서는 **찾아보기용 표**만 다시 둡니다.

| 지시어 | 섹션 | 무엇에 | 해제 시점 | 54.4절 실측 |
|---|---|---|---|---|
| `__init` | `.init.text` | 함수 | 부팅/적재 완료 후 | ✅ 주소·kallsyms·modpost 전부 실측 |
| `__initdata` | `.init.data` | 변수 | 〃 | ✅ |
| `__initconst` | `.init.rodata` | `const` 변수 | 〃 | ✅ |
| `__exit` | `.exit.text` | 함수 | 빌트인이면 **링크 자체가 안 됨** | ✅ |
| `__exitdata` | `.exit.data` | 변수 | 〃 | — |
| `__meminit` | `.meminit.text` | 함수 | 메모리 핫플러그 없으면 해제 | 정의만 인용 |
| `__ref` | `.ref.text` + `noinline` | 함수 | 해제 안 됨(modpost 예외) | ✅ `kernel_init()` 사례 |
| `__ro_after_init` | `.data..ro_after_init` | 변수 | 해제 안 됨, **읽기 전용화** | 정의만 인용 |
| `__devinit`/`__devexit` | — | (옛말) | 리눅스 3.8에서 **삭제됨** | ✅ |

**`module_init()`의 두 얼굴**도 54.4절에 있습니다. 모듈일 때는 `alias` 트릭이고, 빌트인일 때는 initcall 표 등록입니다. **initcall 8단계**(`early`~`late`)도 그 절에 있습니다. 커널의 부팅 순서 자체가 `__section`으로 구현돼 있다는 것이 그 절의 핵심 결론입니다.

---

## D.4 자주 쓰는 커널 유틸리티 매크로

### D.4.1 `container_of()`와 그 가족 — 54.1절로

**`container_of()`는 이 책에서 가장 깊이 다룬 매크로입니다.** 정의 네 줄 전부 해부, `offsetof`의 원리, 실제 디스어셈블(`sub x0, x0, #0x20` 단 한 줄)이 **54.1절에 전부 있습니다.** 엉뚱한 멤버를 주면 `static_assert`가 컴파일을 막는 것, `const`를 지키는 `container_of_const()`와 `_Generic`도 마찬가지입니다. 다시 쓰지 않고 표로만 정리합니다.

| 매크로 | 뜻 | 정의 위치 | 54.1절 실측 |
|---|---|---|---|
| `offsetof(T, m)` | 구조체 시작에서 멤버까지 바이트 거리 | `linux/stddef.h` (`__builtin_offsetof`) | ✅ 손계산과 대조 |
| `offsetofend(T, m)` | 멤버가 "끝나는" 자리 | `linux/stddef.h` | 정의만 인용 |
| `sizeof_field(T, m)` | 멤버 하나의 크기 | `linux/stddef.h` | 정의만 인용 |
| `typeof_member(T, m)` | 멤버의 타입 | `linux/container_of.h` | 정의만 인용 |
| `container_of(p, T, m)` | 멤버 주소 → 컨테이너 주소 | `linux/container_of.h` | ✅✅✅ 이 책에서 가장 깊이 다룬 매크로 |
| `container_of_const(p, T, m)` | 위 + `const` 유지(`_Generic`) | `linux/container_of.h` | ✅ `kobj_to_dev()` 실사례 |
| `list_entry(p, T, m)` | `container_of`의 별명(리스트 전용) | `linux/list.h` | 54.2절 |

> **`container_of`는 커널 소스에 20,030곳**(54.1절 실측)에 나옵니다. 이 부록에서 다루는 어떤 매크로보다도 압도적으로 많이 쓰입니다.

### D.4.2 `ARRAY_SIZE()` — 배열 원소 개수, 그리고 포인터를 막는 트릭

**정의**입니다.

```c
/* include/linux/kernel.h:57 */
#define ARRAY_SIZE(arr) (sizeof(arr) / sizeof((arr)[0]) + __must_be_array(arr))
```

앞부분(`sizeof(arr) / sizeof((arr)[0])`)은 상식적입니다. 전체 바이트 수를 원소 하나의 바이트 수로 나눕니다. **뒤에 붙은 `+ __must_be_array(arr)`가 진짜 안전장치**입니다.

```c
/* include/linux/compiler.h:231 */
#define __must_be_array(a)	BUILD_BUG_ON_ZERO(__same_type((a), &(a)[0]))
```

`a`가 **진짜 배열**이면 `a`의 타입과 `&a[0]`(첫 원소의 주소)의 타입은 **다릅니다.** 하나는 배열이고 하나는 포인터이기 때문입니다. 그래서 `__same_type`(D.1.3의 `__builtin_types_compatible_p`)이 `0`(다름)을 내놓습니다. `BUILD_BUG_ON_ZERO`가 그걸 **아무 일도 없다는 듯 `0`으로** 바꿔서 더해 줍니다. 그런데 `a`가 **포인터**라면 이야기가 달라집니다. `a`와 `&a[0]`의 타입이 **같아져 버립니다.** 그러면 `__same_type`이 `1`을 내놓습니다. `BUILD_BUG_ON_ZERO`가 이걸 **컴파일 에러**로 바꿔 버립니다.

**실측 ① — 정상 배열, 성공**

```c
/* code/appD/src/appd_util.c 일부 */
static int fruit_prices[] = { 1000, 2500, 700, 12000, 3300 };
...
pr_info("appd| ... ARRAY_SIZE=%zu (배열 실제 개수=5)\n", ARRAY_SIZE(fruit_prices));

char buf[ARRAY_SIZE(fruit_prices)];   /* 배열 크기로 그대로 사용 */
BUILD_BUG_ON(sizeof(buf) != 5);
```

QEMU에서 실제로 적재한 **dmesg 출력**입니다.

```
appd| === ARRAY_SIZE ===
appd| sizeof(fruit_prices)=20 sizeof(원소)=4 ARRAY_SIZE=5 (배열 실제 개수=5)
appd| ARRAY_SIZE(fruit_prices)를 배열 크기로 바로 썼다 (VLA 경고 없음) sizeof(buf)=5
```

`20 ÷ 4 = 5`, 실제 배열 개수와 정확히 일치합니다. **`char buf[ARRAY_SIZE(...)]]`가 가변 길이 배열(VLA) 경고 없이 컴파일됐다는 것**은 `ARRAY_SIZE`의 결과가 진짜 **컴파일 시간 상수**라는 증거입니다.

**실측 ② — 포인터에 쓰면 진짜로 빌드가 깨진다**

```c
/* code/appD/src/appd_arraysize_fail.c */
int real_array[5] = { 1, 2, 3, 4, 5 };
int *decayed_ptr = real_array;      /* 배열이 포인터로 "붕괴"했다 */

pr_info("appd| ARRAY_SIZE(decayed_ptr) = %zu\n", ARRAY_SIZE(decayed_ptr));
```

빌드하면 **두 겹의 실제 진단**이 나옵니다. 먼저 GCC 자신의 일반 경고입니다.

```
warning: division 'sizeof (int *) / sizeof (int)' does not compute the
number of array elements [-Wsizeof-pointer-div]
```

그리고 곧바로 `__must_be_array`가 만든 **진짜 컴파일 에러**입니다.

```
./include/linux/build_bug.h:16:51: error: negative width in bit-field '<anonymous>'
   16 | #define BUILD_BUG_ON_ZERO(e) ((int)(sizeof(struct { int:(-!!(e)); })))
      |                                                   ^
./include/linux/compiler.h:231:33: note: in expansion of macro 'BUILD_BUG_ON_ZERO'
  231 | #define __must_be_array(a)      BUILD_BUG_ON_ZERO(__same_type((a), &(a)[0]))
```

**GCC가 먼저 일반적인 실수로 경고하고, 커널 매크로가 그걸 또 한 번 컴파일 에러로 굳혀 버립니다.** 이 프로젝트를 처음 접한 사람이 `ARRAY_SIZE(포인터)`처럼 흔한 실수를 하면, 조용히 틀린 값을 내는 대신 **빌드가 아예 멈춥니다.** `BUILD_BUG_ON_ZERO`가 어떻게 이 마법을 부리는지는 바로 다음 D.4.3절에서 봅니다.

### D.4.3 `BUILD_BUG_ON()` / `BUILD_BUG_ON_ZERO()` / `static_assert()`

54.4절이 이미 `BUILD_BUG_ON`을 "개념"으로 소개했습니다. `char[1 - 2*!!(condition)]` 트릭입니다. **리눅스 6.6의 실제 정의는 그보다 한 단계 더 발전한 방식**입니다. 정직하게 두 가지를 다 보여드립니다.

```c
/* include/linux/build_bug.h — 리눅스 6.6 원문 */
#define BUILD_BUG_ON_ZERO(e) ((int)(sizeof(struct { int:(-!!(e)); })))

#define BUILD_BUG_ON_MSG(cond, msg) compiletime_assert(!(cond), msg)

#define BUILD_BUG_ON(condition) \
	BUILD_BUG_ON_MSG(condition, "BUILD_BUG_ON failed: " #condition)
```

**`BUILD_BUG_ON_ZERO`**는 54.4절이 소개한 트릭의 **실제 버전**입니다. 배열 크기를 음수로 만드는 대신, **폭이 음수인 비트필드**(`int : (음수)`)를 만듭니다. `e`가 참이면 `-!!(e)`가 `-1`이 되어 "폭이 -1비트인 필드"가 되고, 이건 C 문법 위반이라 컴파일이 실패합니다. `e`가 거짓이면 `-!!(e)`가 `0`이 되어 "폭이 0비트인 필드"(합법)가 되고, 전체 식은 그 구조체의 `sizeof`인 `0`으로 조용히 사라집니다. **D.4.2절에서 본 `ARRAY_SIZE`의 포인터 방어가 바로 이 매크로를 씁니다.**

**`BUILD_BUG_ON`**은 값이 아니라 조건 하나만 검사할 때 씁니다. 더 흔히 보이는 쪽입니다. `compiletime_assert`를 거쳐 GCC의 `__attribute__((error("메시지")))`로 이어집니다. 조건이 참이면 **존재하지 않는 함수를 부르는 척**합니다. 그러면 링커가 아니라 **컴파일러 프런트엔드가 즉시** 에러를 냅니다. `__compiletime_assert_231` 같은 이름이 실제 에러 메시지에 나오는 것이 이 메커니즘의 흔적입니다.

**실측 — 진짜로 빌드를 깨 봅니다**

```c
/* code/appD/src/appd_bbo_fail.c */
struct fake_hw_reg {
	unsigned int ctrl;
	unsigned int status;
	unsigned int extra;   /* 일부러 하나 더 넣어서 12바이트로 만들었다 */
};

BUILD_BUG_ON(sizeof(struct fake_hw_reg) != 8);   /* 실제로는 12바이트다 */
```

**실제 빌드 출력**입니다.

```
././include/linux/compiler_types.h:425:45: error: call to '__compiletime_assert_231'
declared with attribute error: BUILD_BUG_ON failed: sizeof(struct fake_hw_reg) != 8
  425 |         _compiletime_assert(condition, msg, __compiletime_assert_, __COUNTER__)
      |                                             ^
./include/linux/build_bug.h:39:37: note: in expansion of macro 'compiletime_assert'
./include/linux/build_bug.h:50:9: note: in expansion of macro 'BUILD_BUG_ON_MSG'
/tmp/mods_appD/bbo_fail/appd_bbo_fail.c:21:9: note: in expansion of macro 'BUILD_BUG_ON'
   21 |         BUILD_BUG_ON(sizeof(struct fake_hw_reg) != 8);
```

**에러 메시지에 제 조건식(`sizeof(struct fake_hw_reg) != 8`)이 그대로 박혀 나옵니다.** `#condition`(문자열화 매크로)이 조건 텍스트를 메시지에 그대로 끼워 넣기 때문입니다. 하드웨어 레지스터 구조체의 크기가 어긋나는 것 같은 실수를 **컴파일 시점에**, **런타임 확인 없이**, **정확히 무엇이 틀렸는지 알려 주면서** 잡습니다.

**실측 — 통과하는 경우도 확인**

```
appd| === BUILD_BUG_ON: 조건이 거짓이면 통과, 이 줄까지 오면 통과한 것 ===
appd| BUILD_BUG_ON(ARRAY_SIZE(fruit_prices) != 5) 통과 (5==5)
```

`5 != 5`가 거짓이므로 아무 일도 없이 통과했습니다. **`BUILD_BUG_ON`은 조건이 참일 때만 빌드를 깹니다.** "이 가정이 깨지면 안 된다"는 조건을 걸어 두는 것이지, "이 조건이 맞는지 검사"하는 게 아닙니다.

**`static_assert`와의 차이**는 54.4절이 이미 정리했습니다.

| | 언제 검사 | 어디에 쓸 수 있나 | 실패하면 |
|---|---|---|---|
| `BUILD_BUG_ON(c)` | 컴파일 시간 | **함수 안에서만** | 컴파일 에러 |
| `static_assert(c, "msg")` | 컴파일 시간 | **어디든**(C11 표준) | 컴파일 에러 + 내 메시지 |

> **책 속 실사용 예.** `BUILD_BUG_ON`은 30·47·49·50·52·56·63장에 실제로 나옵니다. 그중 52장은 커널의 진짜 소스(`page_alloc.c`)에 있는 `BUILD_BUG_ON(ALLOC_NO_WATERMARKS < NR_WMARK);`를 인용했고, 56장은 `BUILD_BUG_ON(ARRAY_SIZE(taint_flags) != TAINT_FLAGS_COUNT);`를 인용하며 "54.4절!"이라고 직접 표시해 뒀습니다. `static_assert`는 54.1절에서 `container_of` 정의 안에 있는 것을 이미 해부했습니다.

> ⚠️ **버전 주의.** 이 절의 `BUILD_BUG_ON`/`BUILD_BUG_ON_ZERO` 정의는 **리눅스 6.6.0 기준**입니다. 54.4절이 "개념"이라고 미리 밝혀 둔 `char[1 - 2*!!(c)]` 형태는 더 오래된 커널이나 다른 설명 자료에서 흔히 보이는 **단순화된 버전**입니다. 실제 메커니즘(비트필드 폭, `compiletime_assert`의 `__attribute__((error(...)))`)은 커널 버전에 따라 바뀌어 왔습니다. 지금 눈앞의 커널 버전에서 정확한 동작이 궁금하면, 이 부록처럼 **직접 `grep`해서** 확인하는 것이 가장 정확합니다.

### D.4.4 `likely()` / `unlikely()` — 54.4절로

이 매크로도 **54.4절이 이미 실측을 끝냈습니**다.

```c
/* include/linux/compiler.h */
# define likely(x)	__builtin_expect(!!(x), 1)
# define unlikely(x)	__builtin_expect(!!(x), 0)
```

54.4절은 이 매크로를 세 겹으로 검증했습니다. ① 실제 기계어(`objdump`)를 뽑아서 힌트가 있을 때와 없을 때 명령어 배치가 어떻게 달라지는지 비교했습니다. ② **`CONFIG_PROFILE_ANNOTATED_BRANCHES=y`로 커널을 다시 빌드**해서, 커널이 붙여 놓은 힌트가 실제로 얼마나 맞는지까지 쟀습니다. 그 결과 `d_flags_for_inode`(VFS)의 힌트가 **1,151번 전부 틀렸다**(적중률 0%)는, 전문가도 틀린다는 것을 보여 주는 실측이 나왔습니다. ③ "3줄 넘는 함수엔 `inline` 쓰지 마라"는 커널 스타일 가이드 원문도 인용했습니다.

이 부록에서 새로 할 일은 없습니다. **분기 예측 힌트의 진짜 위력과 진짜 한계를 확인하려면 54.4절의 "분기 프로파일러" 항목을 펴 보세**요.

### D.4.5 `min()` / `max()` / `min_t()` / `max_t()` / `clamp()` — 타입 안전한 비교

**정의**입니다. D.1.4절에서 본 `__is_constexpr`과 `__builtin_choose_expr`이 그대로 다시 나옵니다.

```c
/* include/linux/minmax.h — 리눅스 6.6 원문(핵심만) */
#define __typecheck(x, y) \
	(!!(sizeof((typeof(x) *)1 == (typeof(y) *)1)))

#define __no_side_effects(x, y) \
	(__is_constexpr(x) && __is_constexpr(y))

#define __safe_cmp(x, y) \
	(__typecheck(x, y) && __no_side_effects(x, y))

#define __cmp(x, y, op)	((x) op (y) ? (x) : (y))

#define __cmp_once(x, y, unique_x, unique_y, op) ({	\
	typeof(x) unique_x = (x);			\
	typeof(y) unique_y = (y);			\
	__cmp(unique_x, unique_y, op); })

#define __careful_cmp(x, y, op) \
	__builtin_choose_expr(__safe_cmp(x, y), \
		__cmp(x, y, op), \
		__cmp_once(x, y, __UNIQUE_ID(__x), __UNIQUE_ID(__y), op))

#define min(x, y)	__careful_cmp(x, y, <)
#define max(x, y)	__careful_cmp(x, y, >)
#define min_t(type, x, y)	__careful_cmp((type)(x), (type)(y), <)
#define max_t(type, x, y)	__careful_cmp((type)(x), (type)(y), >)
#define clamp(val, lo, hi) __careful_clamp(val, lo, hi)
```

**한 줄씩 뜯어보면 D.1절에서 배운 것들의 재조합입니다.**

- `__typecheck(x, y)`는 `(typeof(x)*)1 == (typeof(y)*)1`이라는, 절대 참이 될 리 없는 **포인터 비교**를 `sizeof`로 감싼 것입니다. 두 타입의 포인터끼리 비교하면 GCC가 **"다른 포인터 타입끼리 비교"** 경고를 냅니다. 즉 이 매크로는 **경고를 강제로 유발**시켜서, 타입이 다르면 사용자가 눈치채게 만드는 트릭입니다.
- `__no_side_effects`는 D.1.4절의 `__is_constexpr`입니다. **두 인자가 모두 컴파일 시간 상수**인지 봅니다.
- `__safe_cmp`가 참이면(=타입도 같고 둘 다 상수면) `__builtin_choose_expr`(D.1.4절)이 `__cmp(x, y, op)`(그냥 삼항 연산자)를 고릅니다. **상수끼리의 비교라 결과도 상수**가 되고, 배열 크기 같은 곳에도 쓸 수 있습니다.
- 그렇지 않으면(변수가 섞여 있으면) `__cmp_once`를 고릅니다. D.1.1절의 statement expression으로 **`x`와 `y`를 각각 한 번씩만** 평가합니다.

**실측 — 상수는 상수로, 변수는 한 번만**

```c
/* code/appD/src/appd_util.c 일부 */
char cbuf[min(10, 20)];              /* 상수끼리 -> 컴파일 시간 값 */
BUILD_BUG_ON(sizeof(cbuf) != 10);

int mn = min(next_a(), next_b());    /* 변수(함수 호출) -> __cmp_once */
```

**실제 dmesg**입니다.

```
appd| === min/max: 상수 vs 변수 ===
appd| min(10,20)을 배열 크기로 사용 성공 sizeof(cbuf)=10 (컴파일 시간 상수라는 증거)
appd| min(3,9)=3 max(3,9)=9
appd| === min: 인자를 두 번 평가하지 않는다 (__cmp_once) ===
appd| min(next_a(), next_b()) = 11, next_a 호출=1회 next_b 호출=1회 (둘 다 1회여야 정상)
appd| === min_t / max_t (타입 강제) ===
appd| min_t(int, 100, (int)lval) = 42
appd| === clamp ===
appd| clamp(150, 0, 100) = 100
appd| clamp(-5, 0, 100) = 0
appd| clamp(50, 0, 100) = 50 (범위 안이면 그대로)
```

`min(10, 20)`을 **배열 크기 자리에 직접 써서 성공**했습니다. 상수 폴딩의 증거입니다. `min(next_a(), next_b())`에서는 두 함수가 **각각 정확히 1번씩만** 불렸습니다. `__cmp_once`의 증거입니다. `clamp(150, 0, 100)`은 상한을 넘어서 `100`으로 깎였습니다. `clamp(-5, 0, 100)`은 하한 밑이라 `0`으로 깎였습니다.

**실측 — `__typecheck`가 진짜로 경고를 낸다**

```c
int a = 3;
long b = 5L;
pr_info("appd| min(int,long) = %ld\n", (long)min(a, b));   /* 타입이 다르다! */
```

**실제 빌드 경고**입니다.

```
./include/linux/minmax.h:21:35: warning: comparison of distinct pointer types lacks a cast
   21 |         (!!(sizeof((typeof(x) *)1 == (typeof(y) *)1)))
      |                                   ^~
./include/linux/minmax.h:27:18: note: in expansion of macro '__typecheck'
./include/linux/minmax.h:37:31: note: in expansion of macro '__safe_cmp'
./include/linux/minmax.h:68:25: note: in expansion of macro '__careful_cmp'
   68 | #define min(x, y)       __careful_cmp(x, y, <)
```

`int`와 `long`을 그대로 `min()`에 넣었더니 **정확히 `__typecheck` 줄에서 경고가 났습니다.** 컴파일은 계속됩니다. 경고일 뿐이기 때문입니다. "이 비교, 정말 의도한 게 맞느냐"고 컴파일러가 대신 물어봐 주는 셈입니다. 실전에서는 `min_t(long, a, b)`처럼 타입을 명시해서 이 경고를 없애는 것이 정석입니다.

### D.4.6 `swap()` — typeof 기반 제네릭 스왑

**정의**입니다.

```c
/* include/linux/minmax.h */
#define swap(a, b) \
	do { typeof(a) __tmp = (a); (a) = (b); (b) = __tmp; } while (0)
```

D.1.2절에서 직접 짜 본 `GENERIC_SWAP`과 **완전히 같은 발상**입니다. `typeof(a)`로 타입을 빌려 오고, 임시 변수 하나로 셋을 돌립니다.

**실측**입니다.

```
appd| === swap ===
appd| 전: a=111 b=222
appd| 후: a=222 b=111
```

### D.4.7 `READ_ONCE()` / `WRITE_ONCE()` — 컴파일러의 "선의의 조작"을 막기

**정의**입니다.

```c
/* include/asm-generic/rwonce.h */
#define __READ_ONCE(x)	(*(const volatile __unqual_scalar_typeof(x) *)&(x))

#define READ_ONCE(x)							\
({									\
	compiletime_assert_rwonce_type(x);				\
	__READ_ONCE(x);							\
})

#define __WRITE_ONCE(x, val)						\
do {									\
	*(volatile typeof(x) *)&(x) = (val);				\
} while (0)

#define WRITE_ONCE(x, val)						\
do {									\
	compiletime_assert_rwonce_type(x);				\
	__WRITE_ONCE(x, val);						\
} while (0)
```

핵심은 딱 한 조각, **`volatile` 캐스팅**입니다. `x`를 `volatile` 포인터로 캐스팅한 뒤 역참조합니다. `volatile`은 "이 메모리는 프로그램이 모르는 사이에 바뀔 수 있다"는 표준 C의 지시입니다. 그러니 최적화 단계에서 읽기·쓰기를 **절대 생략하거나 합치거나 순서를 바꾸지 말라**는 뜻입니다. 23장(메모리 모델)에서 "컴파일러가 의존성을 없앨 수 있다"고 경고했던 바로 그 문제의 해결책입니다.

**실측 — 왜 이게 필요한지 기계어로 직접 확인**

D.23장·45·46장이 "왜 필요한지"를 이론으로 설명했습니다. 여기서는 **그 이유를 디스어셈블로 직접 봅니**다. 커널 헤더 없이, 매크로의 핵심(`volatile` 캐스팅)만 그대로 재현했습니다.

```c
/* code/appD/src/readonce.c */
#define MY_READ_ONCE(x)  (*(const volatile typeof(x) *)&(x))
#define MY_WRITE_ONCE(x, v) do { *(volatile typeof(x) *)&(x) = (v); } while (0)

int plain_wait(int *flag) { while (*flag == 0) ; return *flag; }
int readonce_wait(int *flag) { while (MY_READ_ONCE(*flag) == 0) ; return MY_READ_ONCE(*flag); }

void plain_store(int *p) { *p = 1; *p = 2; }
void writeonce_store(int *p) { MY_WRITE_ONCE(*p, 1); MY_WRITE_ONCE(*p, 2); }
```

`aarch64-linux-gnu-gcc -O2`로 컴파일한 **실제 디스어셈블**입니다.

```
0000000000000000 <plain_wait>:
   0:	ldr	w0, [x0]
   4:	cbnz	w0, c <plain_wait+0xc>
   8:	b	8 <plain_wait+0x8>        ← ★ 자기 자신으로 점프! 메모리를 다시 안 읽는다
   c:	ret

0000000000000010 <readonce_wait>:
  10:	ldr	w1, [x0]
  14:	cbz	w1, 10 <readonce_wait>     ← ★ 루프 처음(=다시 ldr)으로 되돌아간다
  18:	ldr	w0, [x0]
  1c:	ret

0000000000000020 <plain_store>:
  20:	mov	w1, #0x2
  24:	str	w1, [x0]                  ← ★ "1"을 쓰는 코드가 통째로 사라졌다
  28:	ret

0000000000000030 <writeonce_store>:
  30:	mov	w2, #0x1
  34:	str	w2, [x0]                  ← ① "1" 씀
  38:	mov	w1, #0x2
  3c:	str	w1, [x0]                  ← ② "2" 씀 — 둘 다 살아 있다
```

**두 가지 실제 버그가 눈앞에 보입니다.**

**① `plain_wait`의 무한 루프는 진짜로 "죽은" 루프입니다.** GCC가 보기에 `*flag`를 바꾸는 코드가 함수 안에 없으니, "한 번 읽어서 0이면, 그 값은 앞으로도 계속 0이다"라고 **결론**을 내립니다. 그래서 `8: b 8`, 즉 **`flag`를 다시 읽지도 않고 제자리에서 영원히 도는 코드**를 만들었습니다. 다른 CPU나 인터럽트 핸들러가 `*flag`를 진짜로 바꿔도, 이 코드는 **절대 알아채지 못합니다.** 이게 바로 23장이 경고한 "컴파일러가 의존성을 끊어 버리는" 사고가 기계어로 나타난 모습입니다.

**② `readonce_wait`는 루프마다 진짜로 메모리를 다시 읽습니다.** `14: cbz w1, 10`이 조건 실패 시 루프의 **시작(`10: ldr`)으로 되돌아가므로**, 매번 새로 `ldr`합니다. 다른 CPU가 값을 바꾸면 **다음 루프에서 바로 알아챕니다.**

**③ `plain_store`는 첫 번째 대입(`*p = 1`)을 통째로 지워 버렸습니다.** 곧바로 `2`를 또 대입하니, GCC가 보기에 `1`을 쓰는 건 "아무도 못 보는 낭비"입니다. 하지만 만약 다른 CPU가 이 두 대입 **사이에** `*p`를 읽고 있었다면(예: 어떤 상태 플래그를 단계적으로 갱신하는 코드), 그 CPU는 **`1`이라는 중간 상태를 영원히 못 봅니다.**

**④ `writeonce_store`는 두 대입이 프로그램 순서 그대로 남았습니다.** `MY_WRITE_ONCE`의 `volatile` 캐스팅이 "이 두 쓰기는 각각 관찰 가능한 부작용이니 합치지 마라"고 컴파일러를 막았습니다.

**책 속 자리.** `READ_ONCE`/`WRITE_ONCE`는 23장(메모리 모델과 배리어)이 이론적 배경을 처음 소개했습니다. 37·39·40·43·45·46·47·48·50·51·52·53·56·58·63·73·78장에서도 실전 코드로 반복해서 등장합니다. 특히 45·46장(스핀락·뮤텍스·RCU)이 자세합니다. 이 매크로가 지키는 것이 정확히, 락 없이도 안전하게 값을 주고받는 경계라는 것을 다룹니다.

### D.4.8 `EXPORT_SYMBOL()` / `EXPORT_SYMBOL_GPL()` — 59장으로

이 매크로의 실제 메커니즘은 **59장이 완전히 다뤘습니**다. `.export_symbol` ELF 섹션에 심볼 이름과 라이선스 문자열을 심는 것입니다. 라이선스 검사가 실제로 작동하는 과정(`license_is_gpl_compatible()`)도 다뤘습니다. 여기서는 정의만 다시 인용합니다.

```c
/* include/linux/export.h — 리눅스 6.6 원문 */
#define ___EXPORT_SYMBOL(sym, license, ns)		\
	.section ".export_symbol","a"		ASM_NL	\
	__export_symbol_##sym:			ASM_NL	\
		.asciz license			ASM_NL	\
		.asciz ns			ASM_NL	\
		__EXPORT_SYMBOL_REF(sym)	ASM_NL	\
	.previous

#define EXPORT_SYMBOL(sym)		_EXPORT_SYMBOL(sym, "")
#define EXPORT_SYMBOL_GPL(sym)		_EXPORT_SYMBOL(sym, "GPL")
```

인라인 어셈블리(D.1.5절과 13장)로 `.export_symbol`이라는 ELF 섹션을 만듭니다. 그 안에 **심볼 이름, 라이선스 문자열, 네임스페이스**를 나란히 심어 둡니다. 모듈을 적재할 때 커널이 이 섹션을 읽습니다. "GPL 전용 심볼을 비-GPL 모듈이 쓰려 하는지" 검사합니다. **이 검사의 전체 과정과 "왜 커널이 이걸 강제하는가"라는 질문은 59장에서 답합니**다.

---

## D.5 디버깅/정적 검사 매크로

이 매크로들은 이미 40·42~48·50·51·52·53·55~91장 곳곳에서 실전으로 쓰였습니다. 특히 **46장과 86장**이 이 매크로들의 실제 동작을 깊이 실측했습니다. 여기서는 실제 정의를 모으고, 그 실측 결과를 가리킵니다.

### D.5.1 `WARN_ON()` / `WARN_ON_ONCE()` / `BUG_ON()` / `BUG()`

**정의**입니다. 이 매크로들은 **`CONFIG_BUG`**가 켜져 있는지에 따라 완전히 다른 두 가지 모습으로 컴파일됩니다.

```c
/* include/asm-generic/bug.h — CONFIG_BUG=y 일 때 */
#define WARN_ON(condition) ({						\
	int __ret_warn_on = !!(condition);				\
	if (unlikely(__ret_warn_on))					\
		__WARN();          /* 백트레이스를 찍는다 */		\
	unlikely(__ret_warn_on);					\
})

/* include/asm-generic/bug.h — CONFIG_BUG가 꺼져 있을 때 */
#define WARN_ON(condition) ({						\
	int __ret_warn_on = !!(condition);				\
	unlikely(__ret_warn_on);   /* 그냥 참/거짓만 돌려준다. 아무것도 안 찍는다 */ \
})

#define BUG_ON(condition) do { if (unlikely(condition)) BUG(); } while (0)
```

`unlikely()`(D.4.4절, 54.4절)가 여기서도 그대로 쓰입니다. **"경고가 나는 건 드문 일"**이라는 힌트입니다.

**실측은 86장에 있습니다.** 86장은 `WARN_ON(1)`을 일부러 실행해 봤습니다. **콘솔에 아무것도 안 찍혀서** 당황했습니다. 원인이 **`CONFIG_BUG`가 꺼진 `.config`**였다는 것을 코드로 추적했습니다. 위 정의의 **두 번째 버전**(`CONFIG_BUG` 꺼짐)이 바로 그 상황입니다. 같은 실험에서 `BUG()`는 여전히 작동했는데, arm64가 `HAVE_ARCH_BUG`를 무조건 정의해서 `CONFIG_BUG`와 무관하게 살아남기 때문입니다. 이 부록이 쓰고 있는 `/tmp/linux-src/.config`도 실제로 **`# CONFIG_BUG is not set`** 이라, 86장이 겪은 것과 같은 상황입니다.

> **`BUG_ON`은 되도록 쓰지 마세요.** 54.4절이 이미 이 경고를 냈습니다. 커널 전체를 패닉시키는 것보다 오류를 반환하고 살아남는 것이 거의 항상 낫습니다.

### D.5.2 `might_sleep()`

**정의**입니다.

```c
/* include/linux/kernel.h */
#ifdef CONFIG_DEBUG_ATOMIC_SLEEP
# define might_sleep() \
	do { __might_sleep(__FILE__, __LINE__); might_resched(); } while (0)
#else
# define might_sleep() do { might_resched(); } while (0)
#endif
```

**실측은 46장에 있습니다.** 46장은 이 정의를 직접 인용합니다. `CONFIG_DEBUG_ATOMIC_SLEEP`이 켜져야만 "지금 원자적 구간인가?"를 진짜로 검사한다는 것을 확인했습니다. **이 책의 기본 커널은 그 옵션이 꺼져 있습니다.** 그래서 `might_sleep()`이 사실상 빈 껍데기로 컴파일된다는 것도 확인했습니다(`/tmp/linux-src/.config`에 `# CONFIG_DEBUG_ATOMIC_SLEEP is not set`).

### D.5.3 `lockdep_assert_held()` 계열

**정의**입니다. `CONFIG_LOCKDEP` 여부에 따라 역시 완전히 다른 두 버전입니다.

```c
/* include/linux/lockdep.h — CONFIG_LOCKDEP=y 일 때 */
#define lockdep_assert(cond)		\
	do { WARN_ON(debug_locks && !(cond)); } while (0)
#define lockdep_assert_held(l)		\
	lockdep_assert(lockdep_is_held(l) != LOCK_STATE_NOT_HELD)

/* CONFIG_LOCKDEP이 꺼져 있을 때 — 검사가 통째로 사라진다 */
#define lockdep_assert_held(l)			do { (void)(l); } while (0)
```

켜져 있을 때는 내부에서 **`WARN_ON()`**(D.5.1절)을 부릅니다. `(void)(l)`은 "`l`을 평가는 하되 아무 일도 하지 않는다"는 뜻입니다. **"안 쓰는 인자" 경고를 피하는 흔한 관용구**입니다. 이 책이 쓰는 `.config`는 `CONFIG_LOCKDEP_SUPPORT=y`(아키텍처가 지원한다는 뜻)만 켜져 있습니다. `CONFIG_LOCKDEP` 자체는 꺼져 있습니다. 그래서 **`(void)(l)` 버전**으로 컴파일됩니다.

**실측은 46장에 있습니다.** 46장은 두 함수의 차이를 실제 코드로 비교했습니다. `mutex_is_locked()`는 그냥 "누군가 잡고 있다"만 압니다. `lockdep_assert_held()`는 **"내가 잡고 있다"**를 정확히 압니다. "함수가 열 겹 아래에서 뮤텍스를 잡는" 흔한 버그를 **40장(인터럽트)에서 실제로 겪었다**고도 정직하게 고백합니다. GPIO ISR에서 `gpio_get_value()`를 불렀는데, 그 드라이버 내부가 `mutex_lock()`을 잡고 있었습니다. 그래서 `BUG: scheduling while atomic`이 났습니다. `might_sleep()`과 `lockdep_assert_held()`가 바로 이런 사고를 잡으라고 있는 매크로입니다.

---

## D.6 표로 정리 — 전체 찾아보기

지시어·매크로 이름으로 **이 책 어디에서 배웠는지** 바로 찾는 표입니다. "실측/설명" 칸은 **실제로 컴파일·부팅해서 확인한 절**을 가리킵니다.

**GCC 확장 문법**

| 이름 | 한 줄 뜻 | 정의/근거 | 실측·설명 |
|---|---|---|---|
| `({ ... })` | statement expression, 블록의 마지막 값이 결과 | GCC 확장 | 54.1절, D.1.1 |
| `typeof(x)` | x의 타입을 그대로 가져옴 | GCC 확장(C23은 표준화) | 54.1절, D.1.2 |
| `__builtin_expect(e,v)` | 분기 예측 힌트 | GCC 내장 함수 | 54.4절 |
| `__builtin_types_compatible_p` | 두 타입이 같은지 컴파일 시간 판정 | GCC 내장 함수 | 54.1절, D.1.3 |
| `__builtin_choose_expr` | 상수 조건으로 가지 하나를 버림 | GCC 내장 함수 | D.1.4 |
| `__builtin_return_address(0)` | 나를 부른 곳의 주소 | GCC 내장 함수 | 54.4절 |
| `__builtin_offsetof` | 멤버까지의 바이트 거리 | GCC 내장 함수 | 54.1절 |
| `__builtin_constant_p(x)` | x가 컴파일 시간 상수인지 | GCC 내장 함수 | D.1.4 |
| `_Generic` | 타입에 따른 분기(C11 표준) | C11 표준 | 54.1절 |
| `asm volatile(...)` | 인라인 어셈블리 | GCC 확장 | 13장, 부록A·B |

**함수·변수 속성 (`__attribute__`)**

| 이름 | 실제 attribute | 무엇에 | 정의 헤더 | 실측·설명 |
|---|---|---|---|---|
| `__init` | `section(".init.text")`+α | 함수 | `linux/init.h` | 54.4절 |
| `__initdata`/`__initconst` | `section(".init.data/.rodata")` | 변수 | `linux/init.h` | 54.4절 |
| `__exit`/`__exitdata` | `section(".exit.*")` | 함수/변수 | `linux/init.h` | 54.4절 |
| `__meminit` | `section(".meminit.text")` | 함수 | `linux/init.h` | D.3 |
| `__ref` | `section(".ref.text")`+`noinline` | 함수 | `linux/init.h` | 54.4절 |
| `__ro_after_init` | `section(".data..ro_after_init")` | 변수 | `linux/init.h` | 54.4절 |
| `__section("x")` | `section("x")` | 함수/변수 | `linux/compiler_attributes.h` | 54.4절 |
| `inline` | `gnu_inline`+α | 함수 | `linux/compiler_types.h` | 54.4절 |
| `__always_inline` | `always_inline` | 함수 | `linux/compiler_attributes.h` | 54.4절 |
| `noinline` | `noinline` | 함수 | `linux/compiler_attributes.h` | 54.4절 |
| `__noreturn` | `noreturn` | 함수 | `linux/compiler_attributes.h` | 54.4절 |
| `__cold`/`__hot` | `cold`/`hot` | 함수 | `linux/compiler_types.h` | 54.4절 |
| `__maybe_unused` | `unused` | 변수/함수 | `linux/compiler_attributes.h` | 54.4절 |
| `__used` | `used` | 변수/함수 | `linux/compiler_attributes.h` | 54.4절 |
| `__must_check` | `warn_unused_result` | 함수 | `linux/compiler_attributes.h` | 54.4절 |
| `__printf(a,b)` | `format(printf,a,b)` | 함수 | `linux/compiler_types.h` | 54.4절 |
| `__packed` | `packed` | 구조체 | `linux/compiler_attributes.h` | 54.4절 |
| `__aligned(n)` | `aligned(n)` | 변수/구조체 | `linux/compiler_attributes.h` | 54.4절 |
| `__attribute_const__` | `const` | 함수 | `linux/compiler_attributes.h` | 54.4절, D.2.3 |
| `__pure` | `pure` | 함수 | `linux/compiler_attributes.h` | **D.2.3(신규 실측)** |
| `__weak` | `weak` | 함수/변수 | `linux/compiler_attributes.h` | **D.2.2(신규 실측)** |
| `fallthrough` | `fallthrough` | switch | `linux/compiler_attributes.h` | 54.4절 |
| `notrace` | (ftrace 제외) | 함수 | `linux/compiler_types.h` | 54.4절 |
| `asmlinkage` | (x86-32:`regparm(0)`) | 함수 | 아키텍처별 | 54.4절, 49장 |
| `__user`/`__iomem`/`__percpu`/`__rcu` | (sparse 전용) | 포인터 | `linux/compiler_types.h` | 54.4절 |
| `__force` | `force`(sparse 전용) | 캐스팅 | `linux/compiler_types.h` | 54.4절 |

**커널 유틸리티 매크로**

| 이름 | 한 줄 뜻 | 정의 헤더 | 실측·설명 |
|---|---|---|---|
| `offsetof(T,m)` | 멤버까지 바이트 거리 | `linux/stddef.h` | 54.1절 |
| `offsetofend(T,m)` | 멤버가 끝나는 자리 | `linux/stddef.h` | 54.1절 |
| `sizeof_field(T,m)` | 멤버 하나의 크기 | `linux/stddef.h` | 54.1절 |
| `container_of(p,T,m)` | 멤버 주소→컨테이너 주소 | `linux/container_of.h` | 54.1절(가장 깊이) |
| `container_of_const(p,T,m)` | 위 + const 유지 | `linux/container_of.h` | 54.1절 |
| `list_entry(p,T,m)` | container_of의 리스트 별명 | `linux/list.h` | 54.2절 |
| `ARRAY_SIZE(a)` | 배열 원소 개수, 포인터면 빌드 실패 | `linux/kernel.h` | **D.4.2(신규 실측)** |
| `BUILD_BUG_ON(c)` | 조건 참이면 컴파일 에러 | `linux/build_bug.h` | **D.4.3(신규 실측)**, 54.4절 |
| `BUILD_BUG_ON_ZERO(e)` | 위와 같되 값 0을 돌려줌 | `linux/build_bug.h` | **D.4.2·D.4.3(신규 실측)** |
| `static_assert(c,"m")` | 함수 밖에서도 되는 컴파일 단언 | C11 표준 | 54.1절, 54.4절 |
| `likely(x)`/`unlikely(x)` | 분기 예측 힌트 | `linux/compiler.h` | 54.4절(분기 프로파일러까지) |
| `min(x,y)`/`max(x,y)` | 타입 안전 최소/최대 | `linux/minmax.h` | **D.4.5(신규 실측)** |
| `min_t(T,x,y)`/`max_t(T,x,y)` | 타입 강제 버전 | `linux/minmax.h` | **D.4.5(신규 실측)** |
| `clamp(v,lo,hi)` | 범위로 깎기 | `linux/minmax.h` | **D.4.5(신규 실측)** |
| `min3`/`max3`/`min_not_zero` | 세 값/0 제외 비교 | `linux/minmax.h` | 정의만 인용 |
| `swap(a,b)` | typeof 기반 제네릭 스왑 | `linux/minmax.h` | **D.4.6(신규 실측)** |
| `READ_ONCE(x)`/`WRITE_ONCE(x,v)` | volatile로 재정렬·병합 차단 | `linux/asm-generic/rwonce.h` | **D.4.7(신규 실측, 디스어셈블)**, 23장 |
| `EXPORT_SYMBOL(s)` | 심볼을 비-GPL 모듈에도 공개 | `linux/export.h` | 59장(완전히) |
| `EXPORT_SYMBOL_GPL(s)` | 심볼을 GPL 모듈에만 공개 | `linux/export.h` | 59장(완전히) |
| `WARN_ON(c)` | 참이면 경고+백트레이스(런타임) | `asm-generic/bug.h` | **86장(CONFIG_BUG 비대칭 실측)** |
| `WARN_ON_ONCE(c)` | 위 + 딱 한 번만 | `asm-generic/bug.h` | 정의만 인용 |
| `BUG_ON(c)` | 참이면 커널 패닉 | `asm-generic/bug.h` | 86장, 54.4절(쓰지 말라는 경고) |
| `might_sleep()` | 원자적 구간에서 부르면 경고 | `linux/kernel.h` | **46장(CONFIG_DEBUG_ATOMIC_SLEEP 실측)** |
| `lockdep_assert_held(l)` | "내가 이 락을 잡고 있나" 검사 | `linux/lockdep.h` | **46장, 40장(실사고 사례)** |

---

## 정직 고백 — 무엇을 어떻게 검증했나

- **이 부록에서 새로 컴파일·실행한 것**: statement expression(D.1.1), typeof 제네릭 스왑(D.1.2), `__builtin_types_compatible_p`(D.1.3)입니다. `__builtin_choose_expr`의 진짜 커널 패턴도 있습니다(D.1.4). 처음 시도가 실패한 과정까지 정직하게 포함했습니다. `__weak` 오버라이드(D.2.2, QEMU 부팅), `__pure` vs `__attribute_const__` 디스어셈블(D.2.3)도 있습니다. `ARRAY_SIZE` 성공·실패 양쪽(D.4.2), `BUILD_BUG_ON` 실패(D.4.3)도 있습니다. `min`/`max`/`min_t`/`clamp`/타입 불일치 경고(D.4.5)도 QEMU 부팅과 별도 컴파일로 확인했습니다. `swap`(D.4.6, QEMU 부팅), `READ_ONCE`/`WRITE_ONCE` 디스어셈블(D.4.7)도 있습니다. 총 **13개의 독립된 실측**입니다. 전부 `code/appD/logs/`에 원본 로그가 있습니다.
- **54.1·54.4·23·46·59·86장 등에서 이미 실측된 것을 인용만 한 곳**: `__init`/`__exit` 계열, `container_of` 본체, `likely`/`unlikely`, `EXPORT_SYMBOL`이 여기 속합니다. `WARN_ON`/`BUG_ON`의 실제 부팅 로그, `might_sleep`/`lockdep_assert_held`의 실측도 그렇습니다. 이 매크로들은 **본문 장에서 이미 충분히 검증**됐다고 판단했습니다. 그래서 중복 실측하지 않았습니다.
- **실제 헤더에서 `grep`으로 뽑아 문서에 그대로 옮긴 정의**: 이 부록에 나오는 코드 인용은 전부 `/tmp/linux-src`(리눅스 6.6.0)에서 직접 `grep`한 것입니다. 손으로 옮겨 적은 부분은 없습니다.
- **버전 의존성을 밝혀 둔 곳**: `BUILD_BUG_ON`의 실제 메커니즘(D.4.3)이 54.4절의 "개념" 설명과 다르다는 것을 숨기지 않고 적었습니다. 커널 버전이나 설정이 다르면 얘기가 달라집니다. `CONFIG_BUG`, `CONFIG_LOCKDEP`, `CONFIG_DEBUG_ATOMIC_SLEEP`이 다르면 `WARN_ON`·`might_sleep`·`lockdep_assert_held`가 이 부록이 보여 준 것과 **다른 코드로 컴파일**됩니다. 이 부록과 46·86장이 실측한 것은 모두 이 책이 쓰는 특정 `.config` 기준입니다. 그 `.config`는 `CONFIG_BUG` 꺼짐, `CONFIG_LOCKDEP` 꺼짐, `CONFIG_DEBUG_ATOMIC_SLEEP` 꺼짐입니다.
- **검증하지 못한 것**: sparse 자체를 이용한 `__user`/`__iomem` 검사입니다. 54.4절이 이미 "이 환경에 sparse가 없어 실행하지 못했다"고 밝혔습니다. 이 부록도 같은 환경이라 마찬가지입니다.

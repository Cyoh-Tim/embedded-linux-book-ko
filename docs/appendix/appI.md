---
title: "부록I 오픈소스 라이선스 원문 요약 (GPLv2·GPLv3·MIT·Apache 2.0)"
appendixLetter: "I"
prevTitle: "부록H BitBake·Yocto 메타데이터 변수 레퍼런스"
prevLink: "/appendix/appH"
nextTitle: "부록J JTAG 디버거 설정 예 (BDI-2000·OpenOCD)"
nextLink: "/appendix/appJ"
---
## 이 부록을 사용하는 법

이 책은 처음부터 끝까지 오픈소스 코드를 썼다. 리눅스 커널, BusyBox, U-Boot,
Yocto의 수백 개 레시피가 전부 어떤 라이선스 아래 있다. 3.6절은 GPL을
"카피레프트 정신을 담은 라이선스"라고 12살 눈높이로 소개했다. 59.4절은
커널 모듈 하나를 기준으로 GPL과 `EXPORT_SYMBOL_GPL`을 깊게 팠다. 104장은
Yocto가 이미지 전체의 라이선스를 SPDX·SBOM으로 어떻게 추적하는지 실측했다.
부록H는 그 추적에 쓰이는 BitBake 변수의 문법을 정리했다. `LICENSE`,
`LIC_FILES_CHKSUM`, `INCOMPATIBLE_LICENSE` 같은 변수들이다.

**이 부록은 그 셋과 다른 자리에 있다.** 지금까지는 라이선스를 "도구"나
"정책"으로 다뤘다. 이 부록은 그 라이선스들이 **실제로 무슨 문장으로 쓰여
있는지** 원문을 펼쳐 놓고 읽는다. 이 책에서 가장 많이 등장한 네 개——GPL-2.0,
GPL-3.0, MIT, Apache License 2.0——를 다룬다.

### 이 부록이 아닌 것

**이 부록은 법률 자문이 아니다.** 여기 있는 설명은 공학자를 위한 요약이다.
자기 회사·자기 제품이 지금 위험한 일을 하고 있는지, **스스로 눈치챌 수
있게** 돕는 수준이다. 실제로 제품을 출하하기 전에는 다르다. 특정 라이선스
조합이 법적으로 괜찮은지 판단하는 일은 **반드시 라이선스 전문 변호사와
상의**해야 한다. 이 부록의 설명이나 표를 근거로 실제 법적 결정을 내려서는
안 된다. 59.4절도 같은 취지로 이렇게 적었다.

> 이건 법률 상담이 아닙니다. **엔지니어가 알아야 할 만큼의 라이선스 지식**입니다.
> 실제 법적 판단은 변호사에게 맡기세요.

이 부록도 정확히 같은 입장이다.

또한 이 부록은 **라이선스 전문을 통째로 옮겨 싣지 않는다.** 그건 12살
눈높이 원칙에도 어긋난다. 원문 전체는 아래 실제 파일이나 spdx.org·gnu.org
같은 공식 사이트에서 언제든 그대로 읽을 수 있다. 대신 각 라이선스에서
**법적으로 의미가 가장 큰 문장만 정확히 그대로** 인용한다. 그 문장이
실무적으로 무슨 뜻인지는 한국어로 풀어 설명한다.

### 인용 원칙

이 부록의 모든 영어 인용문은 아래 네 개의 **실제 라이선스 원문 파일**에서
한 글자도 바꾸지 않고 그대로 가져왔다. 파라프레이즈(의역)한 문장을
따옴표로 묶어 인용문처럼 보이게 하지 않는다. 인용문은 `>` 기호로 구분해
본문과 명확히 나눴다.

| 라이선스 | 실제 원문 파일 | 비고 |
|---|---|---|
| MIT | `LICENSES/preferred/MIT`(이 책이 받은 실제 리눅스 커널 소스 트리, `/tmp/linux-src`) | 31줄, 커널이 "이대로 쓰라"고 인증한 판본 |
| Apache License 2.0 | `LICENSES/dual/Apache-2.0`(같은 트리) | 188줄, 9개 조항 |
| GPL-2.0 | `LICENSES/preferred/GPL-2.0`(같은 트리) | 300줄, 리눅스 커널 자체가 이 파일 그대로를 쓴다 |
| GPL-3.0 | `/usr/share/common-licenses/GPL-3`(이 책이 쓰는 리눅스 배포판이 기본으로 갖춘 사본) | 675줄, FSF 공식 문안과 동일 |

**GPL-2.0 원문은 이미 59.4절에서 일부 다뤘다.** 그때는 좁은 질문에만
답했다. "커널 모듈이 GPL 전용 심볼을 쓸 수 있는가"라는 질문이었다. 이
부록은 다르다. GPL-2.0 조문 전체를 놓고 다른 세 라이선스와 나란히
비교하는 자리다. 같은 문장을 두 번 그대로 베끼지는 않는다. 59.4절에서
이미 인용한 부분은 짧게 다시 언급하고 가리키는 쪽을 택했다.

---

## I.1 MIT 라이선스 — 가장 짧고 단순한 라이선스

### 왜 여기서 시작하나

MIT는 이 책에 등장한 라이선스 중 가장 짧다. 원문 전체가 31줄이다.
`helloworld` 레시피가 실제로 `LICENSE = "MIT"`를 썼다. 93장·96장·99장·
100장에서 반복해서 나온 그 실습용 레시피다. 짧은 만큼 다른 라이선스를
읽는 기초 체력이 된다.

### 원문 구조 — 딱 세 문단

MIT 라이선스는 본문이 **세 문단**뿐이다. ① 허가 문단, ② 조건 문단, ③ 면책
문단이다.

**① 허가 문단 — 뭘 해도 되는가**

> Permission is hereby granted, free of charge, to any person obtaining a
> copy of this software and associated documentation files (the "Software"),
> to deal in the Software without restriction, including without limitation
> the rights to use, copy, modify, merge, publish, distribute, sublicense,
> and/or sell copies of the Software, and to permit persons to whom the
> Software is furnished to do so, subject to the following conditions:

한국어로 풀면 이렇다. **"이 소프트웨어의 복사본을 받은 사람은 누구든,
공짜로, 이 소프트웨어를 제한 없이 다뤄도 좋다는 허가를 받는다."** 쓰기·
복사·수정·병합·출판·배포·재라이선스·판매 권리가 전부 포함된다.
`use, copy, modify, merge, publish, distribute, sublicense, and/or sell` ——
동사 여덟 개가 거의 모든 행위를 나열한다. **팔아도 된다**는 점이 특히
중요하다. MIT 코드를 가져다 자기 제품에 넣고 돈을 받고 팔아도 된다.

**② 조건 문단 — 유일한 의무**

> The above copyright notice and this permission notice shall be included in
> all copies or substantial portions of the Software.

**"위의 저작권 고지와 이 허가 고지는 이 소프트웨어의 모든 사본, 또는
상당한 부분의 사본에 포함되어야 한다."** MIT가 요구하는 것은 사실상 이
한 줄이 전부다. **원저작자 이름과 라이선스 문구를 지우지 마라.** 그뿐이다.
GPL과 다른 점이 여기 있다. "네가 수정한 코드도 MIT로 공개하라"는 요구는
**없다.** 소스를 비공개로 바꿔서 팔아도 된다. 저작권 고지만 남기면 된다.

**③ 면책 문단 — 책임지지 않는다**

> THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
> IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
> FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
> AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
> LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING
> FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER
> DEALINGS IN THE SOFTWARE.

**"소프트웨어는 '있는 그대로' 제공되며, 어떤 종류의 보증도 없다."**
상품성(merchantability, "팔 만한 품질"이라는 뜻의 법률 용어) 보증도
없다. 특정 목적에 맞다는 보증도, 특허를 침해하지 않는다는 보증도 없다.
**저자나 저작권자는 이 소프트웨어 때문에 생긴 어떤 손해에도 책임지지
않는다.** 전부 대문자로 쓰여 있는 데는 이유가 있다. 미국 계약법에서는
이런 면책 조항이 눈에 띄게 강조되어야 효력이 인정되는 경우가 많다.

### 실무 요약

| 질문 | 답 |
|---|---|
| 수정해서 팔아도 되나? | 된다 |
| 수정본 소스를 공개해야 하나? | 아니다. 의무 없음 |
| 꼭 지켜야 할 것은? | 저작권 고지·허가 문구 유지 |
| 버그가 나면 원저작자에게 책임을 물을 수 있나? | 없다. 명시적으로 면책됨 |

**59.4절에서 이미 짚었듯,** MIT는 GPL과 "한 방향으로만" 양립한다. MIT
코드를 GPL 프로젝트에 가져다 쓰는 것은 문제없다. 거꾸로는 안 된다. 그
이야기는 GPL-2.0 절(I.3)에서 다시 정리한다.

---

## I.2 Apache License 2.0 — MIT에 특허 조항을 더하면

### 왜 배우나

104.1절은 Apache-2.0을 이렇게 요약했다. "MIT·BSD와 비슷하지만 특허
실시권을 명시적으로 부여하고, 특허 소송을 걸면 그 권리를 잃는 조항이
있다." 이 절에서는 그 근거가 되는 실제 조문을 직접 읽는다. 100장의
`python3-toposort_1.10.bb` 레시피가 실제로 `LICENSE = "Apache-2.0"`을 썼다.

### 원문 구조 — 9개 조항

Apache-2.0은 MIT보다 훨씬 길다(188줄, 9개 조항). 조항 1은 용어 정의,
2~3조는 권리 부여, 4조는 재배포 조건, 5~9조는 기여·상표·면책 규정이다.

**1조 — 정의: "파생 저작물"의 범위를 스스로 좁혀 둔다**

> "Derivative Works" shall mean any work, whether in Source or Object form,
> that is based on (or derived from) the Work and for which the editorial
> revisions, annotations, elaborations, or other modifications represent, as
> a whole, an original work of authorship. For the purposes of this License,
> Derivative Works shall not include works that remain separable from, or
> merely link (or bind by name) to the interfaces of, the Work and Derivative
> Works thereof.

**"단순히 분리되어 있거나, 이름으로 인터페이스를 호출(링크)만 하는
저작물은 파생 저작물에 포함되지 않는다."** Apache-2.0은 이 문장으로
"파생 저작물"의 경계를 스스로 명확히 그어 둔다. 이 점이 GPL과 다르다.
GPL은 "무엇이 파생 저작물인가"를 명시적으로 정의하지 않는다. 대신 법원의
판단에 맡긴다(I.3절에서 다시 다룬다).

**2조 — 저작권 사용권 부여**

> Subject to the terms and conditions of this License, each Contributor
> hereby grants to You a perpetual, worldwide, non-exclusive, no-charge,
> royalty-free, irrevocable copyright license to reproduce, prepare
> Derivative Works of, publicly display, publicly perform, sublicense, and
> distribute the Work and such Derivative Works in Source or Object form.

기본 골격은 MIT와 비슷하다. **"영구적이고, 전 세계 어디서나, 배타적이지
않고, 무료이고, 취소할 수 없는"** 저작권 사용권을 준다.

**3조 — 특허 사용권 부여 (Apache-2.0의 가장 큰 특징)**

이 조항이 Apache-2.0을 MIT·BSD와 실질적으로 갈라놓는다.

> Subject to the terms and conditions of this License, each Contributor
> hereby grants to You a perpetual, worldwide, non-exclusive, no-charge,
> royalty-free, irrevocable (except as stated in this section) patent
> license to make, have made, use, offer to sell, sell, import, and
> otherwise transfer the Work, where such license applies only to those
> patent claims licensable by such Contributor that are necessarily
> infringed by their Contribution(s) alone or by combination of their
> Contribution(s) with the Work to which such Contribution(s) was submitted.

**"각 기여자는 자신이 기여한 부분에 필연적으로 걸리는 특허에 대해, 당신이
이 소프트웨어를 만들고·쓰고·팔고·수입할 수 있는 특허 실시권을 준다."**
MIT는 저작권에 대해서만 말한다. 특허는 아예 언급하지 않는다.
Apache-2.0은 다르다. 코드를 준 사람이 **"나중에 이 코드에 걸린 내
특허로 너를 고소하지 않겠다"**는 약속까지 문서에 박아 둔다. 회사가 큰
오픈소스 프로젝트를 고를 때 Apache-2.0을 선호하는 큰 이유 중 하나다.

**바로 다음 문장이 "특허 보복(patent retaliation)" 조항이다.**

> If You institute patent litigation against any entity (including a
> cross-claim or counterclaim in a lawsuit) alleging that the Work or a
> Contribution incorporated within the Work constitutes direct or
> contributory patent infringement, then any patent licenses granted to
> You under this License for that Work shall terminate as of the date
> such litigation is filed.

**"당신이 이 소프트웨어를 근거로 누군가에게 특허 소송을 걸면, 이
라이선스로 당신이 받은 특허 실시권은 소송을 건 그날 자동으로 종료된다."**
"이 코드로 특허 소송을 걸면, 너에게 준 특허 방어권도 사라진다"는 상호
보복 장치인 셈이다. 이 조항 때문에 커널의 `LICENSES/dual/Apache-2.0`
파일 자체가 이런 경고를 앞머리에 달아 두었다.

> Usage-Guide:
>   Do NOT use. The Apache-2.0 is not GPL2 compatible. It may only be used
>   for dual-licensed files where the other license is GPL2 compatible.
>   If you end up using this it MUST be used together with a GPL2 compatible
>   license using "OR".

**"쓰지 마라. Apache-2.0은 GPL2와 호환되지 않는다."** 왜 호환되지
않는지는 I.3절에서 GPL 7조를 읽을 때 정확히 설명한다.

**4조 — 재배포 조건**

MIT의 "저작권 고지만 남겨라"보다 요구 사항이 많다.

> a. You must give any other recipients of the Work or Derivative Works a
>    copy of this License; and
>
> b. You must cause any modified files to carry prominent notices stating
>    that You changed the files; and
>
> c. You must retain, in the Source form of any Derivative Works that You
>    distribute, all copyright, patent, trademark, and attribution notices
>    from the Source form of the Work, excluding those notices that do not
>    pertain to any part of the Derivative Works; and

**b항이 특히 실무적이다.** 파일을 고쳤으면 **"내가 이 파일을 고쳤다"**는
표시를 눈에 띄게 남겨야 한다. GPL 2조 a항("수정한 파일에 눈에 띄는 안내문을
붙여라")과 취지가 거의 같다. 어느 라이선스든 "남의 코드인 척, 내가 고친
사실을 숨기지 마라"는 요구는 공통이다.

**6조 — 상표권은 별개**

> This License does not grant permission to use the trade names,
> trademarks, service marks, or product names of the Licensor, except
> as required for reasonable and customary use in describing the origin
> of the Work and reproducing the content of the NOTICE file.

**"이 라이선스는 원저작자의 상표·제품명을 쓸 권리를 주지 않는다."** MIT나
GPL-2.0에는 이런 조항 자체가 없다. Apache-2.0은 선을 분명히 긋는다.
"코드는 자유롭게 써도 된다. 하지만 그 프로젝트 이름이나 로고를 내 제품
마케팅에 함부로 쓰지는 마라"는 뜻이다.

**7조 — 면책 조항**

> Licensor provides the Work (and each Contributor provides its
> Contributions) on an "AS IS" BASIS, WITHOUT WARRANTIES OR CONDITIONS
> OF ANY KIND, either express or implied, including, without limitation,
> any warranties or conditions of TITLE, NON-INFRINGEMENT,
> MERCHANTABILITY, or FITNESS FOR A PARTICULAR PURPOSE.

MIT의 면책 문단과 사실상 같은 내용을, 더 격식을 갖춘 조문 형태로 담았다.

### 실무 요약

| 질문 | 답 |
|---|---|
| MIT와 무엇이 다른가? | 명시적 특허 실시권 부여 + 특허 소송 시 자동 라이선스 종료 |
| 수정한 파일에 표시해야 하나? | 그렇다(4조 b항). MIT는 요구하지 않음 |
| 상표를 써도 되나? | 안 된다(6조) |
| GPL-2.0과 함께 배포해도 되나? | 단독으로는 안 됨. GPLv2와는 비양립(자세한 이유는 I.3절) |

---

## I.3 GPL-2.0 — 커널이 쓰는 바로 그 라이선스

### 왜 다시 보나

**59.4절이 이미 GPL-2.0을 깊게 다뤘다.** 커널의 `COPYING` 파일 전문을
그때 이미 원문 그대로 인용했다. 리누스가 직접 쓴 `Linux-syscall-note`
예외 문구도 마찬가지다. 이 절은 그 내용을 되풀이하지 않는다. 대신
**GPL-2.0 조문 자체를 MIT·Apache와 나란히 놓고 비교**하는 데 집중한다.
"카피레프트가 정확히 어느 문장에서 나오는가"를 조문으로 짚어 본다.

### 커널의 라이선스, 한 줄로 다시 확인

59.4절에서 확인했듯 리눅스 커널의 `COPYING` 파일 첫 줄은 이렇다.

> SPDX-License-Identifier: GPL-2.0 WITH Linux-syscall-note

그리고 리누스가 직접 쓴 예외 문구도 이미 59.4절에서 전문을 인용했다.

> NOTE! This copyright does *not* cover user programs that use kernel
> services by normal system calls - this is merely considered normal use
> of the kernel, and does *not* fall under the heading of "derived work".
>
> Also note that the GPL below is copyrighted by the Free Software
> Foundation, but the instance of code that it refers to (the Linux
> kernel) is copyrighted by me and others who actually wrote it.
>
> Also note that the only valid version of the GPL as far as the kernel
> is concerned is _this_ particular version of the license (ie v2, not
> v2.2 or v3.x or whatever), unless explicitly otherwise stated.
>
>             Linus Torvalds

이 문단의 뜻은 59.4절에서 이미 자세히 풀었다. "시스템 콜로 커널을 쓰는
유저 프로그램은 파생 저작물이 아니다"는 뜻이다. 이 부록에서는 **완결성을
위해 한 번만 다시 실었다.** 아래부터는 GPL-2.0 본문 조문 자체로 넘어간다.

### 원문 구조 — 전문(Preamble) + 12개 조항

GPL-2.0 원문은 300줄이다. 앞부분은 "왜 이런 라이선스를 만들었는가"를
설명하는 전문(preamble)이고, 그 뒤에 조문 0조부터 12조까지가 이어진다.

**전문 — GPL이 지키려는 것**

> When we speak of free software, we are referring to freedom, not
> price.  Our General Public Licenses are designed to make sure that you
> have the freedom to distribute copies of free software (and charge for
> this service if you wish), that you receive source code or can get it
> if you want it, that you can change the software or use pieces of it
> in new free programs; and that you know you can do these things.

**"free software를 말할 때, 우리는 가격이 아니라 자유를 말하는 것이다."**
GPL은 "공짜"를 강제하는 라이선스가 아니다. 실제로 GPL 코드를 팔아서 돈을
받아도 된다. GPL이 지키려는 것은 **"소스를 받을 자유, 고칠 자유, 다시
나눠 줄 자유"**다.

**1조 — 원본 그대로 복사·배포할 때**

> You may copy and distribute verbatim copies of the Program's source code
> as you receive it, in any medium, provided that you conspicuously and
> appropriately publish on each copy an appropriate copyright notice and
> disclaimer of warranty; keep intact all the notices that refer to this
> License and to the absence of any warranty; and give any other recipients
> of the Program a copy of this License along with the Program.

받은 그대로 복사해서 남에게 줄 때는 조건이 단순하다. **저작권 고지·무보증
고지를 그대로 두고, 라이선스 사본도 같이 줘라.** 여기까지는 MIT와 크게
다르지 않다.

**2조 — 수정할 때가 진짜 핵심이다**

카피레프트의 실체가 이 조문에 있다. 세 조건 중 b항이 가장 중요하다.

> a) You must cause the modified files to carry prominent notices
> stating that you changed the files and the date of any change.
>
> b) You must cause any work that you distribute or publish, that in
> whole or in part contains or is derived from the Program or any
> part thereof, to be licensed as a whole at no charge to all third
> parties under the terms of this License.

**"이 프로그램의 전부 또는 일부를 담고 있거나 그로부터 파생된 저작물을
배포하거나 출판한다면, 그 저작물 전체를 이 라이선스(GPL) 조건 아래 모든
제3자에게 무상으로 라이선스해야 한다."** 이 문장이 바로 "카피레프트"다.
59.4절의 텃밭 비유에서 **"씨앗도 함께 줘야 한다"**는 규약이 정확히 이
조문이다. **"whole"**(전체로서)이라는 단어에 주목해야 한다. GPL 코드
일부만 가져다 썼어도 **결과물 전체**가 GPL 조건 아래 놓인다는 뜻이다.

**3조 — 실행 파일로 배포할 때는 소스도 줘야 한다**

임베디드 개발자에게 가장 실무적인 조문이다. 셋 중 하나를 골라야 한다.

> a) Accompany it with the complete corresponding machine-readable
> source code, which must be distributed under the terms of Sections
> 1 and 2 above on a medium customarily used for software interchange; or,
>
> b) Accompany it with a written offer, valid for at least three
> years, to give any third party, for a charge no more than your
> cost of physically performing source distribution, a complete
> machine-readable copy of the corresponding source code, [...]

**정리하면 세 가지 중 하나다.** ① 바이너리와 함께 소스를 직접 줘라. ②
"소스가 필요하면 요청하라"는 서면 제안을 최소 3년간 유효하게 동봉하라.
③(비영리 배포에 한해) 그 서면 제안을 받은 정보를 그대로 전달하라. 실무에서
셋 중 가장 흔한 선택은 ①이다. 임베디드 제품을 출하할 때 소스 아카이브를
함께 배포하거나, 웹사이트에 올려 두고 접근 경로를 알려 주는 방식이다.
104.4절이 실측한 `INHERIT += "archiver"`가 바로 이 의무를 이행하려고
Yocto가 제공하는 실제 도구다.

**"완전한 소스"의 정의도 이 조문 바로 아래에 있다.**

> The source code for a work means the preferred form of the work for
> making modifications to it.  For an executable work, complete source
> code means all the source code for all modules it contains, plus any
> associated interface definition files, plus the scripts used to
> control compilation and installation of the executable.

**"소스 코드란 그 저작물을 수정하는 데 가장 알맞은 형태를 말한다."**
그냥 `.c` 파일만이 아니다. **빌드 스크립트, 설치 스크립트까지 포함**한다.
Yocto가 `do_deploy_archives`로 레시피의 `SRC_URI`와 패치까지 통째로
아카이브하는 이유가 이 정의 때문이다.

**7조 — "다른 제약을 덧붙이지 마라"**

이 조문이 앞서 I.2절에서 "왜 Apache-2.0이 GPLv2와 비양립인가"라는
질문의 답이다.

> If, as a consequence of a court judgment or allegation of patent
> infringement or for any other reason (not limited to patent issues),
> conditions are imposed on you [...] that contradict the conditions of
> this License, they do not excuse you from the conditions of this
> License. [...] then as a consequence you may not distribute the
> Program at all.

**"이 라이선스의 조건과 모순되는 조건이 부과된다면, 그 조건 때문에 이
라이선스를 지키지 않아도 되는 것은 아니다. 두 조건을 동시에 만족시킬
수 없다면, 아예 배포하지 마라."** FSF는 Apache-2.0의 특허 보복 조항
("소송 걸면 라이선스 종료")을 **GPL이 요구하지 않는 추가 제약**으로
해석한다. GPL 코드와 Apache-2.0 코드를 합쳐서 배포하면 양쪽 조건을
동시에 만족시킬 방법이 없다는 것이다. 그래서 커널이 `Apache-2.0`을
`LICENSES/dual/`(반드시 `OR GPL-2.0`으로만 쓰라는 등급)에 넣어 둔 것이다.
(GPLv3는 이 문제를 다르게 다룬다. I.4절에서 설명한다.)

**11~12조 — 무보증**

> BECAUSE THE PROGRAM IS LICENSED FREE OF CHARGE, THERE IS NO WARRANTY
> FOR THE PROGRAM, TO THE EXTENT PERMITTED BY APPLICABLE LAW.  EXCEPT WHEN
> OTHERWISE STATED IN WRITING THE COPYRIGHT HOLDERS AND/OR OTHER PARTIES
> PROVIDE THE PROGRAM "AS IS" WITHOUT WARRANTY OF ANY KIND [...]

MIT·Apache와 취지가 같다. **"공짜로 라이선스되는 프로그램이므로 보증이
없다."** 다만 GPL은 "공짜이기 때문에"라는 이유를 명시적으로 문장에
넣었다는 점이 특이하다.

### GPL-2.0이 요구하는 것, 조문 번호로 다시 정리

| 요구 사항 | 조문 | 핵심 문구 |
|---|---|---|
| 저작권·무보증 고지 유지 | 1조 | "keep intact all the notices" |
| 수정 파일에 변경 표시 | 2조 a항 | "carry prominent notices" |
| 파생 저작물 전체를 GPL로 | 2조 b항 | "licensed as a whole ... under the terms of this License" |
| 배포 시 대응 소스 제공 | 3조 | "complete corresponding machine-readable source code" |
| 추가 제약 금지 | 7조 | "conditions ... that contradict the conditions of this License" |
| 무보증 | 11~12조 | "AS IS" ... "NO WARRANTY" |

---

## I.4 GPL-3.0 — GPLv2와 무엇이 다른가

### 왜 비교로 다루나

GPL-3.0은 GPL-2.0의 조문을 대부분 물려받았다. 1조부터 다시 옮겨 적으면
I.3절과 절반이 겹친다. 그래서 이 절은 **GPLv2에는 없고 GPLv3에만 있는
것**에 집중한다. 104.3절의 실습이 이미 그 배경을 짚었다.
`INCOMPATIBLE_LICENSE`에 GPL-3.0을 올리는 회사가 실제로 많다. 이 책이
빌드한 실제 이미지에도 `tar` 패키지 하나가 `GPL-3.0-only`로 섞여 있었다.

> `INCOMPATIBLE_LICENSE`에 GPL-3.0을 올리는 회사가 실제로 많다. GPL-3.0은
> GPL-2.0과 다르다. 특허 조항과 티보화(tivoization, 하드웨어 잠금으로 사용자가
> 수정본을 못 올리게 막는 행위) 방지 조항이 있다.

104장은 여기서 **왜** 다른지까지는 파고들지 않았다. 이 절이 그 "왜"를
원문으로 답한다. 참고로 커널은 GPL-3.0을 쓰지 않는다. 59.4절에서 이미
확인했듯 커널의 SPDX 식별자는 `GPL-2.0`이지 `GPL-2.0+`조차 아니다. 리누스가
GPLv3의 일부 조항, 특히 아래에서 다룰 안티티보화 조항에 반대했기 때문이다.

### 차이 ① — 안티티보화(anti-Tivoization) 조항

**"티보화(Tivoization)"**란 어떤 관행을 가리키는 말이다. 하드웨어
제조사가 GPL 소스는 공개한다. 하지만 정작 그 기기에는 수정한
소프트웨어를 설치하지 못하게 암호 서명 등으로 막아 버린다. 이름은 이런
방식을 쓴 회사 TiVo에서 왔다. "소스는 줬으니 GPL 조건은 지켰다"고
주장하지만, 실제로는 사용자가 그 소스로 아무것도 할 수 없다. GPLv3의
전문이 이 문제를 정면으로 언급한다.

> Some devices are designed to deny users access to install or run
> modified versions of the software inside them, although the manufacturer
> can do so.  This is fundamentally incompatible with the aim of
> protecting users' freedom to change the software.  The systematic
> pattern of such abuse occurs in the area of products for individuals to
> use, which is precisely where it is most unacceptable.  Therefore, we
> have designed this version of the GPL to prohibit the practice for those
> products.

**"일부 기기는, 제조사 자신은 할 수 있으면서도, 사용자가 그 안의
소프트웨어 수정판을 설치하거나 실행하는 것을 막도록 설계되어 있다. 이는
소프트웨어를 바꿀 사용자의 자유를 지키려는 목적과 근본적으로 어긋난다.
그래서 우리는 이 버전의 GPL이 그런 관행을 막도록 설계했다."** 이 선언이
실제 조문으로 구현된 곳이 6조의 **"Installation Information"**(설치
정보) 요구다.

> If you convey an object code work under this section in, or with, or
> specifically for use in, a User Product, and the conveying occurs as
> part of a transaction in which the right of possession and use of the
> User Product is transferred to the recipient in perpetuity or for a
> fixed term [...] the Corresponding Source conveyed under this section
> must be accompanied by the Installation Information.  But this
> requirement does not apply if neither you nor any third party retains
> the ability to install modified object code on the User Product
> (for example, the work has been installed in ROM).

**"일반 소비자용 제품(User Product)에 오브젝트 코드를 실어 배포한다면,
소스뿐 아니라 '설치 정보'까지 함께 줘야 한다."** 즉 소스만 던져 주는
걸로는 부족하다. **수정한 버전을 실제로 그 기기에 설치할 수 있는 키·절차까지
줘야 한다.** 다만 예외도 있다. 애초에 제조사도 그 기기에 수정판을 설치할
방법이 없다면(예: ROM에 구운 경우) 이 요구는 적용되지 않는다. 하드웨어
잠금(시큐어 부트 등)을 쓰는 임베디드 회사가 GPL-3.0을 부담스러워하는
이유가 바로 이 조문이다.

### 차이 ② — 명시적 특허 조항

GPLv2 7조는 특허를 "간접적으로만" 다뤘다(소송 때문에 조건이 모순되면
아예 배포하지 말라는 식). GPLv3는 Apache-2.0처럼 **11조 전체를 특허에
할애**한다.

> Each contributor grants you a non-exclusive, worldwide, royalty-free
> patent license under the contributor's essential patent claims, to
> make, use, sell, offer for sale, import and otherwise run, modify and
> propagate the contents of its contributor version.

**"각 기여자는 당신에게, 자신의 핵심 특허 청구항에 대해 비배타적·전
세계적·무상의 특허 실시권을 준다."** Apache 3조와 매우 비슷한 구조다.
그리고 10조 끝부분에 Apache의 "특허 보복" 조항과 비슷한 취지의 문장이
있다.

> You may not impose any further restrictions on the exercise of the
> rights granted or affirmed under this License.  For example, you may
> not impose a license fee, royalty, or other charge for exercise of
> rights granted under this License, and you may not initiate litigation
> (including a cross-claim or counterclaim in a lawsuit) alleging that
> any patent claim is infringed by making, using, selling, offering for
> sale, or importing the Program or any portion of it.

**"이 라이선스가 부여한 권리 행사를 이유로 특허 소송을 제기해서는 안
된다."** Apache-2.0처럼 "소송을 걸면 라이선스가 자동 종료된다"는 형태는
아니다. 대신 **"애초에 이 코드를 근거로 한 특허 소송 자체를 금지한다"**는
더 강한 형태로 특허 평화를 요구한다. 이 명시적 특허 조항이 생기면서
GPLv3는 오히려 Apache-2.0과 **양립 가능**해졌다. 앞서 I.3절에서
GPLv2·Apache-2.0이 비양립이라고 설명한 것과 대조된다. 이것이 다음
차이로 이어진다.

### 차이 ③ — 다른 라이선스와의 호환성을 명시적으로 다룬다

GPLv2에는 "다른 라이선스와 어떻게 섞을 수 있는가"를 규정하는 조문이
따로 없었다. GPLv3는 7조("Additional Terms")와 13조를 새로 만들어 이
문제를 정면으로 다룬다. 13조는 AGPL(네트워크로 서비스하는 경우까지
카피레프트를 확장한 GPL 계열 라이선스)과의 결합을 명시적으로 허용한다.

> Notwithstanding any other provision of this License, you have
> permission to link or combine any covered work with a work licensed
> under version 3 of the GNU Affero General Public License into a single
> combined work, and to convey the resulting work.

GPLv2에는 이런 "다른 라이선스와 결합을 허용한다"는 조문 자체가 없었다.
이 때문에 실무에서는 **"GPLv2는 GPLv3보다 오히려 더 엄격하게 막힌
라이선스"**로 취급되는 경우가 많다. 104장이 실측했듯, 회사가 오히려
`INCOMPATIBLE_LICENSE`에 GPL-3.0을 올리는 경우가 실제로 많다. 이유는
GPLv3가 약해서가 아니다. 안티티보화·특허 조항이 새로 생긴 그 유연함
때문이다. 오히려 자유를 지키는 조문이 더 늘어난 쪽에 가깝다.

### GPLv2 → GPLv3, 무엇이 달라졌는가 표

| 항목 | GPL-2.0 | GPL-3.0 |
|---|---|---|
| 특허 조항 | 간접적(7조, "조건이 모순되면 배포 금지") | 명시적 특허 실시권 부여 + 소송 금지(11조·10조) |
| 안티티보화 | 없음 | 있음(6조 "Installation Information") |
| 다른 라이선스와의 결합 규정 | 없음 | 7조(추가 조건), 13조(AGPL 결합 허용) |
| "or any later version" 처리 | 14조에서 채택 방식만 규정 | 동일한 구조를 유지하되 위임 대리인(proxy) 조항 추가 |
| 리눅스 커널의 채택 여부 | 채택(`GPL-2.0 WITH Linux-syscall-note`) | 미채택 |

---

## I.5 네 라이선스 비교표

앞서 다룬 내용을 한 장으로 모았다. **"저작권 고지"**는 원저작자 이름과
라이선스 문구를 남겨야 하는지를 뜻한다. **"소스 공개 의무"**는 수정본을
배포할 때 소스를 공개해야 하는지를 뜻한다. **"카피레프트"**는 그 의무가
결과물 전체로 전염되는지를 뜻한다.

| 항목 | MIT | Apache-2.0 | GPL-2.0 | GPL-3.0 |
|---|---|---|---|---|
| 저작권 고지 유지 | 필수 | 필수(+ 상표·특허 고지도) | 필수 | 필수 |
| 수정 파일 변경 표시 | 요구 없음 | 필수(4조 b항) | 필수(2조 a항) | 필수(5조 a항) |
| 소스 공개 의무 | 없음 | 없음 | 배포 시 전체 소스 공개(3조) | 배포 시 전체 소스 + 설치 정보(6조) |
| 카피레프트(전염성) | 없음 | 없음 | 강함. 결과물 전체가 GPL(2조 b항) | 강함 + 안티티보화(6조) |
| 특허 조항 | 없음 | 명시적 부여 + 소송 시 종료(3조) | 명시 조항 없음(7조로 간접 방어) | 명시적 부여 + 소송 금지(11조·10조) |
| 상표권 제한 | 없음 | 있음. 상표 사용 불허(6조) | 없음 | 없음(단 7조 e항으로 추가 가능) |
| 무보증·면책 | 있음("AS IS") | 있음(7조) | 있음(11~12조) | 있음(15~16조) |
| GPL-2.0과의 관계 | 한 방향 양립(MIT→GPL 가능) | 비양립(FSF 해석 기준) | — | 대부분 양립(11조 신설로 개선) |

**이 표는 요약일 뿐이다.** 실제 판단은 코드를 어떻게 결합했는지, 정적
링크인지 동적 링크인지, 배포인지 단순 사용인지에 따라 달라진다. 그런
세부 판단이야말로 변호사가 필요한 지점이다.

---

## I.6 이 라이선스, 실제로 우리 책 코드 어디에 있었나

이 책 1~107장과 부록A~H가 실제로 빌드하고 다룬 코드 중, 이 부록이 다룬
네 라이선스가 **실제로** 어디에 있었는지 정리한다. 전부 이미 앞선 장에서
실측이 끝난 사실만 골랐다. 이 부록에서 새로 추측하거나 검증 없이 단정한
내용은 없다.

| 라이선스 | 실제로 확인된 곳 | 근거 |
|---|---|---|
| **GPL-2.0 WITH Linux-syscall-note** | 리눅스 커널 자체(`COPYING` 파일) | 59.4절에서 전문 인용, I.3절에서 재확인 |
| **GPL-2.0-only** | BusyBox(`LICENSE` 파일 첫머리) | `/tmp/busybox-1.36.1/LICENSE`: *"BusyBox is distributed under version 2 of the General Public License... Version 2 is the only version of this license which this version of BusyBox... may be distributed under."* |
| **GPL-2.0-only** | 101장에서 만든 `linux-custom_6.18.bb` 레시피 | 부록H, `LICENSE = "GPL-2.0-only"` |
| **GPL-3.0-only** | 실제 빌드한 `core-image-minimal-qemuarm64` 이미지의 `tar` 패키지 | 104.1절 `license.manifest` 실측, 32개 패키지 중 1개 |
| **MIT** | `helloworld_1.0.bb` 레시피 | 93·96·99·100장에서 반복 사용, `LICENSE = "MIT"` |
| **MIT** | 실제 이미지의 `util-linux-libblkid` 패키지(다중 라이선스 중 하나) | 104.1절 실측: `LGPL-2.1-or-later & BSD-2-Clause & BSD-3-Clause & MIT` |
| **Apache-2.0** | `python3-toposort_1.10.bb` 레시피(PyPI 실제 패키지) | 100.4절, `LICENSE = "Apache-2.0"`, 실제 md5 체크섬 포함 |
| **Apache-2.0** | 실제 이미지에 2개 패키지 포함 | 104.1절 `license.manifest` 실측(패키지 이름까지는 104장 본문에 나오지 않는다) |

**한 가지는 정직하게 밝혀 둔다.** 104.1절의 실측 표에는 `Apache-2.0`이
"2개"라고만 세어져 있다. 그 두 패키지가 정확히 무엇인지는 104장 본문에
이름까지 나오지 않는다. 그래서 이 부록도 "패키지 이름까지"는 단정하지
않는다. 세어진 개수만 사실로 인용했다.

---

## I.7 확인하지 못한 것

**정직하게 밝혀 둔다.** 이 부록은 다음을 다루지 않는다.

- **LGPL 원문.** 104.1절이 "약한 카피레프트"로 요약했고, 104.2절이 정적/동적
  링킹과 관련한 실무를 다뤘다. 하지만 LGPL 원문 자체를 인용하며 조문
  단위로 뜯어보지는 않았다. LGPL 원문은 GPL과 별도의 문서이며, 필요하면
  gnu.org의 공식 사본을 직접 확인해야 한다.
- **BSD 계열(2-Clause·3-Clause·0BSD) 원문.** 104.1절이 표로 요약했을 뿐,
  이 부록에서 조문을 인용하지는 않았다.
- **MPL·CDDL 같은 커널의 `LICENSES/dual/` 안의 다른 라이선스들.** 59.4절이
  MPL-1.1의 커널 자체 경고 문구("Do NOT use...")를 이미 인용했다. 그
  이상은 다루지 않는다.
- **라이선스 양립성(compatibility) 매트릭스 전체.** 59.4절이 MIT·GPL의
  단방향 양립을 다뤘다. 이 부록은 GPL과 Apache/GPLv3의 관계까지만
  다뤘다. 수십 개 라이선스 조합 전체를 표로 만들지는 않았다. FSF의 공식
  "License Compatibility and Relicensing" 문서나 SPDX 라이선스 목록이
  더 정확하고 최신인 출처다.
- **판례(케이스로).** "무엇이 파생 저작물인가"는 여러 나라에서 아직도
  법정에서 다투는 문제다. 59.4절 텃밭 비유가 짚었듯, 이 경계는 문서로
  100% 확정되지 않는다.

---

## 다시 한번 — 이 부록은 법률 자문이 아니다

이 부록에서 인용한 문장들은 전부 실제 라이선스 원문에서 한 글자도 바꾸지
않고 그대로 가져왔다. 하지만 **어떤 문장을 골라 인용했는지, 어떻게 풀어
설명했는지는 이 책의 판단**이다. 실제 제품을 출하하기 전에는 다음을
반드시 하기를 권한다.

1. 104장에서 배운 대로 `license.manifest`·SPDX 문서로 **실제로 어떤
   라이선스가 몇 개나 섞였는지** 먼저 센다.
2. `INCOMPATIBLE_LICENSE`로 회사 정책과 충돌하는 라이선스가 있는지
   미리 걸러 본다(104.3절 실습).
3. 그 결과를 가지고 **라이선스 전문 변호사와 상의**한다. 이 부록도,
   104장도, 부록H도 그 상담을 대신하지 않는다.

59.4절의 문장을 마지막으로 한 번 더 빌린다.

> 이건 법률 상담이 아닙니다. **엔지니어가 알아야 할 만큼의 라이선스 지식**입니다.
> 실제 법적 판단은 변호사에게 맡기세요.

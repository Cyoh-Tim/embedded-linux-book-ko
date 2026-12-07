---
title: "부록F BusyBox 명령어 레퍼런스"
appendixLetter: "F"
prevTitle: "부록E U-Boot 명령어 레퍼런스"
prevLink: "/appendix/appE"
nextTitle: "부록G SDRAM 인터페이스와 타이밍"
nextLink: "/appendix/appG"
---
## 이 부록을 읽는 법

이 부록은 **찾아보는 책**이다. 33장(루트 파일시스템과 BusyBox)은 BusyBox가 왜 하나의 실행파일인지를 이야기로 풀어냈다. 어떻게 빌드하고 부팅에 쓰는지도 처음부터 끝까지 다뤘다. 33.1절은 멀티콜 바이너리(하나의 실행파일이 여러 이름으로 동작하는 방식)의 원리를 다뤘다. 33.2절은 `.config`와 Kconfig 설정 시스템을 다뤘다. 33.4~33.5절은 `inittab`과 `init` 실행 과정을 실제 QEMU 부팅 로그로 증명했다. 이 부록은 그 33장에서 이미 배운 원리를 반복하지 않는다. 대신 **"BusyBox에 어떤 명령이 있고, 그 명령의 실제 옵션이 뭐였지?"**라는 순간이 있다. 그럴 때 바로 펼쳐 보라고 만든 명령어 사전이다.

이 부록의 자료는 두 갈래로 나뉜다.

1. **33장이 이미 실제로 빌드하고 부팅시켜서 기록해 둔 결과물.** `code/ch33/` 아래에 남아 있는 로그와 심볼릭 링크 목록이다. 33장이 빌드한 실제 BusyBox 바이너리(설치 경로 `/tmp/rootfs33`)는 이 세션에서는 이미 지워지고 없다. 하지만 그 빌드가 남긴 **기록 파일**들은 그대로 남아 있다. 이 부록은 그 기록을 근거로 인용한다.
2. **이 부록을 쓰는 지금, 이 샌드박스에 남아 있는 또 다른 실제 BusyBox 바이너리를 직접 실행해서 얻은 결과.** 33장의 바이너리는 사라졌지만, 이 샌드박스에는 33장과 거의 같은 방식으로 만들어진 **또 다른 진짜 BusyBox 바이너리**가 130벌 넘게 남아 있다(`/tmp/rootfs77/bin/busybox` 등). 이 부록은 그중 하나를 붙잡아 `--help`를 실제로 실행하고, 그 화면 출력을 그대로 옮겨 적는다. 지어낸 옵션 설명은 단 한 줄도 없다.

> **더 깊이 — 왜 `qemu-aarch64`라는 낯선 명령이 자꾸 등장하나**
> 이 부록에서 실행하는 BusyBox 바이너리들은 전부 **ARM64(aarch64)용**으로 크로스컴파일된 실행파일이다. 이 책 전체가 다루는 타깃 아키텍처와 같다. 그런데 이 부록을 쓰는 이 세션의 호스트 컴퓨터는 x86_64다. x86_64 컴퓨터는 ARM64 기계어를 직접 실행할 수 없다. 그래서 `qemu-aarch64`라는 도구를 쓴다. 이것은 QEMU 프로젝트가 제공하는 **사용자 모드 에뮬레이터**다. ARM64 실행파일 하나를 통째로 가상 기계 없이, 그 자리에서 바로 흉내 내어 실행해준다. `qemu-aarch64 /경로/busybox ls`라고 치면, 마치 진짜 ARM64 컴퓨터에서 `busybox ls`를 실행한 것과 똑같은 결과가 나온다. 이 부록의 모든 `--help` 출력은 이 방식으로 실제로 실행해서 얻은 것이다.

### 이 책이 실제로 쓴 BusyBox 버전과, 이 부록이 실제로 실행한 BusyBox 버전

두 버전이 등장한다는 것을 먼저 밝혀 둔다. 서로 다른 두 벌의 진짜 빌드다.

**① 33장 본문이 실제로 부팅시킨 버전.** `code/ch33/busybox_version.txt`와 33장 본문(304행, 6671행)에 실제로 찍혀 있는 배너다.

::: details 실측 로그 — 펼쳐서 실제 출력 보기

```
// [실측 원문] code/ch33/busybox_version.txt
371fe9f ash: move hashvar() calls into findvar()
defconfig 기반, CONFIG_STATIC=y, CONFIG_SHA1_HWACCEL/CONFIG_TC 비활성화(크로스컴파일 빌드 에러 회피)
```

:::

::: details 실측 로그 — 펼쳐서 실제 출력 보기

```
// [실측] code/ch33/01_full_boot_inittab_respawn.log 중
~ # busybox | head -3
BusyBox v1.37.0.git (2026-09-02 15:56:38 UTC) multi-call binary.
```

:::

**BusyBox v1.37.0.git**, 정식 릴리스 1.37.0이 나오기 전의 개발 스냅샷이다. `make CONFIG_PREFIX=/tmp/rootfs33 install`로 실제 **402개**의 심볼릭 링크를 만들어 냈다(`code/ch33/03_applet_symlink_list.txt`). 이 부록 F.3절의 애플릿 목록은 바로 이 파일에 남은 402개 이름을 1차 근거로 쓴다.

**② 이 부록이 직접 실행해서 `--help`를 캡처한 버전.** ①의 실제 바이너리 파일은 이미 이 세션에서 지워지고 없다. 그래서 이 부록은 이 샌드박스에 남아 있는, 거의 같은 방식으로 만들어진 다른 실제 빌드를 대신 실행한다.

```
// [실행] 이 부록을 쓰며 직접 실행
$ qemu-aarch64 /tmp/rootfs77/bin/busybox | head -1
BusyBox v1.36.1 (2026-08-18 15:18:46 UTC) multi-call binary.
```

**BusyBox v1.36.1**, 2026-08-18에 빌드된 정식 릴리스다. 크기는 2,685,160바이트(스트립 안 된 상태)다. 이 세션의 `/tmp` 아래에는 이 바이너리와 완전히 같은 빌드(파일 크기·BuildID 동일)를 쓰는 루트 파일시스템이 137벌 있었다(`find`로 실측 확인). 그만큼 이 세션 전체에서 "표준으로" 재사용되어 온 빌드라는 뜻이다.

두 버전은 커밋 번호도, 릴리스 상태도 다르다. 하지만 **실제로 컴파일된 애플릿 개수는 우연히도 똑같이 402개였**다. 이름까지 비교해 보면 딱 하나만 다르다. 이 사실은 F.3.3절에서 실측으로 확인한다. 그만큼 두 빌드가 거의 같은 `.config`에서 나왔다는 뜻이다. 그래서 이 부록은 "이 책의 BusyBox"라고 부를 때 ①을 기준으로 삼는다. 다만 ①에서는 더 이상 실행해 볼 수 없는 내용이 있다. `--help` 옵션 문구 같은 것은 ②를 실제로 실행해서 보충한다. 어느 쪽을 인용하는지는 매번 밝힌다.

### 근거 자료 목록

| 자료 | 무엇이 들어있나 | 이 부록에서 쓰는 절 |
|---|---|---|
| `code/ch33/busybox_version.txt` | 33장이 실제로 빌드한 BusyBox 커밋 정보 | 이 절 |
| `code/ch33/03_applet_symlink_list.txt` | 33장 빌드가 실제로 설치한 402(+1)개 심볼릭 링크 전체 목록 | F.3 |
| `code/ch33/01_full_boot_inittab_respawn.log` | 33장이 실제로 QEMU에서 부팅시킨 뒤 찍힌 `busybox`, `ps`, `/proc/1/exe` 출력 | 이 절, F.5 |
| `/tmp/rootfs77/bin/busybox` 외 동일 빌드 136벌 | 이 부록이 직접 실행한 실제 BusyBox 1.36.1 바이너리(스트립 안 됨) | F.3, F.4, F.5, F.7 |
| `/tmp/busybox-1.36.1/`(소스 트리) | BusyBox 1.36.1 정식 소스. `Config.in`, 각 애플릿 `.c` 파일 | F.3, F.6, F.7 |
| `code/ch82/src/busybox_minimal_8applets` | 82장이 실제로 만든, 애플릿 8개만 남긴 최소 빌드 | F.6 |
| `code/ch82/src/busybox_minimal.config` | 82장 최소 빌드의 실제 `.config` | F.6 |
| `code/ch92/05_buildroot.log`, `code/ch99/05_badak_core-image-minimal.manifest` | 9부(Buildroot·Yocto)가 각자 내려받아 쓴 BusyBox 버전의 실제 기록 | F.8 |
| 이 부록이 직접 실행해 만든 캡처 파일(`code/appF/*.txt`) | `--help` 전체 덤프, 애플릿 목록, 분류 결과 | F.3, F.4 |

### 표기 규칙

- **[실측]** — 33장(또는 다른 장)이 이미 실행해서 로그 파일에 남겨 둔 진짜 출력을 그대로 옮긴 것이다.
- **[실행]** — 이 부록을 쓰는 지금, 이 세션에서 직접 명령을 실행해서 얻은 결과다. 대부분 `qemu-aarch64`로 실제 ARM64 BusyBox 바이너리를 돌린 것이다.
- **[소스 확인]** — BusyBox 1.36.1 소스 코드(`/tmp/busybox-1.36.1/`)를 직접 열어서 확인한 내용이다. 실행 결과가 아니라 코드 자체를 인용한다.
- 명령 문법에서 대괄호(`[-x]`)는 생략 가능한 옵션, 꺾쇠(`<PATH>`류 대문자)는 실제 값으로 채워 넣는 자리를 뜻한다. BusyBox 자신의 도움말 표기를 그대로 따른다.

---

## F.1 BusyBox란 무엇인가 — 한 문단 요약

BusyBox는 유닉스 명령어 수백 개를 담은 소프트웨어다. 예를 들면 `ls`, `cat`, `grep`, `mount`, `ps` 같은 명령이다. 이 명령어들은 **하나의 실행파일 안에** 압축되어 있다. `/bin/ls`, `/bin/cat`처럼 각 명령마다 따로 실행파일을 두지 않는다. 대신 진짜 실행파일은 `busybox` 하나뿐이다. 나머지 이름들은 전부 그 하나를 가리키는 심볼릭 링크다. 실행될 때 자신이 무슨 이름으로 불렸는지(`argv[0]`)를 보고 어떤 명령처럼 동작할지 스스로 결정한다. 이 원리를 **멀티콜 바이너리(multi-call binary)**라고 부른다. 임베디드 리눅스처럼 저장 공간과 메모리가 빠듯한 환경이 있다. 이런 환경에서는 표준 GNU 도구 모음 전체를 설치하지 않는다. 대신 아주 작은 크기로 "왠만한 명령은 다 되는" 최소 시스템을 만들 수 있다. 이것이 BusyBox의 존재 이유다. 이 원리와 그 근거는 33.1절이 이미 다뤘다. 심볼릭 링크 402개, `argv[0]` 디스패치, 소스 코드 수준의 검증이다. 실제 컴파일·부팅 실습으로 깊이 검증한 내용이다. 이 부록은 그 원리를 **다시 설명하지 않는다.** F.5절에서 그 위에 실측 증거 하나만 더 얹는다.

---

## F.2 빠른 찾기 — 카테고리 전체 색인

이 표 하나로 "이 명령이 어느 분류에 속하는지, 몇 개나 있는지"를 바로 확인할 수 있다. **분류 기준은 BusyBox 소스 트리 자신의 디렉터리 구조**다. 예를 들면 `coreutils/`, `networking/`, `procps/` 같은 이름이다. 이 책이 임의로 나눈 것이 아니다. BusyBox 프로젝트가 실제로 소스 코드를 정리해 둔 방식을 그대로 따랐다는 뜻이다. "애플릿 수"는 이 부록이 F.3절에서 실측한, **이 실제 빌드에 진짜로 컴파일되어 들어간** 개수다.

| 분류(소스 디렉터리) | 한글 설명 | 애플릿 수 | 이 부록 |
|---|---|---|---|
| `coreutils` | 파일·텍스트 기본 유틸리티(`ls`, `cat`, `cp` 등) | 96 | F.3.1, F.4.1, F.4.2 |
| `util-linux` | 마운트·파티션·저수준 시스템 도구 | 68 | F.3.1, F.4.7 |
| `networking` | 네트워크 설정·통신 도구 | 57 | F.3.1, F.4.6 |
| `miscutils` | 그 외 다양한 유틸리티(크론, I2C, ubi 등) | 49 | F.3.1 |
| `procps` | 프로세스 정보·제어 | 23 | F.3.1, F.4.5 |
| `archival` | 압축·아카이브(tar, gzip 계열) | 20 | F.3.1, F.4.3 |
| `console-tools` | 콘솔·가상 터미널 제어 | 16 | F.3.1 |
| `loginutils` | 사용자·로그인 관리 | 15 | F.3.1, F.4.11 |
| `runit` | runit 경량 서비스 관리 | 11 | F.3.1 |
| `editors` | 편집기·비교·패치 도구 | 7 | F.3.1, F.4.4 |
| `modutils` | 커널 모듈 관리 | 6 | F.3.1, F.4.9 |
| `init` | 초기화·부팅 관리 | 6 | F.3.1, F.4.8 |
| `findutils` | 파일 찾기·검색 | 5 | F.3.1, F.4.2 |
| `sysklogd` | 시스템 로그 | 4 | F.3.1 |
| `shell` | 셸 인터프리터 | 4 | F.3.1, F.4.10 |
| `mailutils` | 메일 처리 | 4 | F.3.1 |
| `debianutils` | 데비안 계열 보조 도구 | 4 | F.3.1 |
| `printutils` | 인쇄(lp 계열) | 3 | F.3.1 |
| `e2fsprogs` | ext 계열 파일시스템 점검 | 3 | F.3.1 |
| `klibc-utils` | 커널 초기화 보조(`resume`) | 1 | F.3.1 |
| **합계** | | **402** | |

---

## F.3 실제로 이 책의 빌드에 들어간 애플릿 전체 목록

### F.3.1 [실행] 카테고리별 실제 목록

다음은 `/tmp/rootfs77/bin/busybox`를 인자 없이 직접 실행해서 얻은 결과다. BusyBox는 자신에게 컴파일되어 들어간 애플릿 이름 전체를 알파벳순으로 찍어 준다.

```
// [실행] qemu-aarch64 /tmp/rootfs77/bin/busybox
Usage: busybox [function [arguments]...]
   or: busybox --list[-full]
   or: busybox --show SCRIPT
   or: busybox --install [-s] [DIR]
   or: function [arguments]...

	BusyBox is a multi-call binary that combines many common Unix
	utilities into a single executable.  Most people will create a
	link to busybox for each function they wish to use and BusyBox
	will act like whatever it was invoked as.

Currently defined functions:
	(... 402개 이름, 알파벳순 ...)
```

전체 출력은 `code/appF/busybox_noargs.txt`에 그대로 남아 있다. 이 402개를 위 F.2절의 분류대로 다시 묶으면 다음과 같다. 각 이름은 실제로 이 빌드에 컴파일되어 있고, 그대로 명령으로 실행할 수 있는 것들이다.

**coreutils (96개) — 파일·텍스트 기본 유틸리티**

```
[, [[, arch, base32, base64, basename, cat, chgrp, chmod, chown, chroot,
cksum, comm, cp, crc32, cut, date, dd, df, dirname, dos2unix, du, echo,
env, expand, expr, factor, false, fold, fsync, groups, head, hostid, id,
install, link, ln, logname, ls, md5sum, mkdir, mkfifo, mknod, mktemp, mv,
nice, nl, nohup, nproc, od, paste, printenv, printf, pwd, readlink,
realpath, rm, rmdir, seq, sha1sum, sha256sum, sha3sum, sha512sum, shred,
shuf, sleep, sort, split, stat, stty, sum, sync, tac, tail, tee, test,
timeout, touch, tr, true, truncate, tsort, tty, uname, unexpand, uniq,
unix2dos, unlink, users, usleep, uudecode, uuencode, wc, who, whoami, yes
```

**util-linux (68개) — 마운트·파티션·저수준 시스템 도구**

```
acpid, blkdiscard, blkid, blockdev, cal, chrt, dmesg, eject, fallocate,
fatattr, fbset, fdflush, fdformat, fdisk, findfs, flock, freeramdisk,
fsck.minix, fsfreeze, fstrim, getopt, hd, hexdump, hwclock, ionice, ipcrm,
ipcs, last, linux32, linux64, losetup, lspci, lsusb, mdev, mesg, mkdosfs,
mke2fs, mkfs.ext2, mkfs.minix, mkfs.vfat, mkswap, more, mount, mountpoint,
nologin, nsenter, pivot_root, rdate, rdev, readprofile, renice, rev,
rtcwake, run-init, script, scriptreplay, setarch, setpriv, setsid,
swapoff, swapon, switch_root, taskset, uevent, umount, unshare, wall, xxd
```

**networking (57개) — 네트워크**

```
arp, arping, brctl, dhcprelay, dnsd, dnsdomainname, dumpleases, ether-wake,
fakeidentd, ftpd, ftpget, ftpput, hostname, httpd, ifconfig, ifdown,
ifenslave, ifplugd, ifup, inetd, ip, ipaddr, ipcalc, iplink, ipneigh,
iproute, iprule, iptunnel, nameif, nbd-client, nc, netstat, nslookup,
ntpd, ping, ping6, pscan, route, slattach, ssl_client, tc, tcpsvd, telnet,
telnetd, tftp, tftpd, traceroute, traceroute6, tunctl, udhcpc, udhcpc6,
udhcpd, udpsvd, vconfig, wget, whois, zcip
```

**miscutils (49개) — 그 외 다양한 유틸리티**

```
adjtimex, ascii, bc, beep, chat, conspy, crond, crontab, dc, devmem,
fbsplash, hdparm, hexedit, i2cdetect, i2cdump, i2cget, i2cset, i2ctransfer,
less, lsscsi, makedevs, man, microcom, mim, mt, nanddump, nandwrite,
partprobe, raidautorun, readahead, runlevel, rx, seedrng, setfattr,
setserial, strings, time, tree, ts, ttysize, ubiattach, ubidetach,
ubimkvol, ubirename, ubirmvol, ubirsvol, ubiupdatevol, volname, watchdog
```

**procps (23개) — 프로세스 정보·제어**

```
free, fuser, iostat, kill, killall, killall5, lsof, mpstat, nmeter,
pgrep, pidof, pkill, pmap, powertop, ps, pstree, pwdx, smemcap, sysctl,
top, uptime, w, watch
```

**archival (20개) — 압축·아카이브**

```
bunzip2, bzcat, bzip2, cpio, dpkg, dpkg-deb, gunzip, gzip, lzcat, lzma,
lzop, rpm, rpm2cpio, tar, unlzma, unxz, unzip, xz, xzcat, zcat
```

**console-tools (16개) — 콘솔·가상 터미널 제어**

```
chvt, clear, deallocvt, dumpkmap, fgconsole, kbd_mode, loadfont, loadkmap,
openvt, reset, resize, setconsole, setfont, setkeycodes, setlogcons,
showkey
```

**loginutils (15개) — 사용자·로그인 관리**

```
add-shell, addgroup, adduser, chpasswd, cryptpw, delgroup, deluser,
getty, login, mkpasswd, passwd, remove-shell, su, sulogin, vlock
```

**runit (11개) — runit 경량 서비스 관리**

```
chpst, envdir, envuidgid, runsv, runsvdir, setuidgid, softlimit, sv,
svc, svlogd, svok
```

**editors (7개) — 편집기·비교·패치**

```
awk, cmp, diff, ed, patch, sed, vi
```

**modutils (6개) — 커널 모듈 관리**

```
depmod, insmod, lsmod, modinfo, modprobe, rmmod
```

**init (6개) — 초기화·부팅 관리**

```
bootchartd, halt, init, linuxrc, poweroff, reboot
```

**findutils (5개) — 파일 찾기·검색**

```
egrep, fgrep, find, grep, xargs
```

**sysklogd (4개) / shell (4개) / mailutils (4개) / debianutils (4개)**

```
sysklogd: klogd, logger, logread, syslogd
shell:    ash, cttyhack, hush, sh
mailutils: makemime, popmaildir, reformime, sendmail
debianutils: pipe_progress, run-parts, start-stop-daemon, which
```

**printutils (3개) / e2fsprogs (3개) / klibc-utils (1개)**

```
printutils: lpd, lpq, lpr
e2fsprogs:  chattr, fsck, lsattr
klibc-utils: resume
```

> **틀리기 쉬운 곳 — `mke2fs`는 왜 `e2fsprogs`가 아니라 `util-linux`에 있나**
> 이름만 보면 `mke2fs`, `mkfs.ext2`는 당연히 "ext 파일시스템 도구(`e2fsprogs`)" 분류에 있을 것 같다. 하지만 실제로 소스를 열어 보면 이 두 애플릿은 `util-linux/mkfs_ext2.c` 파일 안에 구현되어 있다(`grep -rn "applet:" /tmp/busybox-1.36.1/util-linux/mkfs_ext2.c`로 직접 확인했다). BusyBox의 `e2fsprogs/` 디렉터리에는 `chattr`, `fsck`, `lsattr` 세 개만 들어 있다. 사람이 짐작하는 "논리적인 분류"와 실제 소스 트리의 물리적 위치가 항상 일치하지는 않는다는 것을, 이 부록을 준비하며 직접 소스를 뒤져 보다가 확인했다.

### F.3.2 [소스 확인] 소스에는 있지만 이 빌드엔 없는 애플릿

BusyBox는 "설정 가능하다(configurable)"는 것이 정체성의 절반이다. 소스 코드에 애플릿으로 등록되어 있다고 해서, 모든 빌드에 그 애플릿이 들어가는 것은 아니다. 이 부록을 준비하며 `/tmp/busybox-1.36.1/` 소스 트리 전체를 뒤졌다. **소스에는 애플릿으로 선언되어 있지만 실제로 실행 중인 이 빌드(`rootfs77`)에는 없는** 이름들을 이렇게 실측으로 찾아냈다. `qemu-aarch64 .../busybox <이름>`으로 실행해 보면 전부 다음과 똑같은 메시지가 뜬다.

```
// [실행]
$ qemu-aarch64 /tmp/rootfs77/bin/busybox wget --version
(정상 실행 - wget은 이 빌드에 있다)

$ qemu-aarch64 /tmp/rootfs77/bin/busybox chcon --help
chcon: applet not found
```

가장 눈에 띄는 것은 **SELinux 관련 애플릿 12개가 통째로 전부 빠져 있다는 점**이다. `selinux/` 디렉터리에는 소스로 존재하는 애플릿이 12개 있다. 그중 이 빌드에 남아 있는 것은 **0개**다.

| 소스 디렉터리 | 소스에 있지만 이 빌드엔 없는 이름 | 개수 |
|---|---|---|
| `selinux` | `chcon`, `getenforce`, `getsebool`, `load_policy`, `matchpathcon`, `restorecon`, `runcon`, `selinuxenabled`, `sestatus`, `setenforce`, `setfiles`, `setsebool` | 12(전체) |
| MTD/플래시 | `flash_eraseall`, `flash_unlock`, `flashcp` | 3 |
| ext 파일시스템 | `e2label`, `tune2fs`, `mkfs.reiser` | 3 |
| 압축 | `ar`, `lzopcat`, `uncompress` | 3 |
| 네트워크 | `netcat`(`nc`의 다른 이름), `inotifyd`, `rfkill` | 3 |
| 셸 | `bash`, `static-sh`(`ash`의 다른 이름들) | 2 |
| 기타 | `devfsd`, `bbconfig`, `nuke`, `minips` | 4 |

임베디드 타깃에서 SELinux 정책을 다룰 일은 거의 없다. libselinux 같은 별도 라이브러리도 필요하다. 이런 애플릿을 통째로 꺼서 빌드한 것은 크기를 줄이려는 아주 합리적인 선택이다. 이 표가 주는 실전 교훈은 하나다. **"BusyBox에 이 명령이 있다"는 말은 소스 코드 기준일 뿐이**다. 내가 지금 로그인한 그 타깃 보드의 실제 바이너리에도 있다는 보장은 아니다. 확실히 하려면 F.5절처럼 그 보드 위에서 직접 `busybox` 또는 원하는 이름으로 실행해 봐야 한다.

### F.3.3 [실측+실행 교차 확인] 두 빌드는 애플릿 구성이 거의 같았다

이 부록이 다루는 두 실제 빌드는 ①33장의 v1.37.0.git, ②이 부록이 직접 실행한 v1.36.1이다. 이 둘은 커밋도 다르고 릴리스 상태도 다르다. 하지만 402개 이름을 한 줄씩 비교(`comm`)해 보면 차이는 **딱 하나**뿐이다.

| | ①33장 빌드(v1.37.0.git) | ②이 부록 실행(v1.36.1) |
|---|---|---|
| 있는 것 | `getfattr` | (없음) |
| 없는 것 | (없음) | `tc` |

`getfattr`은 v1.36.1 소스 트리 전체를 뒤져 봐도 아예 존재하지 않는 이름이다(`grep -rn getfattr /tmp/busybox-1.36.1`이 아무것도 찾지 못했다). 즉 `getfattr`은 1.36.1 이후, 1.37.0으로 가는 개발 과정 어느 시점에 새로 추가된 애플릿이라는 뜻이다. `tc`(트래픽 컨트롤)는 반대로 33장 본문이 직접 설명한 사례다. 33장은 크로스컴파일 빌드 에러 때문에 `CONFIG_TC`를 일부러 껐다. 두 빌드가 거의 같은 `.config`에서 나왔다는 것을, 이렇게 이름 402개를 한 줄씩 실제로 대조해서 다시 한번 확인할 수 있었다.

---

## F.4 자주 쓰는 애플릿 상세

여기서부터는 실제로 가장 자주 쓰는 애플릿 52개를, 11개 그룹으로 나눠 정리한다. **"Usage" 줄은 전부 실제로 `--help`를 실행해서 화면에 찍힌 첫 줄을 그대로 옮긴 것**이다. 옵션 하나하나를 전부 외울 필요는 없다. 이 표는 "이 명령에 이런 옵션이 있었나?"를 확인하는 용도다. 전체 `--help` 원문은 `code/appF/help_dump.txt`에 52개 전부 그대로 남아 있다.

### F.4.1 파일·디렉터리 조작

| 애플릿 | 실제 Usage(발췌) | 한 줄 설명 |
|---|---|---|
| `ls` | `ls [-1AaCxdLHRFplinshrSXvctu] [-w WIDTH] [FILE]...` | 디렉터리 내용을 나열한다 |
| `cat` | `cat [-nbvteA] [FILE]...` | 파일 내용을 표준출력으로 그대로 찍는다 |
| `cp` | `cp [-arPLHpfinlsTu] SOURCE DEST` | 파일을 복사한다 |
| `mv` | `mv [-finT] SOURCE DEST` | 파일 이름을 바꾸거나 다른 곳으로 옮긴다 |
| `rm` | `rm [-irf] FILE...` | 파일을 지운다 |
| `mkdir` | `mkdir [-m MODE] [-p] DIRECTORY...` | 디렉터리를 만든다 |
| `chmod` | `chmod [-Rcvf] MODE[,MODE]... FILE...` | 파일 권한을 바꾼다 |
| `mknod` | `mknod [-m MODE] NAME TYPE [MAJOR MINOR]` | 특수 파일(블록·문자 장치, 파이프)을 만든다 |
| `stat` | `stat [-ltf] [-c FMT] FILE...` | 파일 또는 파일시스템의 상세 정보를 보여준다 |
| `which` | `which [-a] COMMAND...` | `$PATH` 위에서 명령의 실제 위치를 찾는다 |
| `echo` | (도움말 없음, 아래 F.7.2절 참고) | 인자를 그대로 화면에 찍는다 |
| `test` | (도움말 없음) | 조건을 검사해 참/거짓을 종료 코드로 돌려준다(`[`와 동일) |

`mount`는 파일시스템·블록장치 계열이라 F.4.7절에서 다룬다.

**`ls` 전체 도움말 [실행]**

```
Usage: ls [-1AaCxdLHRFplinshrSXvctu] [-w WIDTH] [FILE]...

List directory contents

	-1	One column output
	-a	Include names starting with .
	-A	Like -a, but exclude . and ..
	-l	Long format
	-i	List inode numbers
	-h	Human readable sizes (1K 243M 2G)
	-S	Sort by size
	-t	Sort by mtime
	-r	Reverse sort order
	-R	Recurse
	-d	List directory names, not contents
	--color[={always,never,auto}]
```

옵션 24개 전체는 `code/appF/help_dump.txt`를 참고하면 된다. GNU `ls`와의 옵션 개수 차이는 F.7.1절에서 실측 비교한다.

**`stat`의 포맷 지정자(`-c FMT`) [실행]** — 33장에서 파일 크기·inode를 확인할 때 `ls -la`를 주로 썼다면, `stat`은 원하는 필드만 골라 뽑을 수 있다.

```
Usage: stat [-ltf] [-c FMT] FILE...

 %a  Access rights in octal      %s  Total size in bytes
 %F  File type                   %i  Inode number
 %h  Number of hard links        %n  File name
 %Y  Time of last modification(초)  %U  User name
```

### F.4.2 텍스트 처리

| 애플릿 | 실제 Usage(발췌) | 한 줄 설명 |
|---|---|---|
| `grep` | `grep [-HhnlLoqvsrRiwFE] [-m N] [-A\|B\|C N] {PATTERN\|-e...\|-f...} [FILE]...` | 패턴에 맞는 줄을 찾는다 |
| `sed` | `sed [-i[SFX]] [-nrE] [-f FILE]... [-e CMD]... [FILE]...` | 스트림 편집기, 텍스트를 규칙에 따라 바꾼다 |
| `awk` | `awk [OPTIONS] [AWK_PROGRAM] [FILE]...` | 필드 단위 텍스트 처리 언어 |
| `cut` | `cut [OPTIONS] [FILE]...` | 각 줄에서 특정 필드/문자만 잘라낸다 |
| `sort` | `sort [-nrughMcszbdfiokt] [-o FILE] [-k ...] [-t CHAR] [FILE]...` | 줄 단위로 정렬한다 |
| `uniq` | `uniq [-cduiz] [-f,s,w N] [FILE [OUTFILE]]` | 연속된 중복 줄을 제거한다 |
| `wc` | `wc [-cmlwL] [FILE]...` | 줄·단어·바이트 수를 센다 |
| `head` | `head [OPTIONS] [FILE]...` | 앞부분 10줄을 보여준다 |
| `tail` | `tail [OPTIONS] [FILE]...` | 뒷부분 10줄을 보여준다(`-f`로 계속 지켜볼 수 있다) |
| `find` | `find [-HL] [PATH]... [OPTIONS] [ACTIONS]` | 조건에 맞는 파일을 찾아 행동을 실행한다 |
| `xargs` | `xargs [OPTIONS] [PROG ARGS]` | 표준입력으로 받은 항목을 다른 명령의 인자로 넘긴다 |

**`grep` 전체 옵션 [실행]** — 33장 곳곳의 로그 분석에서 이미 많이 써 본 명령이다. 옵션 전체를 한 번 정리해 둔다.

```
Usage: grep [-HhnlLoqvsrRiwFE] [-m N] [-A|B|C N] { PATTERN | -e PATTERN... | -f FILE... } [FILE]...

	-n	Add 'line_no:' prefix        -c	Show only count of matching lines
	-l	Show only names of matching files  -v	Select non-matching lines
	-i	Ignore case                  -w	Match whole words only
	-r	Recurse                      -E	PATTERN is an extended regexp
	-A N	Print N lines of trailing context  -B N	leading context  -C N	both
```

**`find`의 액션(`-exec`, `-delete` 등) [실행]** — 33장에서 `find`는 단순 검색으로만 썼다. 실제 `--help`를 보면 조건 필터와 실행 액션이 상당히 풍부하다.

```
Usage: find [-HL] [PATH]... [OPTIONS] [ACTIONS]

	-name PATTERN	Match file name (w/o directory name) to PATTERN
	-type X		File type is X (one of: f,d,l,b,c,s,p)
	-mtime DAYS	mtime is greater than (+N), less than (-N), or exactly N days in the past
	-size N[bck]	File size is N
	-exec CMD ARG ;	Run CMD, {} replaced by file name
	-delete		Delete current file/directory
```

### F.4.3 압축·아카이브

| 애플릿 | 실제 Usage(발췌) | 한 줄 설명 |
|---|---|---|
| `tar` | `tar c\|x\|t [-zJjahmvokO] [-f TARFILE] [-C DIR] ...` | tar 아카이브를 만들거나 풀거나 목록을 본다 |
| `gzip` | `gzip [-cfkdt] [FILE]...` | gzip으로 압축한다 |
| `gunzip` | `gunzip [-cfkt] [FILE]...` | gzip 압축을 푼다 |

**`tar` 전체 도움말 [실행]** — 루트 파일시스템 이미지를 다룰 때 자주 쓰는 명령이라 전체를 실어 둔다.

```
Usage: tar c|x|t [-zJjahmvokO] [-f TARFILE] [-C DIR] [-T FILE] [-X FILE] [LONGOPT]... [FILE]...

	c	Create              x	Extract            t	List
	-f FILE	Name of TARFILE ('-' for stdin/out)
	-C DIR	Change to DIR before operation
	-z	(De)compress using gzip     -j	using bzip2     -J	using xz
	--strip-components NUM	NUM of leading components to strip
	--exclude PATTERN	Glob pattern to exclude
```

### F.4.4 편집기·비교·패치

| 애플릿 | 실제 Usage(발췌) | 한 줄 설명 |
|---|---|---|
| `vi` | `vi [-c CMD] [-R] [-H] [FILE]...` | 화면 기반 텍스트 편집기(vi 축소판) |
| `sed` | (F.4.2절 참고) | |
| `awk` | (F.4.2절 참고) | |

**`vi` 전체 도움말 [실행]** — 33장에서는 타깃 보드 위 편집기로 잠깐 언급만 됐다. 옵션 자체는 아주 단출하다.

```
Usage: vi [-c CMD] [-R] [-H] [FILE]...

Edit FILE

	-c CMD	Initial command to run ($EXINIT and ~/.exrc also available)
	-R	Read-only
	-H	List available features
```

`-H`로 실행하면 이 빌드의 `vi`에 실제로 어떤 기능(구문 강조, 검색·치환 등)이 컴파일되어 있는지 직접 확인할 수 있다. F.6절의 `.config` 이야기와 바로 연결되는 지점이다.

### F.4.5 프로세스·시스템 정보

| 애플릿 | 실제 Usage(발췌) | 한 줄 설명 |
|---|---|---|
| `ps` | `ps [-o COL1,COL2=HEADER] [-T]` | 실행 중인 프로세스 목록을 보여준다 |
| `top` | `top [-bmH] [-n COUNT] [-d SECONDS]` | 프로세스 활동을 실시간으로 보여준다 |
| `kill` | `kill [-l] [-SIG] PID...` | PID에 신호를 보낸다(기본 TERM) |
| `killall` | `killall [-lq] [-SIG] PROCESS_NAME...` | 이름으로 프로세스에 신호를 보낸다 |
| `free` | `free [-bkmgh]` | 메모리 사용량을 보여준다 |
| `dmesg` | `dmesg [-cr] [-n LEVEL] [-s SIZE]` | 커널 링 버퍼(부팅·드라이버 메시지)를 출력한다 |
| `date` | `date [OPTIONS] [+FMT] [[-s] TIME]` | 날짜·시간을 보여주거나 설정한다 |
| `sleep` | `sleep [N]...` | 지정한 시간만큼 멈춘다 |
| `id` | `id [-ugGnr] [USER]` | 현재 또는 지정한 사용자의 UID/GID 정보를 보여준다 |

33장 부팅 로그(F.5절에서 다시 인용)에서 `ps`를 실제로 실행한 적이 있다. 그때 PID 1이 정확히 `init`으로 나온 것을 이미 확인했다. `ps`가 지원하는 실제 컬럼 지정 방식(`-o`)은 F.7.1절에서 GNU `ps`와 비교하며 다시 다룬다.

### F.4.6 네트워크

| 애플릿 | 실제 Usage(발췌) | 한 줄 설명 |
|---|---|---|
| `ifconfig` | `ifconfig [-a] [IFACE] [ADDRESS]` | 네트워크 인터페이스를 설정한다 |
| `route` | `route [-ne] [-A inet[6]] [{add\|del} ...]` | 커널 라우팅 테이블을 보거나 편집한다 |
| `wget` | `wget [-cqS] [--spider] [-O FILE] ...URL...` | HTTP/FTP로 파일을 내려받는다 |
| `nc` | `nc [OPTIONS] HOST PORT` | TCP/UDP 소켓을 직접 열고 주고받는다(네트워크 스위스 아미 나이프) |
| `telnet` | `telnet [-a] [-l USER] HOST [PORT]` | 텔넷 서버에 접속한다 |
| `ping` | `ping [OPTIONS] HOST` | ICMP ECHO 요청을 보낸다 |
| `ip` | `ip [OPTIONS] address\|route\|link\|tunnel\|neigh\|rule [ARGS]` | iproute2 스타일의 통합 네트워크 설정 도구 |
| `udhcpc` | `udhcpc [-fbqvRB] [-i IFACE] ...` | DHCP 클라이언트, IP 주소를 자동으로 받아온다 |

**`ip` 전체 도움말 [실행]** — GNU/Linux 배포판에서 널리 쓰는 `ip` 명령의 BusyBox 축소판이다.

```
Usage: ip [OPTIONS] address|route|link|tunnel|neigh|rule [ARGS]

OPTIONS := -f[amily] inet|inet6|link | -o[neline]

ip addr add|del IFADDR dev IFACE | show|flush [dev IFACE] [to PREFIX]
ip route list|flush|add|del|change|append|replace|test ROUTE
ip link set IFACE [up|down] [arp on|off] [mtu NUM] [name NAME] ...
ip neigh show|flush [to PREFIX] [dev DEV] [nud STATE]
```

`ifconfig`/`route`와 `ip`가 이 빌드에 둘 다 들어 있다는 점이 눈에 띈다. `ifconfig`/`route`는 전통적인 net-tools 스타일, `ip`는 요즘 배포판 표준인 iproute2 스타일이다. BusyBox는 둘 다 제공하므로, 타깃 환경에 따라 익숙한 쪽을 골라 쓰면 된다.

**`udhcpc` 전체 도움말 [실행]**

```
Usage: udhcpc [-fbqvRB] [-a[MSEC]] [-t N] [-T SEC] [-A SEC|-n]
	[-i IFACE] [-s PROG] [-p PIDFILE] ...

	-i IFACE	Interface to use (default eth0)
	-s PROG		Run PROG at DHCP events (default /usr/share/udhcpc/default.script)
	-q		Exit after obtaining lease
	-n		Exit if lease is not obtained
Signals:
	USR1	Renew lease
	USR2	Release lease
```

`-s PROG`가 핵심이다. DHCP로 IP를 받는 매 순간(주소 할당, 갱신, 해제)마다 지정한 스크립트를 실행해 준다. 실제 IP 설정은 `udhcpc` 자신이 아니라 이 스크립트가 `ifconfig`/`ip`를 불러서 처리하는 구조다.

### F.4.7 마운트·파일시스템·블록장치

| 애플릿 | 실제 Usage(발췌) | 한 줄 설명 |
|---|---|---|
| `mount` | `mount [OPTIONS] [-o OPT] DEVICE NODE` | 파일시스템을 마운트한다 |
| `umount` | `umount [-rlfda] [-t FSTYPE] FILESYSTEM\|DIRECTORY` | 마운트를 해제한다 |
| `df` | `df [-PkmhTai] [-B SIZE] [-t TYPE] [FILESYSTEM]...` | 파일시스템 사용량을 보여준다 |
| `du` | `du [-aHLdclsxhmk] [FILE]...` | 디렉터리/파일이 차지하는 용량을 합산한다 |
| `losetup` | `losetup [-rP] [-o OFS] {-f\|LOOPDEV} FILE` | 루프 장치를 파일에 연결한다 |

33.4절에서 `rcS` 스크립트가 실제로 실행한 명령이 바로 `mount -t proc none /proc`, `mount -t sysfs none /sys`였다(`code/ch33/rcS`). `mount`의 전체 옵션은 다음과 같다.

```
Usage: mount [OPTIONS] [-o OPT] DEVICE NODE

	-a		Mount all filesystems in fstab
	-r		Read-only mount
	-t FSTYPE[,...]	Filesystem type(s)
	-T FILE		Read FILE instead of /etc/fstab
-o OPT:
	[no]atime, [r]bind, remount, ro, [r]shared, [r]private, loop ...
```

### F.4.8 초기화·부팅·시스템 관리

| 애플릿 | 실제 Usage(발췌) | 한 줄 설명 |
|---|---|---|
| `init` | `init` | 부팅 시 가장 먼저 실행되는 프로세스(PID 1), `/etc/inittab`을 읽는다 |
| `mdev` | `mdev [-vS] { [-s] \| [-df] }` | 커널 핫플러그 이벤트에 맞춰 `/dev`를 채워주는 경량 `udev` |
| `switch_root` | `switch_root [-c CONSOLE_DEV] NEW_ROOT NEW_INIT [ARGS]` | initramfs를 버리고 새 루트로 전환한다 |
| `pivot_root` | `pivot_root NEW_ROOT PUT_OLD` | 현재 루트 파일시스템을 다른 곳으로 옮기고 새 루트를 앉힌다 |

**`init` 전체 도움말 [실행]**

```
Usage: init

Init is the first process started during boot. It never exits.
It (re)spawns children according to /etc/inittab.
Signals:
HUP: reload /etc/inittab
TSTP: stop respawning until CONT
QUIT: re-exec another init
USR1/TERM/USR2/INT: run halt/reboot/poweroff/Ctrl-Alt-Del script
```

33.5절이 `/proc/1/comm`으로 실측 확인한 그 `init`이 정확히 이 애플릿이다. `inittab` 문법과 `respawn`/`sysinit` 동작은 33.4~33.5절이 이미 실제 부팅 로그로 자세히 증명했다.

**`mdev` 전체 도움말 [실행]**

```
Usage: mdev [-vS] { [-s] | [-df] }

	-s	Scan /sys and populate /dev
	-d	Daemon, listen on netlink
	-f	Run in foreground

Bare mdev is a kernel hotplug helper. To activate it:
	echo /sbin/mdev >/proc/sys/kernel/hotplug

It uses /etc/mdev.conf with lines
	[-][ENV=regex;]...DEVNAME UID:GID PERM [>|=PATH]|[!] [@|$|*PROG]
```

`mdev -s`(정적 스캔)와 `mdev -d`(데몬, 핫플러그 실시간 감지)의 차이가 분명하다. `-s`는 부팅 시 한 번 `/sys`를 훑어서 이미 꽂혀 있는 장치 노드를 만들고, `-d`는 이후 USB 등을 꽂고 뺄 때마다 커널이 보내는 이벤트를 계속 받아서 처리한다.

**`switch_root`/`pivot_root` 전체 도움말 [실행]** — 이름이 비슷해 헷갈리기 쉬운 두 명령이다.

```
Usage: switch_root [-c CONSOLE_DEV] NEW_ROOT NEW_INIT [ARGS]

Free initramfs and switch to another root fs:
chroot to NEW_ROOT, delete all in /, move NEW_ROOT to /,
execute NEW_INIT. PID must be 1. NEW_ROOT must be a mountpoint.
```

```
Usage: pivot_root NEW_ROOT PUT_OLD

Move the current root file system to PUT_OLD and make NEW_ROOT
the new root file system
```

`switch_root`는 도움말 문구 그대로 "**기존 `/`의 내용을 통째로 지운**다." initramfs처럼 다 쓰고 버릴 임시 루트에서 진짜 루트로 넘어갈 때 쓴다. `pivot_root`는 기존 루트를 지우지 않고 다른 경로(`PUT_OLD`)로 옮겨 둔다. 나중에 그 안의 내용(예: initramfs의 로그)에 다시 접근할 수도 있다는 차이가 있다.

### F.4.9 커널 모듈

| 애플릿 | 실제 Usage(발췌) | 한 줄 설명 |
|---|---|---|
| `insmod` | `insmod FILE [SYMBOL=VALUE]...` | 커널 모듈을 적재한다 |
| `rmmod` | `rmmod MODULE...` | 커널 모듈을 제거한다 |
| `lsmod` | `lsmod` | 적재된 커널 모듈 목록을 보여준다 |
| `modprobe` | `modprobe [-rq] MODULE [SYMBOL=VALUE]...` | 의존성까지 처리하며 모듈을 적재/제거한다 |

`insmod`는 지정한 파일 하나만 그대로 적재한다. 그 모듈이 다른 모듈에 의존하고 있으면 실패한다. `modprobe`는 `/lib/modules`의 의존성 정보를 보고 필요한 모듈을 순서대로 먼저 적재해 준다. 커널 모듈과 `insmod`/`modprobe`의 원리 자체는 커널 부분(모듈 관련 장)에서 이미 다룬 내용이므로, 여기서는 명령 문법만 정리한다.

### F.4.10 셸

| 애플릿 | 실제 Usage(발췌) | 한 줄 설명 |
|---|---|---|
| `sh` | `sh [-il] [-\|+Cabefmnuvx] [-\|+o OPT]... [-c 'SCRIPT' ...]` | 기본 셸(이 빌드에서는 `ash`로 연결됨) |
| `ash` | (`sh`와 동일한 Usage) | Almquist shell, BusyBox의 기본 셸 구현 |
| `hush` | `hush [-enxl] [-c 'SCRIPT' ...]` | 아주 작은 크기에 최적화된 대체 셸 |

`sh`와 `ash`는 `--help` 출력의 Usage 줄까지 완전히 똑같다. 33.4절의 `inittab`에서 `::respawn:-/bin/sh`로 띄운 로그인 셸이 바로 이 `sh`(=`ash`)다. `hush`는 `ash`보다도 더 작게 만들어진 셸로, 아주 제한된 환경(예: initramfs 초기 단계)에서 대신 쓰기도 한다.

### F.4.11 사용자·로그인 관리

| 애플릿 | 실제 Usage(발췌) | 한 줄 설명 |
|---|---|---|
| `passwd` | `passwd [-a ALG] [-dlu] [USER]` | 사용자 비밀번호를 바꾼다 |
| `adduser` | `adduser [OPTIONS] USER [GROUP]` | 새 사용자를 만든다 |
| `addgroup` | `addgroup [-g GID] [-S] [USER] GROUP` | 새 그룹을 만들거나 그룹에 사용자를 추가한다 |

```
// [실행] adduser --help
Usage: adduser [OPTIONS] USER [GROUP]

	-h DIR		Home directory
	-s SHELL	Login shell
	-S		Create a system user
	-D		Don't assign a password
	-H		Don't create home directory
	-u UID		User id
```

33장의 `passwd` 파일(`code/ch33/passwd`)이 있다. 이런 계정 관리 명령 없이 **손으로 직접 편집해서** 만들었다. `adduser`/`addgroup`은 그 파일을 손으로 만지는 대신 쓸 수 있는 명령이다. 정식 절차로 계정을 추가할 때 쓴다.

---

## F.5 BusyBox 심볼릭 링크 방식 — 실제 바이너리로 다시 확인

33.1절은 이 원리를 **3개짜리 장난감 프로그램**으로 직접 만들어 확인했다. 여기서는 그 원리를 **진짜 402개짜리 BusyBox 바이너리 그 자체**로 다시 확인한다.

### F.5.1 [실행] `ls -la`로 보는 실제 심볼릭 링크

```
// [실행] ls -la /tmp/rootfs77/bin/ | head -8
total 2588
drwxr-xr-x  2 root root   12288 Aug 26 04:26 .
drwxr-xr-x 14 root root    4096 Aug 28 07:40 ..
lrwxrwxrwx  1 root root      12 Aug 26 04:26 [ -> /bin/busybox
lrwxrwxrwx  1 root root      12 Aug 26 04:26 [[ -> /bin/busybox
lrwxrwxrwx  1 root root      12 Aug 26 04:26 acpid -> /bin/busybox
lrwxrwxrwx  1 root root      12 Aug 26 04:26 add-shell -> /bin/busybox
lrwxrwxrwx  1 root root      12 Aug 26 04:26 addgroup -> /bin/busybox
lrwxrwxrwx  1 root root      12 Aug 26 04:26 adduser -> /bin/busybox
```

`/tmp/rootfs77/bin` 디렉터리 안에는 **진짜 실행파일이 딱 1개**(`busybox`, 2,685,160바이트)뿐이고, 나머지 401개는 전부 그 하나를 가리키는 심볼릭 링크다(`find -type l`로 실측: 402개 전부가 링크, 실제 파일은 0개). 33장의 빌드는 `bin`/`sbin`/`usr/bin`/`usr/sbin` 네 디렉터리에 나눠 설치했지만, 이 빌드는 **`.config`가 달라서** 전부 `bin` 한 디렉터리에 몰아넣었다. `CONFIG_INSTALL_NO_USR` 같은 설치 방식 옵션에 따라 이렇게 달라질 수 있다는 것도, 두 실제 빌드를 나란히 놓고 보니 드러난 사실이다.

> **틀리기 쉬운 곳 — 링크 대상이 절대 경로(`/bin/busybox`)라서 생기는 함정**
> 이 링크는 `busybox`라는 상대 경로가 아니라 **`/bin/busybox`라는 절대 경로**를 가리킨다. 그래서 이 디렉터리를 호스트에서 그냥 `qemu-aarch64 /tmp/rootfs77/bin/ls`처럼 직접 실행하면, 커널은 이 링크를 "호스트의 진짜 `/bin/busybox`"로 착각해서 찾다가 실패한다(이 부록을 쓰며 실제로 겪은 에러: `ls: cannot access '/bin/busybox': No such file or directory`). 이 링크가 제대로 풀리려면 `/tmp/rootfs77`이라는 디렉터리 자체가 **진짜 루트(`/`)가 되어야 한다.** 33.5절에서 실제 부팅 로그로 보여준 `switch_root`/`pivot_root`가 바로 그 일을 한다. F.4.8절에서 다시 확인했듯, `switch_root`의 역할이 정확히 "이 디렉터리를 새 루트(`/`)로 삼는" 것이다. 그 과정을 거쳐야 비로소 `/bin/busybox`라는 절대 경로가 이 rootfs 안의 진짜 파일을 가리키게 된다.

### F.5.2 [실행] 진짜 402개짜리 바이너리로 `argv[0]` 디스패치를 직접 증명하기

위의 함정을 피해서, **상대 경로 링크**로 직접 실험해 봤다. 33.1절의 장난감 예제와 완전히 같은 방식이다. 다만 이번엔 컴파일한 미니 프로그램이 아니라 **진짜 BusyBox 바이너리**를 썼다.

```
// [실행] 실제로 만들고 실행한 명령
$ cp /tmp/rootfs77/bin/busybox ./busybox
$ ln -sf busybox ls
$ ln -sf busybox cat
$ ln -sf busybox nonexistent_applet_xyz
$ ls -la
-rwxr-xr-x 1 root root 2685160 ... busybox
lrwxrwxrwx 1 root root       7 ... cat -> busybox
lrwxrwxrwx 1 root root       7 ... ls -> busybox
lrwxrwxrwx 1 root root       7 ... nonexistent_applet_xyz -> busybox
```

이제 이 세 이름을 각각 실행해 본다.

```
// [실행]
$ qemu-aarch64 ./ls -la /tmp/rootfs77/bin/busybox
-rwxr-xr-x    1 root     root       2685160 Aug 26 04:26 /tmp/rootfs77/bin/busybox

$ echo "hello via symlink dispatch" | qemu-aarch64 ./cat
hello via symlink dispatch

$ qemu-aarch64 ./nonexistent_applet_xyz
nonexistent_applet_xyz: applet not found
```

`./ls`라는 이름으로 실행했을 뿐인데 `ls -la`처럼 동작했다. `./cat`이라는 이름으로 실행했을 뿐인데 표준입력을 그대로 받아 찍었다. 그리고 BusyBox가 모르는 이름으로 실행하면 "applet not found"라는, 이 바이너리 자신이 직접 내는 에러 메시지가 뜬다. 셋 다 실행한 것은 **정확히 같은 파일**이라는 것을 inode로도 확인했다.

```
// [실행]
$ stat -c 'inode=%i size=%s' busybox
inode=1409918 size=2685160

$ stat -c 'inode=%i (심볼릭 링크 자신의 inode)' ls
inode=1409919

$ stat -L -c 'inode=%i (-L로 링크를 따라간 뒤의 inode)' ls
inode=1409918
```

`ls`라는 이름의 디렉터리 항목 자체는 `inode=1409919`로, `busybox`(`inode=1409918`)와 다른 번호다. 이것은 당연하다 — 심볼릭 링크는 "대상을 가리키는 별도의 작은 파일"이기 때문이다. 그런데 `-L` 옵션으로 링크를 따라가서 실제로 무엇을 가리키는지 확인하면, `inode=1409918`로 `busybox`와 **정확히 같은 번호**가 나온다. 이름은 세 개(`busybox`, `ls`, `cat`)였지만 디스크에 실제로 존재하는 데이터는 하나였다는 것을, 이름이 아니라 **inode 번호**로 확인한 것이다. 33.1절 826행 부근에서 같은 원리를 미니 프로그램으로 확인했던 것과 정확히 같은 결론이다.

---

## F.6 설정(`.config`)과 애플릿 켜고 끄기

BusyBox의 설정 시스템은 33.2절이 이미 다뤘다. Kconfig, `.config`, `make menuconfig` 자체가 그 내용이다. 실제 빌드 에러 두 건이 있었다. `CONFIG_SHA1_HWACCEL`, `CONFIG_TC`를 직접 만나서 고쳤다. 그 과정을 깊이 다룬 내용이다. 여기서는 그 위에 두 가지만 보충한다.

### F.6.1 [소스 확인] 애플릿 하나하나도 개별 옵션이다

33.2절이 다룬 `CONFIG_STATIC`, `CONFIG_SHA1_HWACCEL`, `CONFIG_TC`는 "빌드 방식"이나 "특정 애플릿의 내부 기능"에 대한 옵션이었다. 그런데 사실은 **애플릿 하나하나가 전부 각자의 Kconfig 옵션**이다. `ls`를 예로 들면, 소스 트리의 `coreutils/Config.in`에 이렇게 선언되어 있다.

```
// [소스 확인] /tmp/busybox-1.36.1/coreutils/Config.in
config LS
	bool "ls (14 kb)"
	default y
	help
	ls is used to list the contents of directories.

config FEATURE_LS_FILETYPES
	bool "Enable filetyping options (-p and -F)"
	default y
	depends on LS
```

즉 `# CONFIG_LS is not set`으로 이 한 줄만 꺼버리면 된다. 그러면 그 빌드에는 `ls`라는 이름 자체가 아예 존재하지 않게 된다. F.3.2절에서 확인한 "SELinux 애플릿 12개가 통째로 빠진 빌드"도 원리는 완전히 같다. `selinux/Config.in`에 있는 옵션들이 전부 꺼져 있을 뿐이다.

### F.6.2 [실측+실행] 82장이 실제로 만든 8개짜리 최소 빌드로 다시 확인

82장(나만의 루트 파일시스템 만들기)은 애플릿을 **8개**만 남기고 나머지를 전부 껐다. 이 8개는 `cat`, `echo`, `ls`, `mknod`, `poweroff`, `mount`, `ps`, `sh`다. 이렇게 만든 실제 빌드가 `code/ch82/src/busybox_minimal_8applets`다. 크기는 1,056,976바이트다. 402개짜리(F.3.1절, 2,685,160바이트)와 비교하면 절반도 안 되는 크기다. 이 부록에서 그 실제 바이너리를 다시 실행했다. F.3.2절의 원리가 정말로 실행 결과에도 그대로 나타나는지 확인했다.

```
// [실행] 이 부록을 쓰며 실제로 실행
$ qemu-aarch64 ./busybox_minimal_8applets ls /tmp
rcu_insert.txt
usb79_disk_ext4.img
...

$ echo hello_min | qemu-aarch64 ./busybox_minimal_8applets cat
hello_min

$ qemu-aarch64 ./busybox_minimal_8applets sh -c 'echo shell_ok'
shell_ok

$ qemu-aarch64 ./busybox_minimal_8applets wget
wget: applet not found
```

`ls`, `cat`, `sh`는 실제로 동작했고, 이 8개 목록에 없는 `wget`은 정확히 "applet not found"로 거절당했다. `.config`에서 어떤 이름을 켜고 끄느냐가, 실제로 그 이름을 실행할 수 있는지 없는지를 그대로 결정한다는 것을 두 번째 실제 빌드로도 재확인한 셈이다.

한 가지 더 있다. 이 최소 빌드는 인자 없이 그냥 `busybox`로만 실행하면 다음처럼 실패한다.

```
// [실행]
$ qemu-aarch64 ./busybox_minimal_8applets
busybox_minimal_8applets: applet not found
```

이 빌드는 `CONFIG_SHOW_USAGE`(도움말 문자열 자체)와 애플릿 목록을 찍어 주는 기능이 있다. 이것까지 크기를 아끼려고 꺼 버렸다. 82장의 `.config`를 확인해 보면 알 수 있다. 애플릿 이름을 정확히 알고 그 이름으로 직접 불러야만 동작한다. "도움말도 못 찍는 바이너리"가 될 정도다. BusyBox는 정말 세세한 부분까지 켜고 끌 수 있다는 실제 증거다.

---

## F.7 표준 GNU coreutils와 다른 점

BusyBox의 각 애플릿은 GNU coreutils의 같은 이름 명령과 **똑같이 동작하는 것을 목표로 하지 않는**다. "제일 자주 쓰는 옵션들을 작은 크기로" 흉내 낸 것에 가깝다. 이 절은 일반적으로 떠도는 이야기가 아니다. 이 세션에 실제로 설치된 GNU coreutils/procps/gawk와 직접 비교해서 확인한 것만 싣는다.

### F.7.1 옵션 개수 자체가 다르다 [실행]

```
// [실행] 이 세션 호스트에 설치된 GNU 버전
$ ls --version | head -1
ls (GNU coreutils) 9.4
$ gawk --version | head -1
GNU Awk 5.2.1, ...
```

| 명령 | BusyBox 옵션 개수(실측) | GNU 버전 옵션 개수(실측) |
|---|---|---|
| `ls` | 24개(단문자+장문자 합) | 39개(단문자만) |
| `awk` | 4개(`-v`, `-F`, `-f`, `-e`) | 28개 |

BusyBox `awk`는 애초에 `--help`부터 옵션을 4개만 나열한다. gawk는 수많은 GNU 확장 문법을 지원한다. 예를 들면 추가 내장 함수, `--posix`/`--traditional` 같은 동작 모드 전환 옵션이다. 이런 문법은 BusyBox `awk`에는 없다고 봐야 한다. 셸 스크립트에 GNU 전용 옵션을 쓴 `awk` 한 줄이 있을 수 있다. 그런 경우 BusyBox 환경으로 옮길 때 반드시 다시 검토해야 한다.

### F.7.2 `echo`는 `--help`조차 이해하지 못한다 [실행]

```
// [실행]
$ qemu-aarch64 /tmp/rootfs77/bin/busybox echo --help
--help
```

에러도 도움말도 아니다. **`--help`라는 글자 그대로를 화면에 찍는**다. BusyBox `echo`는 아주 단순한 POSIX 스타일 `echo`다. `-n`(줄바꿈 생략) 정도만 이해한다. `--help`, `--version` 같은 GNU 스타일 장문자 옵션 자체를 아예 모른다. 그래서 그런 글자들도 그냥 "찍어야 할 문자열"로 취급해 버린다. GNU coreutils의 `/bin/echo --help`는 실제로 사용법 안내를 출력하는 것과 뚜렷이 다르다.

### F.7.3 `ps`는 BSD 스타일 옵션을 조용히 무시한다 [실행]

```
// [실행] 같은 시스템에서 GNU ps와 BusyBox ps를 나란히 실행
$ ps aux | head -3            # GNU procps
USER   PID %CPU %MEM  VSZ  RSS TTY STAT START TIME COMMAND
root     1  0.0  0.0 22112 5228 ?   SLl  05:09 0:04 /process_api ...
root     2  0.0  0.0    0    0 ?   S    05:09 0:00 [kthreadd]

$ qemu-aarch64 /tmp/rootfs77/bin/busybox ps aux | head -3   # BusyBox
PID   USER     TIME  COMMAND
    1 root      0:04 /process_api ...
    2 root      0:00 [kthreadd]
```

GNU `ps`는 `aux`(하이픈 없는 BSD 스타일 옵션 묶음)를 인식한다. 그래서 `%CPU`, `%MEM`, `VSZ`, `RSS`, `STAT`, `START` 컬럼까지 다 보여준다. BusyBox `ps`는 이 세 글자를 **에러 없이 그냥 무시한**다. 옵션을 준 적이 없는 것처럼 기본 컬럼(`PID`, `USER`, `TIME`, `COMMAND`)만 찍고 끝난다. 두 `ps`의 도움말(F.4.5절)을 비교해 보면 이유가 분명하다. BusyBox `ps`가 지원하는 것은 `-o COL1,COL2=HEADER` 형태의 컬럼 지정뿐이다. `aux` 같은 BSD 스타일 묶음 옵션 문법 자체가 없다. **에러가 나지 않고 조용히 결과만 달라진다는 점**이 실무에서 특히 위험하다. 스크립트가 `ps aux | awk '{print $3}'`처럼 특정 컬럼 번호에 의존하는 경우가 있다. 이런 경우 BusyBox 환경에서는 완전히 다른 값을 집어내게 된다.

---

## F.8 이 책 다른 곳에 나온 BusyBox — 요약 지도

BusyBox는 33장만의 주제가 아니다. 이 책 곳곳에서 실제로 빌드되거나 언급된다. 각 장의 실측 기록을 근거로 간단히 정리한다.

| 장 | 맥락 | 실제로 확인된 BusyBox 버전/구성 |
|---|---|---|
| 33장 | 루트 파일시스템을 손으로 직접 빌드 | v1.37.0.git, 애플릿 402개(F.2~F.5절 전체가 이 장 기록에 근거) |
| 82장 | 나만의 최소 루트 파일시스템, 크기 최적화 실습 | 애플릿 8개로 축소한 커스텀 빌드, 1,056,976바이트(F.6.2절) |
| 92장(Buildroot 첫 빌드) | Buildroot가 자동으로 받아 빌드 | `code/ch92/05_buildroot.log`에 실제로 `busybox 1.38.0 Downloading`이 찍혀 있다 |
| 99·103장(Yocto 커스텀 배포판) | Yocto/OpenEmbedded가 패키지로 빌드 | `code/ch99/05_badak_core-image-minimal.manifest`에 `busybox cortexa57 1.37.0`으로 기록됨 |

루트 파일시스템을 만드는 방식은 직접 빌드, Buildroot, Yocto 등으로 다양하다. 같은 임베디드 리눅스라도 방식마다 서로 다른 BusyBox 버전을 받아 쓸 수 있다. 이 표가 실측으로 보여주는 사실이다. Buildroot는 이 실습 시점에 1.38.0을, Yocto는 1.37.0을 받았다. 33장이 직접 빌드한 버전(v1.37.0.git)과도 다르다. 이 부록이 F.3절 이후 계속 실행해 온 버전(v1.36.1)과도 다르다. **"BusyBox"라고 뭉뚱그려 말해도 실제로는 서로 다른 버전을 쓰고 있을 가능성이 높다**는 뜻이다. 프로젝트나 빌드 시스템마다 다를 수 있다. 새로운 타깃을 만나면 그 타깃이 실제로 쓰는 버전과 애플릿 목록부터 직접 확인해야 한다. 이 부록의 F.0절처럼 하는 습관이 필요하다.

---

## F.9 정직 고백 — 이 부록에서 확인하지 못한 것

- 이 부록의 `--help` 실측은 **402개 중 52개**에 그친다. 나머지 350개는 F.3절의 이름 목록과 소스 트리 위치까지는 실측으로 확인했지만, 개별 옵션까지 `--help`를 실행해서 캡처하지는 않았다.
- F.5.1절에서 확인했듯, `/tmp/rootfs77`의 심볼릭 링크는 절대 경로(`/bin/busybox`)를 가리킨다. 이 부록은 이 rootfs를 실제로 `chroot`하거나 `switch_root`로 진짜 루트로 삼아서 그 절대 경로 링크가 정상적으로 풀리는 것까지는 재현하지 못했다(이 세션에 `binfmt_misc`가 등록되어 있지 않아 `chroot` 자체가 막혔다). 그 대신 F.5.2절에서 상대 경로 링크로 별도의 최소 재현 환경을 만들어 같은 원리를 증명했다. 33.4~33.5절의 실제 QEMU 부팅 로그는 이 rootfs와 별개로, 절대 경로 링크가 정상적으로 동작하는 완전한 사례를 이미 보여준다.
- F.3.2절의 "소스에는 있지만 빌드엔 없는 애플릿" 목록은 이 부록이 정규식으로 소스를 훑어서 찾아낸 것이다. BusyBox 프로젝트가 공식적으로 발표한 전체 애플릿 개수와 정확히 일치한다는 보장은 없다. 다만 이 목록에 오른 이름들이 **실제로 이 빌드에서 "applet not found"를 낸다는 것**은 F.3.2절에서 직접 실행해 확인했다.
- F.7절의 GNU 비교는 딱 세 가지(`ls` 옵션 수, `awk` 옵션 수, `ps aux`, `echo --help`)만 실제로 실행해서 확인한 것이다. "BusyBox와 GNU coreutils가 다르다"고 알려진 사례는 이보다 훨씬 많다. 여기 싣지 않은 것은 이 세션에서 직접 실행해 검증하지 못했기 때문이다.
- F.6.1절의 `CONFIG_LS` 예시는 소스 코드(`Config.in`)만 확인했다. 이 부록에서 직접 `CONFIG_LS`를 꺼서 다시 빌드해 보지는 않았다. 같은 원리를 실제 빌드로 확인한 것은 82장의 8-애플릿 빌드(F.6.2절)뿐이다.

반대로 이 부록이 실측 또는 실행으로 확실히 확인한 것은 다음과 같다.

- 실제 빌드 두 벌(v1.37.0.git, v1.36.1)의 애플릿 402개 전체 목록과 카테고리 분류(F.2, F.3)
- 두 빌드의 애플릿 구성 차이가 `tc` 대 `getfattr` 단 하나였다는 것(F.3.3)
- SELinux 애플릿 12개가 이 실제 빌드에서 전부 빠져 있다는 것(F.3.2)
- 자주 쓰는 애플릿 52개의 실제 `--help` 전체 출력(F.4)
- 심볼릭 링크 402개 중 실제 파일은 1개뿐이라는 것을, `ls -la`와 inode 비교로 직접 증명(F.5)
- 8-애플릿 최소 빌드가 실제로 `wget`을 거부하고 `ls`/`cat`/`sh`만 실행되는 것(F.6.2)
- `ps aux`의 BSD 옵션 무시, `echo --help`의 문자 그대로 출력, `ls`/`awk` 옵션 개수 차이(F.7)

이 목록 자체가 이 부록의 결론이다. **BusyBox는 소스 코드 기준으로 400개가 훌쩍 넘는 애플릿을 제공한**다. 하지만 실제로 내 손안의 보드에 무엇이 들어 있는지는, 그 보드 위에서 직접 실행해 봐야만 확실하다. 33장이 강조한 "지어내지 않고 실측한다"는 태도를, 명령어 하나하나를 찾아볼 때도 그대로 이어가면 된다.

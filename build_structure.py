#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
book/chapters/*.md 를 읽어서 VitePress docs/ 구조로 변환한다.
- 파일명을 ASCII 안전한 슬러그로 바꾼다 (ch045.md, appA.md ...)
- 각 페이지에 frontmatter를 추가한다: title, chapterNum/appendix, part,
  prev/next(결정론적 순서), related(본문 상단에서 정규식으로 뽑은 "NN장/NN.NN절" 참조)
- 본문 맨 위의 "# N장 ..." H1 줄은 제거한다 (커스텀 ChapterHero가 대신 그린다)
"""
import os, re, json, shutil

SRC = '/home/claude/book/chapters'
DOCS = '/home/claude/book/webbook/docs'

PARTS = [
    ('0부', '출발선 — 컴퓨터와 리눅스', 1, 3),
    ('1부', '작업장 차리기', 4, 8),
    ('2부', 'Arm 아키텍처 (32/64비트 병행)', 9, 28),
    ('3부', '전원을 켜면 무슨 일이 — 부팅', 29, 34),
    ('4부', '커널의 심장 — 커널 내부 구조', 35, 54),
    ('5부', '하드웨어와 이야기하기 — 드라이버', 55, 79),
    ('6부', '저장 장치와 파일시스템', 80, 82),
    ('7부', '문제를 잡는 기술 — 디버깅', 83, 89),
    ('8부', '시간을 지키는 리눅스 — 실시간', 90, 91),
    ('9부', '나만의 리눅스 만들기 — Yocto', 92, 105),
    ('10부', '커널 커뮤니티의 일원이 되기', 106, 107),
]

def part_of(n):
    for code, title, lo, hi in PARTS:
        if lo <= n <= hi:
            return f'{code} · {title}'
    return ''

chap_re = re.compile(r'^(\d+)_(.+)\.md$')
app_re = re.compile(r'^부록([A-K])_(.+)\.md$')

chapters = {}
appendices = {}
for fn in os.listdir(SRC):
    m = chap_re.match(fn)
    if m:
        chapters[int(m.group(1))] = fn
        continue
    m = app_re.match(fn)
    if m:
        appendices[m.group(1)] = fn
        continue
assert len(chapters) == 107, f"장 개수 이상함: {len(chapters)}"
assert len(appendices) == 11, f"부록 개수 이상함: {len(appendices)}"

_run_re = re.compile(r'(?<!\\)`+')

def _find_dangerous_spans(text):
    """CommonMark 백틱 코드 스팬 짝짓기: 줄바꿈을 포함하고, 그 줄바꿈 직후가
    '<...' 로 시작해 HTML 블록으로 오인되어 문단이 끊기는 위험한 스팬만 찾는다."""
    runs = [(m.start(), m.end(), m.end() - m.start()) for m in _run_re.finditer(text)]
    n = len(runs)
    used = [False] * n
    dangerous = []
    i = 0
    while i < n:
        if used[i]:
            i += 1
            continue
        opener = runs[i]
        j = i + 1
        found = None
        while j < n:
            if not used[j] and runs[j][2] == opener[2]:
                found = j
                break
            j += 1
        if found is None:
            i += 1
            continue
        closer = runs[found]
        used[i] = True
        used[found] = True
        content = text[opener[1]:closer[0]]
        if '\n' in content:
            nl = content.index('\n')
            after = content[nl + 1:].lstrip(' \t')
            if after.startswith('<'):
                dangerous.append((opener[0], closer[1]))
        i = found + 1
    return dangerous

def fix_dangerous_multiline_codespans(text):
    """펜스(```) 바깥에서 위험한 다중 줄 코드 스팬을 찾아 줄바꿈을 공백 하나로
    합친다 (CommonMark에서 코드 스팬 안의 줄바꿈은 어차피 공백으로 렌더링되므로
    의미 변화 없음). VitePress가 Vue SFC로 컴파일할 때 '<...'로 시작하는
    다음 줄을 HTML 블록으로 오인해 파싱이 깨지는 것을 막기 위한 처리다."""
    lines = text.split('\n')
    line_offsets = []
    pos = 0
    for l in lines:
        line_offsets.append(pos)
        pos += len(l) + 1
    in_fence = False
    segments = []
    seg_start = 0
    for idx, l in enumerate(lines):
        if l.strip().startswith('```'):
            line_start = line_offsets[idx]
            if not in_fence:
                segments.append((seg_start, line_start))
            else:
                seg_start = line_start + len(l) + 1
            in_fence = not in_fence
    if not in_fence:
        segments.append((seg_start, len(text)))

    all_spans = []
    for s, e in segments:
        for (cs, ce) in _find_dangerous_spans(text[s:e]):
            all_spans.append((s + cs, s + ce))

    if not all_spans:
        return text, 0

    all_spans.sort()
    out = []
    cursor = 0
    for (s, e) in all_spans:
        out.append(text[cursor:s])
        chunk = text[s:e]
        fixed = re.sub(r'\n[ \t]*', ' ', chunk)
        out.append(fixed)
        cursor = e
    out.append(text[cursor:])
    return ''.join(out), len(all_spans)

_span_in_line_re = re.compile(r'`([^`\n]*)`')

def fix_unescaped_pipes_in_table_cells(text):
    """마크다운 표 행(줄 맨 앞이 '|')에서, 백틱 코드 스팬 안에 이스케이프 안 된
    '|' 가 있으면 표 셀 구분자로 오인되어 표가 깨진다. 그 스팬 안의 '|'만
    '\\|' 로 이스케이프한다 (렌더링 결과는 동일, 표 파싱만 안전해짐)."""
    lines = text.split('\n')
    in_fence = False
    n = 0
    for idx, l in enumerate(lines):
        if l.strip().startswith('```'):
            in_fence = not in_fence
            continue
        if in_fence:
            continue
        if not l.lstrip().startswith('|'):
            continue
        def repl(m):
            nonlocal n
            content = m.group(1)
            new_content, cnt = re.subn(r'(?<!\\)\|', r'\\|', content)
            if cnt:
                n += 1
            return f'`{new_content}`'
        lines[idx] = _span_in_line_re.sub(repl, l)
    return '\n'.join(lines), n

_codegroup_re = re.compile(
    r'```c\n((?:(?!```).)*)\n```\n{1,3}```asm\n((?:(?!```).)*)\n```', re.S
)

def merge_c_asm_code_groups(text):
    """바로 붙어 있는 ```c ... ``` + ```asm ... ``` 쌍을 VitePress
    code-group 탭으로 합친다 (C 코드 / objdump 결과를 탭으로 전환)."""
    n = 0
    def repl(m):
        nonlocal n
        n += 1
        c_code, asm_code = m.group(1), m.group(2)
        return (
            '::: code-group\n\n'
            f'```c [C 코드]\n{c_code}\n```\n\n'
            f'```asm [objdump 결과]\n{asm_code}\n```\n\n'
            ':::'
        )
    out = _codegroup_re.sub(repl, text)
    return out, n

_fence_block_re = re.compile(r'```([a-zA-Z0-9_-]*)\n(.*?)\n```', re.S)

def wrap_measured_logs(text):
    """펜스 코드 블록의 첫 줄에 '실측' 또는 '★' 표시가 있으면(예: 부팅 로그,
    objdump 실측 출력) ::: details 접이식 박스로 감싼다. 이미 code-group으로
    합쳐진 블록(::: code-group 안)은 별도 fence 매칭 대상이 아니므로 건드리지 않는다."""
    n = 0
    def repl(m):
        nonlocal n
        lang, content = m.group(1), m.group(2)
        first_line = content.split('\n', 1)[0]
        if '실측' in first_line or '★' in first_line:
            n += 1
            return (
                '::: details 실측 로그 — 펼쳐서 실제 출력 보기\n\n'
                f'```{lang}\n{content}\n```\n\n'
                ':::'
            )
        return m.group(0)
    out = _fence_block_re.sub(repl, text)
    return out, n

def read(path):
    with open(path, encoding='utf-8') as f:
        text = f.read()
    fixed, n1 = fix_dangerous_multiline_codespans(text)
    fixed, n2 = fix_unescaped_pipes_in_table_cells(fixed)
    fixed, n3 = merge_c_asm_code_groups(fixed)
    fixed, n4 = wrap_measured_logs(fixed)
    if n1 or n2 or n3 or n4:
        print(f"  [fix] {os.path.basename(path)}: 다중줄스팬 {n1}, 미이스케이프파이프 {n2}, code-group {n3}, 실측로그박스 {n4}")
    return fixed

def first_h1(text):
    for line in text.split('\n'):
        s = line.strip()
        if s.startswith('# '):
            return s[2:].strip()
    return None

def yaml_str(s):
    s = s.replace('\\', '\\\\').replace('"', '\\"')
    return f'"{s}"'

REF_RE = re.compile(r'(\d{1,3})(?:\.(\d{1,2}))?\s*(장|절)')

def extract_related(body, self_num, is_appendix=False):
    """본문 상단(첫 '## ' 헤딩 전) 텍스트에서 NN장/NN.NN절 참조를 뽑는다."""
    head = body.split('\n## ', 1)[0]
    found = []
    seen = set()
    for m in REF_RE.finditer(head):
        num = int(m.group(1))
        sub = m.group(2)
        kind = m.group(3)
        if num < 1 or num > 107:
            continue
        if not is_appendix and num == self_num:
            continue  # 자기 자신 절 참조는 제외
        if not is_appendix and num == self_num - 1:
            continue  # 바로 이전 장은 "이전 장" 카드에서 이미 보여준다
        if num not in chapters:
            continue
        key = num
        if key in seen:
            continue
        seen.add(key)
        label = f'{num}장' if not sub else f'{num}.{sub}절'
        title = first_h1(read(os.path.join(SRC, chapters[num]))) or f'{num}장'
        # 제목에서 "NN장 " 접두어 제거
        title = re.sub(r'^\d+장\s*', '', title)
        found.append({'label': label, 'num': num, 'title': title, 'link': f'/chapters/ch{num:03d}'})
        if len(found) >= 8:
            break
    return found

os.makedirs(os.path.join(DOCS, 'chapters'), exist_ok=True)
os.makedirs(os.path.join(DOCS, 'appendix'), exist_ok=True)

sidebar_data = []
nav_flat = []  # 전체 페이지 순서 (이전/다음 계산용) : (slug, title, link)

chap_nums_sorted = sorted(chapters.keys())
for n in chap_nums_sorted:
    fname = chapters[n]
    text = read(os.path.join(SRC, fname))
    h1 = first_h1(text) or fname
    slug = f'ch{n:03d}'
    nav_flat.append({'kind': 'chapter', 'num': n, 'slug': slug, 'title': h1, 'link': f'/chapters/{slug}'})

app_letters = list('ABCDEFGHIJK')
for letter in app_letters:
    fname = appendices[letter]
    text = read(os.path.join(SRC, fname))
    h1 = first_h1(text) or fname
    slug = f'app{letter}'
    nav_flat.append({'kind': 'appendix', 'num': letter, 'slug': slug, 'title': h1, 'link': f'/appendix/{slug}'})

def write_page(idx, dst_dir, slug, text, self_num, title, is_appendix):
    body = text
    # 첫 H1 줄 제거
    lines = body.split('\n')
    if lines and lines[0].strip().startswith('# '):
        lines = lines[1:]
        if lines and lines[0].strip() == '':
            lines = lines[1:]
    body = '\n'.join(lines)

    prev_item = nav_flat[idx - 1] if idx > 0 else None
    next_item = nav_flat[idx + 1] if idx < len(nav_flat) - 1 else None

    related = extract_related(text, self_num if not is_appendix else -1, is_appendix)

    fm = ['---']
    fm.append(f'title: {yaml_str(title)}')
    if is_appendix:
        fm.append(f'appendixLetter: {yaml_str(str(self_num))}')
    else:
        fm.append(f'chapterNum: {self_num}')
        fm.append(f'partLabel: {yaml_str(part_of(self_num))}')
    if prev_item:
        fm.append(f'prevTitle: {yaml_str(prev_item["title"])}')
        fm.append(f'prevLink: {yaml_str(prev_item["link"])}')
    if next_item:
        fm.append(f'nextTitle: {yaml_str(next_item["title"])}')
        fm.append(f'nextLink: {yaml_str(next_item["link"])}')
    if related:
        fm.append('related:')
        for r in related:
            fm.append(f'  - label: {yaml_str(r["label"])}')
            fm.append(f'    title: {yaml_str(r["title"])}')
            fm.append(f'    link: {yaml_str(r["link"])}')
    fm.append('---')
    fm.append('')

    out = '\n'.join(fm) + body
    with open(os.path.join(dst_dir, f'{slug}.md'), 'w', encoding='utf-8') as f:
        f.write(out)

idx = 0
for code, ptitle, lo, hi in PARTS:
    part_items = []
    for n in range(lo, hi + 1):
        fname = chapters[n]
        text = read(os.path.join(SRC, fname))
        h1 = first_h1(text) or fname
        slug = f'ch{n:03d}'
        write_page(idx, os.path.join(DOCS, 'chapters'), slug, text, n, h1, False)
        part_items.append({'text': h1, 'link': f'/chapters/{slug}'})
        idx += 1
    sidebar_data.append({'text': f'{code} · {ptitle}', 'collapsed': True, 'items': part_items})

appendix_items = []
for letter in app_letters:
    fname = appendices[letter]
    text = read(os.path.join(SRC, fname))
    h1 = first_h1(text) or fname
    slug = f'app{letter}'
    write_page(idx, os.path.join(DOCS, 'appendix'), slug, text, letter, h1, True)
    appendix_items.append({'text': h1, 'link': f'/appendix/{slug}'})
    idx += 1

sidebar_data.append({'text': '부록 · 레퍼런스 11종', 'collapsed': True, 'items': appendix_items})

with open('/home/claude/book/webbook/sidebar_data.json', 'w', encoding='utf-8') as f:
    json.dump(sidebar_data, f, ensure_ascii=False, indent=2)

# --- index.md (표지) ---
index_md = """---
layout: home
hero:
  name: "밑바닥부터 올라가는"
  text: "임베디드 리눅스"
  tagline: "ARM 아키텍처부터 커널 내부, 드라이버, Yocto, 첫 패치까지 — 107장 + 부록 11종"
  actions:
    - theme: brand
      text: 1장부터 읽기
      link: /chapters/ch001
    - theme: alt
      text: 전체 목차
      link: /toc
features:
"""
for code, ptitle, lo, hi in PARTS:
    index_md += f'  - title: "{code} · {ptitle}"\n    details: "{lo}~{hi}장"\n    link: "/chapters/ch{lo:03d}"\n'
index_md += '  - title: "부록 A~K"\n    details: "어셈블리·레지스터·U-Boot·BusyBox·SDRAM·Yocto·라이선스·JTAG·용어사전"\n    link: "/appendix/appA"\n'
index_md += '---\n\n<AdSlot name="home" label="표지 광고" />\n'

with open(os.path.join(DOCS, 'index.md'), 'w', encoding='utf-8') as f:
    f.write(index_md)

# --- toc.md (전체 목차) ---
toc_lines = ['# 전체 목차', '', '<AdSlot name="toc" label="목차 광고" />', '']
for code, ptitle, lo, hi in PARTS:
    toc_lines.append(f'## {code} · {ptitle}')
    toc_lines.append('')
    for n in range(lo, hi + 1):
        h1 = first_h1(read(os.path.join(SRC, chapters[n]))) or str(n)
        toc_lines.append(f'- [{h1}](/chapters/ch{n:03d})')
    toc_lines.append('')
toc_lines.append('## 부록 · 레퍼런스 11종')
toc_lines.append('')
for letter in app_letters:
    h1 = first_h1(read(os.path.join(SRC, appendices[letter]))) or letter
    toc_lines.append(f'- [{h1}](/appendix/app{letter})')
with open(os.path.join(DOCS, 'toc.md'), 'w', encoding='utf-8') as f:
    f.write('\n'.join(toc_lines) + '\n')

print(f"복사한 장: {sum(len(p['items']) for p in sidebar_data[:-1])}")
print(f"복사한 부록: {len(appendix_items)}")
print("완료")

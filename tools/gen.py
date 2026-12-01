import json, glob, os, re, collections, datetime, html, sys
sys.path.insert(0, os.path.dirname(__file__))
from gen_data import OWN, EXAMPLES, EXT, FIGMA, PIXELFX, CODEX, ACCOUNT, UMAKER, BLENDER

REPO = sys.argv[1]
SK = os.path.expanduser('~/.claude/skills')

# ---------- 사용 기록 ----------
events = collections.defaultdict(list)          # name -> [date]
cmd_re = re.compile(r'<command-name>/?([\w:.-]+)</command-name>')
def bare(n): return n.strip().lstrip('/').split(':')[-1]
for f in glob.glob(os.path.expanduser('~/.claude/projects/**/*.jsonl'), recursive=True):
    with open(f, errors='ignore') as fh:
        for line in fh:
            if '"Skill"' not in line and 'command-name' not in line: continue
            try: d = json.loads(line)
            except Exception: continue
            ts = (d.get('timestamp') or '')[:10]
            c = (d.get('message') or {}).get('content')
            if isinstance(c, list):
                for b in c:
                    if not isinstance(b, dict): continue
                    if b.get('type') == 'tool_use' and b.get('name') == 'Skill':
                        events[bare((b.get('input') or {}).get('skill', ''))].append(ts)
                    elif b.get('type') == 'text':
                        for m in cmd_re.findall(b.get('text', '')): events[bare(m)].append(ts)
            elif isinstance(c, str) and d.get('type') == 'user':
                for m in cmd_re.findall(c): events[bare(m)].append(ts)
hist = collections.defaultdict(list)
for line in open(os.path.expanduser('~/.claude/history.jsonl'), errors='ignore'):
    try: d = json.loads(line)
    except Exception: continue
    m = re.match(r'\s*/([A-Za-z0-9_:.-]+)', d.get('display', '') or '')
    if not m: continue
    ts = d.get('timestamp')
    ts = datetime.datetime.fromtimestamp(ts/1000).strftime('%Y-%m-%d') if isinstance(ts, (int, float)) else str(ts)[:10]
    hist[bare(m.group(1))].append(ts)

def usage(name):
    ev, hs = [t for t in events.get(name, []) if t], hist.get(name, [])
    n = max(len(ev), len(hs))
    if not n: return None
    return n, max(ev + hs)

# ---------- 행 만들기 ----------
def size_kb(n):
    p = os.path.join(REPO, 'skills', n + '.zip')
    return round(os.path.getsize(p) / 1024) if os.path.exists(p) else None

def esc(s): return html.escape(s, quote=True)

def row(name, desc, cell, prefix='', slash=True):
    u = usage(name)
    if u:
        cnt, last = u
        recent = last >= '2026-11-01'
        ucell = f'<span class="u{" on" if recent else ""}">{last[5:7]}.{last[8:10]}</span><span class="c">{cnt}회</span>'
        sort = (0, '9999' if False else last, cnt)
    else:
        ucell = '<span class="u none">—</span>'
        sort = (1, '', 0)
    shown = (f'<span class="pre">{esc(prefix)}</span>' if prefix else '') + ('/' if slash and not prefix else '') + esc(name)
    data = esc(f'{prefix}{name} {desc}'.lower())
    return sort, name, f'<tr data-q="{data}"><td class="nm"><code>{shown}</code></td><td class="ds">{esc(desc)}</td><td class="us">{ucell}</td><td class="in">{cell}</td></tr>'

def sorted_rows(rows):
    used = sorted([r for r in rows if r[0][0] == 0], key=lambda r: (r[0][1], r[0][2]), reverse=True)
    rest = sorted([r for r in rows if r[0][0] == 1], key=lambda r: r[1])
    return [r[2] for r in used + rest]

def zkb(rel):
    p = os.path.join(REPO, rel)
    return round(os.path.getsize(p) / 1024) if os.path.exists(p) else None
def dl(rel, label='zip'):
    kb = zkb(rel)
    return f'<a class="dl" href="{rel}" download>{DL_ICON}{label} {kb}KB</a>' if kb else ''
INT_DIR = os.path.join(os.path.dirname(REPO.rstrip('/')), 'upleat-skills-internal', 'ext')
INT_URL = 'https://github.com/nameofmin-net/upleat-skills-internal/raw/main/ext'
LOCK_ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="11" width="14" height="10" rx="2"/><path d="M8 11V7a4 4 0 0 1 8 0v4"/></svg>'
def idl(name, label='내부 zip'):
    p = os.path.join(INT_DIR, name + '.zip')
    if not os.path.exists(p): return ''
    kb = round(os.path.getsize(p) / 1024)
    return f'<a class="dl lock" href="{INT_URL}/{name}.zip" title="비공개 저장소 — 초대받은 팀원이 GitHub에 로그인한 상태에서만 받아져요">{LOCK_ICON}{label} {kb}KB</a>'
def src(url, text): return f' <a class="ex" href="{url}" target="_blank" rel="noopener">{esc(text)} ↗</a>'
def nolic(text='라이선스 미표기'): return f'<span class="muted" title="재배포 허용 여부를 확인할 수 없어 올리지 않았어요">{esc(text)}</span>'
DL_ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3v12M7 10l5 5 5-5M4 21h16"/></svg>'

groups = []
# 1 직접 만든
rs = []
for n, d in OWN:
    kb = size_kb(n)
    cell = f'<a class="dl" href="skills/{n}.zip" download>{DL_ICON}zip {kb}KB</a>'
    if n in EXAMPLES: cell += f' <a class="ex" href="{EXAMPLES[n]}" target="_blank" rel="noopener">예시 ↗</a>'
    rs.append(row(n, d, cell))
groups.append(('own', '직접 만든 스킬', 'UPLEAT', 'zip을 받아 ~/.claude/skills/ 에 풀기', None, sorted_rows(rs)))
# 2 개별 설치 외부
rs = []
for n, d, c in EXT:
    z = dl(f'skills/ext/{n}.zip')
    if z:
        cell = z + (src(c[1], c[2]) if c[0] == 'link' else '')
    elif idl(n):
        cell = idl(n) + (src(c[1], c[2]) if c[0] == 'link' else '')
    elif c[0] == 'cmd': cell = nolic() + f'<br><code class="cmd">{esc(c[1])}</code>'
    elif c[0] == 'link': cell = nolic() + src(c[1], c[2])
    else: cell = nolic()
    rs.append(row(n, d, cell))
groups.append(('ext', '개별 설치한 외부 스킬', 'External', '파란 버튼은 라이선스가 확인된 공개 파일, 자물쇠 버튼은 팀 내부용 비공개 파일이에요', None, sorted_rows(rs)))
# 3 Figma
rs = [row(n, d, '<span class="muted">플러그인 zip에 포함</span>', prefix='figma:') for n, d in FIGMA]
groups.append(('figma', 'Figma 공식 플러그인', 'Plugin', None, '/plugin install figma@claude-plugins-official', sorted_rows(rs)))
# 4 pixelfx + codex
rs = [row(n, d, dl('skills/ext/pixelfx.zip') + src('https://github.com/patch-gg/pixelfx', 'GitHub'), prefix='pixelfx:') for n, d in PIXELFX]
groups.append(('pixelfx', 'pixelfx 플러그인', 'Plugin', None, '/plugin marketplace add patch-gg/pixelfx\n/plugin install pixelfx@pixelfx', sorted_rows(rs)))
rs = [row(n, d, '<span class="muted">플러그인 zip에 포함</span>', prefix='codex:') for n, d in CODEX]
PACK = {'codex': 'skills/ext/codex-plugin.zip', 'own': 'skills/upleat-skills-all.zip', 'figma': ('int', 'figma-plugin')}
groups.append(('codex', 'Codex 플러그인 (OpenAI)', 'Plugin', None, '/plugin marketplace add openai/codex-plugin-cc\n/plugin install codex@openai-codex', sorted_rows(rs)))
# 5 Claude 계정
own_names = {n for n, _ in OWN}
rs = []
for n, d in ACCOUNT:
    if n in own_names: cell = '<span class="muted">위 직접 만든 스킬과 같음</span>'
    elif n in ('built-in-browser', 'chrome-browser', 'computer-use'): cell = '<span class="muted">claude.ai 계정에서 켜기 (Anthropic 전용)</span>'
    else: cell = dl(f'skills/ext/{n}.zip') or idl(n) or nolic()
    r = row(n, d, cell, prefix='anthropic-skills:')
    if n in own_names:  # 같은 이름의 로컬 스킬과 사용 기록이 겹치므로 여기선 표시하지 않음
        r = ((1, '', 0), n, re.sub(r'<td class="us">.*?</td>', '<td class="us"><span class="u none">—</span></td>', r[2]))
    rs.append(r)
groups.append(('account', 'Claude 계정 스킬', 'claude.ai', 'claude.ai 계정에서 켠 스킬이 Claude Code로 자동 동기화됨', None, sorted_rows(rs)))
# 6 u-maker
# u-maker(um-*)는 사용자 요청으로 목록에서 뺌 (2026-12-01)
# Blender 스킬 플러그인은 사용자 요청으로 목록에서 뺌 (2026-12-01)

# 목록에 없는 로컬 스킬 경고 (새로 설치한 스킬은 gen_data.py에 추가)
listed = {n for n, _ in OWN} | {n for n, _, _ in EXT} | {n for n, _ in UMAKER} | {'ppt-to-portfolio'}
for n in sorted(os.listdir(SK)):
    if os.path.exists(os.path.join(SK, n, 'SKILL.md')) and n not in listed:
        print('WARN: gen_data.py에 없는 스킬:', n)
# 설치된 개수 대조
own_local = [n for n, _ in OWN]
total = sum(len(g[5]) for g in groups)
used_recent = sum(1 for g in groups for r in g[5] if 'class="u on"' in r)
print('total', total, 'recent', used_recent, {g[0]: len(g[5]) for g in groups})

# ---------- HTML ----------
tb = []
for gid, title, kind, note, cmd, rows in groups:
    how = ''
    if cmd:
        how = f'<span class="how"><code>{esc(cmd).replace(chr(10), "<br>")}</code><button class="copy" type="button" data-copy="{esc(cmd)}">Copy</button></span>'
    elif note:
        how = f'<span class="how note">{esc(note)}</span>'
    if gid in PACK:
        pk = PACK[gid]
        btn = idl(pk[1], '전체 zip (내부)') if isinstance(pk, tuple) else dl(pk, '전체 zip')
        how += f'<span class="how pack">{btn}</span>'
    tb.append(f'''<tbody data-g="{gid}">
<tr class="gh"><th colspan="4" scope="rowgroup"><button class="tg" type="button" aria-expanded="true"><span class="kind">{kind}</span><span class="gt">{esc(title)}</span><span class="gn">{len(rows)}</span><span class="car" aria-hidden="true">−</span></button>{how}</th></tr>
{chr(10).join(rows)}
</tbody>''')
chips = ''.join(f'<button class="chip" type="button" data-f="{g[0]}" aria-pressed="false">{esc(g[1])}<i>{len(g[5])}</i></button>' for g in groups)
all_kb = size_kb('upleat-skills-all')

page = open(os.path.join(os.path.dirname(__file__), 'template.html'), encoding='utf-8').read()
page = (page.replace('{{TBODIES}}', '\n'.join(tb)).replace('{{CHIPS}}', chips).replace('{{TOTAL}}', str(total))
        .replace('{{RECENT}}', f'{used_recent:02d}').replace('{{OWN}}', f'{len(OWN):02d}').replace('{{ALLKB}}', str(all_kb))
        .replace('{{GROUPS}}', f'{len(groups):02d}'))
open(os.path.join(REPO, 'index.html'), 'w', encoding='utf-8').write(page)

# Agent Day 요약 페이지 (Day53, 강사님 v7·v8 형식): 실습 폴더의 01_핵심요약.html을 본문 글자 그대로 옮기고
# 감싸는 태그·class만 사이트 양식으로 바꾼다. 강의 HTML에 내장된 핵심요약은 교안 쪽·검사 명령이 옛 버전이라 쓰지 않는다.
# 전체 지도(AgentAtlas)와 LangChain·LangGraph 비교(overlap)는 강사님 CSS·JS를 그대로 넣어 동작을 유지한다.
# 이전 형식은 build_summaries.py(Day45~49), build_summaries_v6.py(Day50~52). 실행: python3 build_summaries_v7.py
import html
import re
from html.parser import HTMLParser
from pathlib import Path

H = Path(__file__).resolve().parent
CAMP = H.parents[2]
_old = (H / 'build_summaries.py').read_text(encoding='utf-8')   # CSS·EXTRA 정의만 읽는다 (v6와 같은 방식)
_ns = {'__file__': str(H / 'build_summaries.py')}
exec(_old.split('\nDAYS = [')[0], _ns)
CSS, EXTRA = _ns['CSS'], _ns['EXTRA']
SUBJECT = 'AI Agent 엔지니어링 및 서비스 개발'

DAYS = [
    ('20261231', 'Day53', '2026.12.31', 'LangGraph',
     '07_agent/04_agent_engineering/20261231/Day09/mentee/01_핵심요약.html'),
]
EXTRA_V7 = """
/* Day53~ (v7 형식) 전체 지도가 읽히도록 폭을 넓힌다 */
main { max-width: 74rem; }
.blk > p.def { max-width: 50rem; }
.fig > p { max-width: 50rem; }
.fig h3 { font-size: 1.08rem; }
.pair { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 1rem; align-items: start; }
.tip { border-left: 4px solid var(--color-primary); background: var(--color-surface); border-radius: 0 var(--radius-control) var(--radius-control) 0; padding: .7rem 1rem; overflow-wrap: anywhere; }
.fig .tip { background: var(--color-soft); }
.blk, .fig, .code { grid-template-columns: minmax(0, 1fr); }
.code { display: grid; gap: .4rem; min-width: 0; }
.code > b { font-size: .88rem; color: var(--color-muted); }
.fig .sm-stage { width: 100%; max-width: 38rem; margin-inline: auto; text-align: center; }
.links { margin: 0; padding-left: 1.2rem; }
/* 강사님 그림: 밝은 배경 기준으로 만든 색이라 다크 모드에서는 통째로 반전한다 */
.wd { background: #fff; border: 1px solid var(--color-border); border-radius: var(--radius-card); padding: .8rem; min-width: 0; }
.wd section { gap: 3px; }
.wd code { padding: 0; }
:root[data-theme="dark"] .wd { filter: invert(.9) hue-rotate(180deg); border-color: #C9D3E2; }
@media (prefers-color-scheme: dark) { :root:not([data-theme="light"]) .wd { filter: invert(.9) hue-rotate(180deg); border-color: #C9D3E2; } }
@media (max-width: 760px) { .pair { grid-template-columns: 1fr; } .fig { padding: .9rem; } .wd { padding: .5rem; } }
"""


class T(HTMLParser):
    def __init__(s):
        super().__init__()
        s.out = []

    def handle_data(s, d):
        if d.strip():
            s.out.append(re.sub(r'\s+', ' ', d.strip()))


def texts(h):
    p = T()
    p.feed(h)
    return p.out


def code_text(block):
    return '\n'.join(re.findall(r'<span class="src">(.*?)</span></span>', block, flags=re.S))


def take(s, start, tag):
    """start 위치에서 여는 tag의 짝이 닫히는 곳까지의 끝 위치"""
    depth = 0
    for m in re.finditer(rf'<(/?){tag}\b[^>]*>', s[start:]):
        depth += -1 if m.group(1) else 1
        if depth == 0:
            return start + m.end()
    raise ValueError(tag)


def convert(raw):
    c = raw
    c = re.sub(
        r'<div class="code-block"><div class="code-toolbar"><b>(.*?)</b><div>.*?</div></div><pre[^>]*><code>(.*?)</code></pre></div>',
        lambda m: f'<div class="code"><b>{m.group(1)}</b><pre data-copy>{code_text(m.group(2))}</pre></div>', c, flags=re.S)
    c = re.sub(r'<p class="smalltext"><a href="#top".*?</a></p>', '', c, flags=re.S)

    def flow(m):
        body = re.sub(r'<span class="arrow" aria-hidden="true">→</span>', '', m.group(1))
        body = body.replace('<small>', '<span>').replace('</small>', '</span>')
        return f'<div class="flow n{body.count(chr(60) + "div class=" + chr(34) + "node" + chr(34))}">{body}</div>'
    c = re.sub(r'<div class="flow">((?:<div class="node">.*?</div>|<span class="arrow".*?</span>)+)</div>', flow, c, flags=re.S)

    def vflow(m):
        body = re.sub(r'<div class="node"><strong>(.*?)</strong><small>(.*?)</small></div>',
                      r'<div class="sm-stage"><b>\1</b><span>\2</span></div>', m.group(1), flags=re.S)
        return body.replace('<div class="down">', '<div class="sm-down">')
    c = re.sub(r'<div class="vflow">((?:<div class="(?:node|down)">.*?</div>)+)</div>', vflow, c, flags=re.S)

    c = re.sub(r'<section class="card (?:soft)?"><h2>(.*?)</h2>', r'<div class="fig"><h3>\1</h3>', c, flags=re.S)
    c = c.replace('</section>', '</div>')
    return (c.replace('<p class="lead">', '<p class="def">')
             .replace('<div class="callout ">', '<div class="tip">')
             .replace('<div class="cols">', '<div class="pair">')
             .replace('<div class="table-wrap"><table>', '<div class="tw"><table class="tbl">')
             .replace('<ul>', '<ul class="links">'))


for ymd, day, date, title, src_path in DAYS:
    src = (CAMP / src_path).read_text(encoding='utf-8')
    styles = dict(re.findall(r'<style id="([\w-]+)">(.*?)</style>', src, flags=re.S))
    atlas_js = re.search(r'<script>(const AgentAtlas=.*?)</script>', src, flags=re.S).group(1)
    overlap_js = re.search(r'<script>(\s*function overlap\(.*?)</script>', src, flags=re.S).group(1)
    lead = re.search(r'<header class="summary-head">.*?</h1><p>(.*?)</p>', src, flags=re.S).group(1)
    main = src[src.index('<main class="summary-page">'):src.index('</main>')]

    sections, titles, n_text = [], [], 0
    for m in re.finditer(r'<section class="summary-section" id="(s\d)">', main):
        sid, end = m.group(1), take(main, m.start(), 'section')
        raw = main[m.end():end - len('</section>')]
        h2, raw = re.fullmatch(r'<h2>(.*?)</h2>(.*)', raw, flags=re.S).groups()
        widget = ''
        if '<div class="v7-lesson"' in raw:      # 강사님 비교 그림은 태그를 바꾸지 않고 그대로 둔다
            a = raw.index('<div class="v7-lesson"')
            b = take(raw, a, 'div')
            widget, raw = raw[a:b], raw[:a] + '<!--v7-->' + raw[b:]
        body = convert(raw).replace('<div id="summaryAtlas"></div>', '<div class="wd"><div id="summaryAtlas"></div></div>')

        # 검증: 화면 도구(복사·확대 버튼, 줄 번호, 화살표, 목차로)만 빼고 글자와 순서가 원문과 같은지
        want = re.sub(r'<button\b.*?</button>|<span class="ln">.*?</span>|<span class="arrow".*?</span>|<p class="smalltext">.*?</p>', '', raw, flags=re.S)
        want = re.sub(r'<pre[^>]*><code>(.*?)</code></pre>', lambda x: f'<pre>{code_text(x.group(1))}</pre>', want, flags=re.S)
        a, b = texts(want), texts(body)
        assert a == b, (ymd, sid, next(((x, y) for x, y in zip(a, b) if x != y), (len(a), len(b))))
        n_text += len(a) + len(texts(widget))
        left = set(re.findall(r'class="([^"]+)"', body)) - {
            'fig', 'def', 'tip', 'pair', 'tw', 'tbl', 'code', 'links', 'wd', 'sm-stage', 'sm-down', 'node', 'flow n3', 'flow n5'}
        assert not left, (ymd, sid, left)
        assert body.count('<div') == body.count('</div>'), (ymd, sid)

        body = body.replace('<!--v7-->', f'<div class="wd">{widget}</div>')
        num = re.fullmatch(r'(\d+교시) · (.+)', h2)
        name, tag = (num.group(2), f'<span class="tag">{num.group(1)}</span>') if num else (h2, '')
        titles.append((sid, name))
        sections.append(f'<section class="blk" id="{sid}" aria-labelledby="{sid}-h"><div class="blk-h"><div class="blk-t">'
                        f'<h2 id="{sid}-h">{name}</h2>{tag}</div></div>{body}</section>')
    assert len(sections) == main.count('class="summary-section"')
    jump = ''.join(f'<a href="#{i}">{t}</a>' for i, t in titles)
    body = '\n\n'.join(sections)

    page = f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{day} · {html.escape(title, quote=False)}</title>
<link rel="stylesheet" href="/fonts/pretendard/pretendardvariable-dynamic-subset.css">
<style>{CSS.strip()}
{EXTRA.strip()}
{EXTRA_V7.strip()}
</style>
<style>{styles["day09-shared-atlas"].strip()}
{styles["day09-overlap"].strip()}
</style>
</head>
<body>
<main>

<header class="head">
  <p class="eyebrow">{day} · {date} · {SUBJECT}</p>
  <h1>{html.escape(title, quote=False)}</h1>
  <p class="lead">{lead}</p>
  <nav class="jump" aria-label="구역 이동">{jump}</nav>
</header>

{body}

<footer class="foot">
  <p>출처 · 강사님 강의 자료 핵심요약 ({date})</p>
</footer>

</main>
<script>{atlas_js}</script>
<script>{overlap_js}</script>
</body>
</html>
'''
    (H / ymd / 'index.html').write_text(page, encoding='utf-8')
    print(f'{day} ok: 텍스트 노드 {n_text}개 원문과 동일, 구역 {len(titles)}개')

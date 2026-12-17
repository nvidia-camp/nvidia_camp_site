# Agent Day 요약 페이지: 강사님 강의 HTML 안의 핵심요약(SUMMARY_HTML)을 본문 글자 그대로 옮기고,
# 감싸는 태그·class만 사이트 양식(Day34 스타일)으로 바꾼다. 실행: python3 build_summaries.py
import json, re
from html.parser import HTMLParser
from pathlib import Path

H = Path(__file__).parent
CSS = (H.parent / 'llm/20261201/index.html').read_text(encoding='utf-8').split('<style>')[1].split('</style>')[0]
EXTRA = """
.blk > p:not([class]), .blk > p.lead-p { max-width: 50rem; }
.blk > * { min-width: 0; }
.lesson, .def, .bx p { overflow-wrap: anywhere; }
.lesson strong { margin-right: .35rem; }
.tbl td small { display: block; font-size: .8rem; color: var(--color-muted); }
.more ul { columns: 2; padding-left: 1.3rem; margin: 0; font-size: .9rem; }
.more li { margin: .3rem 0; break-inside: avoid; overflow-wrap: anywhere; }
.more .note { margin-top: .6rem; }
/* Day47 전처리 흐름 */
.sm-stage { border: 2px solid var(--color-border); background: var(--color-surface); border-radius: .8rem; padding: .7rem 1rem; display: grid; gap: .15rem; }
.sm-stage b { color: var(--color-heading); }
.sm-stage span { font-size: .92rem; color: var(--color-muted); }
.sm-stage.final { background: var(--color-primary); border-color: var(--color-primary); }
.sm-stage.final b, .sm-stage.final span { color: var(--on-primary); }
.sm-down { text-align: center; color: var(--color-muted); font-weight: 800; line-height: 1; }
.sm-lanes { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: .6rem; }
.sm-lane { border: 1px solid var(--color-border); background: var(--color-surface); border-radius: .8rem; padding: .8rem .95rem; display: grid; gap: .5rem; align-content: start; }
.sm-lane p { font-size: .92rem; }
.sm-res { border-top: 1px dashed var(--color-border); padding-top: .5rem; font-size: .88rem; line-height: 1.9; }
.sm-res b { display: block; color: var(--out-fg); }
.sm-note { font-size: .92rem; }
.sm-note b { color: var(--color-heading); }
@media (max-width: 760px) { .sm-lanes { grid-template-columns: 1fr; } .more ul { columns: 1; } }
"""

DAYS = [('20261218', 'Day45', '2026.12.18'), ('20261221', 'Day46', '2026.12.21'), ('20261222', 'Day47', '2026.12.22')]
SUBJECT = 'AI Agent 엔지니어링 및 서비스 개발'


class T(HTMLParser):
    def __init__(s):
        super().__init__(); s.out = []
    def handle_data(s, d):
        if d.strip(): s.out.append(re.sub(r'\s+', ' ', d.strip()))


def texts(h):
    p = T(); p.feed(h); return p.out


for ymd, day, date in DAYS:
    D = H / ymd
    src = (D / 'lecture/index.html').read_text(encoding='utf-8')
    k = 'const SUMMARY_HTML='
    assert src.count(k) == 1
    doc, _ = json.JSONDecoder().raw_decode(src, src.index(k) + len(k))
    top = re.search(r'<header class="review-top"><div><div class="tag">(.*?)</div><h1>(.*?)</h1><p>(.*?)</p></div>', doc)
    raw = doc.split('<main>')[1].split('</main>')[0]

    body = raw
    # id가 없는 구역에는 이동 링크용 id를 붙인다
    k_ = iter(range(1, 99))
    body = re.sub(r'<section class="sheet">', lambda m: f'<section class="sheet" id="review-x{next(k_)}">', body)
    # 구역 제목줄: 번호 span + h2 → 사이트 blk-h (h2 뒤에 번호 tag)
    body, n = re.subn(r'<section class="sheet" id="([\w-]+)">\s*<div class="sheet-heading"><span class="sheet-number">(.*?)</span><h2>(.*?)</h2></div>',
                      r'<section class="blk" id="\1" aria-labelledby="\1-h"><div class="blk-h"><div class="blk-t"><h2 id="\1-h">\3</h2><span class="tag">\2</span></div></div>', body)
    assert n == raw.count('<section'), (ymd, n)
    body = (body.replace('<p class="definition">', '<p class="def">')
                .replace('<div class="two-col">', '<div class="box2">')
                .replace('<div class="inline-def">', '<div class="bx">')
                .replace('<div class="table-wrap">', '<div class="tw">')
                .replace('<table class="compact-table summary-docs">', '<table class="tbl">')
                .replace('<table class="compact-table">', '<table class="tbl">')
                .replace('<div class="tw"><table>', '<div class="tw"><table class="tbl">')
                .replace('<details class="review-sources">', '<details class="more">')
                .replace('<details class="sheet">', '<details class="more">')
                .replace('<p class="review-note">', '<p class="note">')
                .replace('<p class="">', '<p>')
                .replace('<div class="summary-stage final">', '<div class="sm-stage final">')
                .replace('<div class="summary-stage">', '<div class="sm-stage">')
                .replace('<div class="summary-down" aria-hidden="true">', '<div class="sm-down" aria-hidden="true">')
                .replace('<div class="summary-lanes">', '<div class="sm-lanes">')
                .replace('<div class="summary-lane">', '<div class="sm-lane">')
                .replace('<div class="lane-result">', '<div class="sm-res">')
                .replace('<p class="summary-note">', '<p class="sm-note">'))
    body = re.sub(r'<details class="more">(<summary>.*?</summary>)', r'<details class="more">\1<div class="more-b">', body)
    body = body.replace('</details>', '</div></details>')
    left = set(re.findall(r'class="([^"]+)"', body)) - {
        'blk', 'blk-h', 'blk-t', 'tag', 'def', 'box2', 'bx', 'tw', 'tbl', 'lesson', 'more', 'more-b', 'note',
        'sm-stage', 'sm-stage final', 'sm-down', 'sm-lanes', 'sm-lane', 'sm-res', 'sm-note'}
    assert not left, (ymd, left)

    titles = re.findall(r'<h2 id="([\w-]+)-h">(.*?)</h2>', body)
    jump = ''.join(f'<a href="#{i}">{t}</a>' for i, t in titles)
    h1, lead = top.group(2), top.group(3)

    page = f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{day} · {h1}</title>
<link rel="stylesheet" href="/fonts/pretendard/pretendardvariable-dynamic-subset.css">
<style>{CSS.strip()}
{EXTRA.strip()}
</style>
</head>
<body>
<main>

<header class="head">
  <p class="eyebrow">{day} · {date} · {SUBJECT}</p>
  <h1>{h1}</h1>
  <p class="lead">{lead}</p>
  <nav class="jump" aria-label="구역 이동">{jump}</nav>
</header>

{body}

<footer class="foot">
  <p>출처 · 강사님 강의 자료 핵심요약 ({date})</p>
</footer>

</main>
</body>
</html>
'''
    (D / 'index.html').write_text(page, encoding='utf-8')

    # 검증: 원본 핵심요약과 페이지 본문의 글자(텍스트 노드 순서)가 같은지. 구역 번호는 제목 뒤로 옮겼으므로 따로 비교
    nums = re.findall(r'<span class="sheet-number">(.*?)</span>', raw)
    def split(ts, nums=nums):
        rest, found, want = [], [], list(nums)
        for t in ts:
            if want and t == want[0]:
                found.append(want.pop(0))
            else:
                rest.append(t)
        return rest, found
    a, b = texts(raw), texts(body)
    ra, na = split(a)
    rb, nb = split(b)
    assert ra == rb, (ymd, next((x, y) for x, y in zip(ra, rb) if x != y))
    assert na == nb == nums, (ymd, na, nb)
    assert texts(f'<p>{lead}</p>') == texts(top.group(0))[2:], ymd
    print(f'{day} ok: 텍스트 노드 {len(ra)}개·구역 번호 {len(nums)}개 원문과 동일, 구역 {len(titles)}개')

# Agent Day 요약 페이지 (Day50~, 강사님 v6 형식): 강의 HTML 안의 핵심요약(SUMMARY_HTML)을 본문 글자 그대로 옮기고,
# 감싸는 태그·class만 사이트 양식으로 바꾼다. v6 형식은 교시별 h2 + 질문 p + details + 쪽별 article 구조다.
# 이전 형식(Day45~49)은 build_summaries.py. 실행: python3 build_summaries_v6.py
import html
import json
import re
from html.parser import HTMLParser
from pathlib import Path

H = Path(__file__).parent
# build_summaries.py는 import하면 Day45~49를 다시 만든다(수동 수정이 있는 Day49를 덮어씀).
# 그래서 DAYS 앞부분(CSS·EXTRA·T 정의)만 읽어 쓴다.
_old = (H / 'build_summaries.py').read_text(encoding='utf-8')
_ns = {'__file__': str(H / 'build_summaries.py')}
exec(_old.split('\nDAYS = [')[0], _ns)
CSS, EXTRA = _ns['CSS'], _ns['EXTRA']
SUBJECT = 'AI Agent 엔지니어링 및 서비스 개발'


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

DAYS = [
    ('20261228', 'Day50', '2026.12.28', 'ML & DNN'),
]
EXTRA_V6 = """
/* Day50~ (v6 형식) 쪽별 카드 */
.recap-card p { font-size: .92rem; }
.recap-card small { display: block; font-size: .86rem; color: var(--color-muted); border-top: 1px dashed var(--color-border); padding-top: .5rem; }
"""

for ymd, day, date, title in DAYS:
    D = H / ymd
    src = (D / 'lecture/index.html').read_text(encoding='utf-8')
    k = 'const SUMMARY_HTML='
    assert src.count(k) == 1
    doc, _ = json.JSONDecoder().raw_decode(src, src.index(k) + len(k))
    raw = doc.split('</style>', 1)[1]
    raw = re.sub(r'<button[^>]*>.*?</button>', '', raw)  # 인쇄 버튼(화면 도구)은 옮기지 않는다
    head, rest = raw.split('<h2>', 1)
    top = re.fullmatch(r'<small>(.*?)</small><h1>(.*?)</h1><p>(.*?)</p>', head, flags=re.S)
    assert top, head[:200]
    h1, lead = top.group(2), top.group(3)
    # 강사님 자료의 회차 표기(예: "Day 06 v6 · ")는 사이트의 Day 번호와 달라 뺀다 (사용자 요청 2026-12-28)
    h1 = re.sub(r'^Day \d+(?: v\d+)? · ', '', h1)
    assert not re.search(r'Day \d', h1), h1
    # 페이지 제목(홈 카드에도 쓰임)은 DAYS의 제목을 쓴다. Day50은 강의 표지의 "ML & DNN" (사용자 지정 2026-12-28)
    h1 = html.escape(title, quote=False)

    parts = re.split(r'<h2>(.*?)</h2>', '<h2>' + rest)[1:]
    sections, titles = [], []
    for n, (h2, content) in enumerate(zip(parts[0::2], parts[1::2]), 1):
        num, name = re.fullmatch(r'(\d+교시)\u3000(.+)', h2).groups()
        sid = f'review-p{n}'
        titles.append((sid, name))
        c = content
        c = re.sub(r'<p><b>(.*?)</b></p>', r'<p class="def"><b>\1</b></p>', c)
        c = re.sub(r'<details><summary>(.*?)</summary>(.*?)</details>',
                   r'<details class="more"><summary>\1</summary><div class="more-b"><p>\2</p></div></details>', c, flags=re.S)
        c = c.replace('<article>', '<article class="recap-card">')
        c = re.sub(r'((?:<article class="recap-card">.*?</article>)+)', r'<div class="recap-grid">\1</div>', c, flags=re.S)
        sections.append(
            f'<section class="blk" id="{sid}" aria-labelledby="{sid}-h"><div class="blk-h"><div class="blk-t">'
            f'<h2 id="{sid}-h">{name}</h2><span class="tag">{num}</span></div></div>{c}</section>')
    body = '\n\n'.join(sections)
    left = set(re.findall(r'class="([^"]+)"', body)) - {
        'blk', 'blk-h', 'blk-t', 'tag', 'def', 'more', 'more-b', 'recap-grid', 'recap-card'}
    assert not left, (ymd, left)
    jump = ''.join(f'<a href="#{i}">{t}</a>' for i, t in titles)

    page = f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{day} · {h1}</title>
<link rel="stylesheet" href="/fonts/pretendard/pretendardvariable-dynamic-subset.css">
<style>{CSS.strip()}
{EXTRA.strip()}
{EXTRA_V6.strip()}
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

    # 검증: 원본 핵심요약 본문(h2 이후)과 페이지 본문의 글자(텍스트 노드 순서)가 같은지.
    # 교시 제목 "N교시　이름"은 페이지에서 이름 + 교시 태그로 나뉘므로 나눈 형태로 비교한다.
    want = texts(re.sub(r'<h2>(\d+교시)\u3000(.+?)</h2>', r'<h2>\2</h2><span>\1</span>', '<h2>' + rest))
    got = texts(body)
    assert want == got, (ymd, next(((x, y) for x, y in zip(want, got) if x != y), (len(want), len(got))))
    assert texts(f'<p>{lead}</p>') == texts(f'<p>{top.group(3)}</p>')
    print(f'{day} ok: 텍스트 노드 {len(got)}개 원문과 동일, 교시 {len(titles)}개')

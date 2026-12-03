# Day34 요약 페이지: 강사님 강의 HTML의 핵심요약(SUMMARY_SECTIONS)을 본문 글자 그대로 옮기고,
# 감싸는 태그·class만 사이트 양식(Day32·33 스타일)으로 바꾼다. 실행: python3 build.py
import html, json, re
from html.parser import HTMLParser
from pathlib import Path

H = Path(__file__).parent
src = (H / 'lecture/index.html').read_text(encoding='utf-8')
raw = json.loads(re.search(r'const SUMMARY_SECTIONS=(".*?");\n', src).group(1))
css = (H.parent / '20261201/index.html').read_text(encoding='utf-8').split('<style>')[1].split('</style>')[0]

body = raw
# 첫 구역에는 id가 없어 이동 링크용 id를 붙인다
body = body.replace('<section class="sheet"><div class="sheet-heading">', '<section class="sheet" id="review-1"><div class="sheet-heading">', 1)
# 제목줄: 번호 span + h2 → 사이트 blk-h (h2 뒤에 번호 tag)
body = re.sub(r'<section class="sheet" id="(review-\d+)"><div class="sheet-heading"><span class="sheet-number">(\d+)</span><h2>(.*?)</h2></div>',
              r'<section class="blk" id="\1" aria-labelledby="\1-h"><div class="blk-h"><div class="blk-t"><h2 id="\1-h">\3</h2><span class="tag">\2</span></div></div>', body)
body = (body.replace('<p class="definition">', '<p class="def">')
            .replace('<div class="two-col">', '<div class="box2">')
            .replace('<div class="inline-def">', '<div class="bx">'))
assert 'sheet' not in body and 'definition' not in body and 'inline-def' not in body

titles = re.findall(r'<h2 id="(review-\d+)-h">(.*?)</h2>', body)
jump = ''.join(f'<a href="#{i}">{t}</a>' for i, t in titles)

page = f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Day34 · AI Agent Engineering Review &amp; Team Project Management</title>
<link rel="stylesheet" href="/fonts/pretendard/pretendardvariable-dynamic-subset.css">
<style>{css.strip()}
.blk > p:not([class]) {{ max-width: 50rem; }}
.blk > * {{ min-width: 0; }}
.lesson, .def, .bx p {{ overflow-wrap: anywhere; }}
</style>
</head>
<body>
<main>

<header class="head">
  <p class="eyebrow">Day34 · 2026.12.03 · 생성형 AI·LLM 및 RAG 엔지니어링</p>
  <h1>AI Agent Engineering Review &amp; Team Project Management</h1>
  <nav class="jump" aria-label="구역 이동">{jump}</nav>
</header>

{body}

<footer class="foot">
  <p>출처 · 강사님 강의 자료 핵심요약 (2026.12.03)</p>
</footer>

</main>
</body>
</html>
'''
(H / 'index.html').write_text(page, encoding='utf-8')


# 검증: 원본 핵심요약과 페이지 본문의 글자(텍스트 노드 순서)가 같은지 확인
class T(HTMLParser):
    def __init__(s):
        super().__init__(); s.out = []
    def handle_data(s, d):
        if d.strip(): s.out.append(d.strip())

def texts(h):
    p = T(); p.feed(h); return p.out

def norm(ts):  # 번호 tag가 제목 앞에서 뒤로 옮겨졌으므로 번호를 빼고 비교, 번호는 따로 비교
    return [t for t in ts if not re.fullmatch(r'\d{2}', t)], [t for t in ts if re.fullmatch(r'\d{2}', t)]

a, b = norm(texts(raw)), norm(texts(body))
assert a == b, 'body text differs'
print(f'ok: 텍스트 노드 {len(a[0])}개·번호 {len(a[1])}개 원문과 동일, 구역 {len(titles)}개')

"""내용 페이지 복사: pages/의 요약·가이드·강의 HTML을 public/에 옮기며 메뉴·글꼴·통계를 끼운다."""
import html
import posixpath
import re
import shutil

from .config import FILES, HERE, HIDDEN_CHEATSHEETS, ICON_DL, PUBLIC, RELEASE, SETUP, web
from .fonts import unify_fonts
from .nav import ANALYTICS, DOWNLOAD_MARK, THEME_MARK, add_copy, add_theme, add_totop, link_old_copy_buttons


# 사이트 안 다른 페이지로 가는 링크는 data-site를 붙여 두면 살린다
LOCAL_LINK = re.compile(r'<a\s(?![^>]*data-site)[^>]*href="(?!https?:|#|mailto:|data:)[^"]*"[^>]*>(.*?)</a>', re.S)


SCRIPT_BLOCK = re.compile(r"(<script\b.*?</script>)", re.S | re.I)


def strip_local_links(text):
    """<script> 밖의 상대 링크만 글자로 바꾼다. 스크립트 안의 HTML 문자열은 그대로 둔다."""
    parts = SCRIPT_BLOCK.split(text)
    count = 0
    for i in range(0, len(parts), 2):
        parts[i], n = LOCAL_LINK.subn(r"<span>\1</span>", parts[i])
        count += n
    return "".join(parts), count


HIDDEN_LINK = re.compile(r'<a\b[^>]*\bhref="([^"#]*)(#[^"]*)?"[^>]*>(.*?)</a>', re.S)


def strip_hidden_links(text, dest):
    """--release에서만: 공개 전 설치 가이드·참고 문서로 가는 링크를 글자로 바꾼다 (라이브에서 404가 나지 않게)."""
    if not RELEASE:
        return text, 0
    hidden = {f"setup/{k}" for k, v in SETUP.items() if not v[4]}
    hidden |= {f"cheatsheet/{k}" for k in HIDDEN_CHEATSHEETS}

    def repl(m):
        href = m.group(1)
        if not href or "://" in href or href.startswith(("mailto:", "/")):
            return m.group(0)
        target = posixpath.normpath(posixpath.join(dest, href)).strip("/")
        if any(target == h or target.startswith(h + "/") for h in hidden):
            return f"<span>{m.group(3)}</span>"
        return m.group(0)

    parts = SCRIPT_BLOCK.split(text)
    for i in range(0, len(parts), 2):
        parts[i] = HIDDEN_LINK.sub(repl, parts[i])
    new = "".join(parts)
    return new, len(HIDDEN_LINK.findall(text)) - len(HIDDEN_LINK.findall(new))


def download_name(text):
    """받는 파일 이름: 페이지 <title>에서 · ( ) 공백을 _로. 예: Day10_최적화와_규제.html"""
    m = re.search(r"<title>(.*?)</title>", text, re.S)
    name = html.unescape(m.group(1)) if m else "page"
    name = re.sub(r"[\\/:*?\"<>|·()\[\]–—|-]+", " ", name)
    name = re.sub(r"\s+", "_", name.strip())[:60].strip("_")
    return f"{name}.html"


# 강사님 강의 HTML의 회차 표기(예: "DAY 06", "Day 06 v6")는 사이트의 Day 번호와 달라 화면용(view.html·제목)에서만 바꾼다.
# 띄어 쓴 표기만 바꾸고 "Day06/mentee", "day06.local.env" 같은 실제 폴더·파일 이름은 그대로 둔다. download.html은 원본 그대로.
# 이 날짜부터 적용 (사용자 요청 2026-12-28, Day50부터)
RELABEL_FROM = "20261228"


def relabel_day(text, n):
    """'DAY 06' → 'DAY 50', 'Day 06' → 'Day50' (n: 사이트 Day 번호 문자열)"""
    text = re.sub(r"\bDAY 0?\d{1,2}\b", f"DAY {n}", text)
    return re.sub(r"\bDay 0?\d{1,2}\b", f"Day{n}", text)


# 강의 HTML에 base64로 들어 있는 첨부(실습 ZIP). 이보다 크면 화면용에서 비우고 버튼을 누를 때 download.html에서 읽는다.
KIT_LIMIT = 5_000_000
KIT_BLOCK = re.compile(r'<script type="application/octet-stream" id="([^"]+)">([^<]*)</script>')


def defer_kit(view):
    """큰 첨부를 view.html에서 비우고 web/lecture-kit.js를 붙인다. 첨부가 없거나 작으면 그대로 둔다."""
    m = KIT_BLOCK.search(view)
    if not m or len(m.group(2)) < KIT_LIMIT:
        return view
    assert "function downloadKit()" in view and "function toast(" in view, "첨부 받기 함수가 없음"
    slot = f'<script type="application/octet-stream" id="{m.group(1)}" data-kit></script>'
    return view[:m.start()] + slot + f"<script>\n{web('lecture-kit.js')}</script>" + view[m.end():]


def copy_lecture(src, dest, nav, tools=False, day=None):
    """강사님 강의 HTML: 원본은 손대지 않고 download.html로 두고(받기용), 글꼴만 Pretendard로 바꾼 view.html을 사이트 메뉴 아래 화면 전체에 띄운다.
    (강의 HTML은 자체 고정 머리·아래 막대가 있어 메뉴를 끼워 넣으면 겹친다)
    day: (사이트 Day 번호, 날짜 폴더). RELABEL_FROM 이후 날짜면 화면용에서 강사님 회차 표기를 사이트 Day 번호로 바꾼다.
    tools: 스크롤 문서(실습 안내서 등)면 view.html에도 사이트의 맨 위로 버튼·복사 아이콘을 단다.
           src 폴더에 site.css가 있으면 화면용 색 맞춤으로 <head> 끝에 붙인다(인쇄는 원본 색)."""
    original = (src / "index.html").read_text(encoding="utf-8")
    shown = relabel_day(original, day[0]) if day and day[1][:8] >= RELABEL_FROM else original
    m = re.search(r"<title>(.*?)</title>", shown, re.S)
    title = m.group(1).strip() if m else "강의 자료"
    link = (f'<a class="cn-ico cn-dl" href="download.html" download="{html.escape(download_name(shown))}" '
            f'data-tip="HTML 파일 하나로 받기 (인터넷 없이 열림)" aria-label="HTML 파일 하나로 받기">{ICON_DL}</a>')
    page = f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<style>html,body{{margin:0;height:100%}}body{{display:flex;flex-direction:column;height:100dvh;background:#fff}}
.lecture-frame{{flex:1;width:100%;border:0;display:block}}</style>
{ANALYTICS}
</head>
<body>{nav.replace(DOWNLOAD_MARK, link).replace(THEME_MARK, "")}<iframe class="lecture-frame" src="view.html" title="{title}"></iframe></body>
</html>
"""
    out = PUBLIC / dest
    out.mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(page, encoding="utf-8")
    (out / "download.html").write_text(original, encoding="utf-8")   # 받기용: 강의 원본 그대로
    view = unify_fonts(shown, dest, lecture=True)   # 사이트 화면용: 본문만 Pretendard(96%)
    if tools:
        css = src / "site.css"
        if css.exists():
            block = "<style>\n@media screen{\n" + css.read_text(encoding="utf-8") + "}\n</style>\n"
            view, n = re.subn(r"</head>", lambda m: block + "</head>", view, count=1, flags=re.I)
            assert n == 1, f"<head> 없음: {src}"
        view = add_totop(add_copy(link_old_copy_buttons(view)), False)
    (out / "view.html").write_text(defer_kit(view), encoding="utf-8")
    print(f"  /{dest}/ ← {src.relative_to(HERE)} (download.html 원본 + view.html 글꼴만 Pretendard)")


def copy_page(src, dest, nav, top="", totop=False):
    """top: 요약 제목 아래에 끼울 블록(자료 줄 + 강의 목차). 사이트 화면에만 넣고 download.html 원본에는 넣지 않는다.
    totop: 오른쪽 아래 맨 위로 버튼을 넣는다(사이트 화면에만). 강의 요약·치트시트·설치 가이드 모두."""
    original = (src / "index.html").read_text(encoding="utf-8")
    original, n_hidden = strip_hidden_links(original, dest)
    text, n_links = strip_local_links(original)
    if top:
        text = insert_after_title(text, top)
    link = (f'<a class="cn-ico cn-dl" href="download.html" download="{html.escape(download_name(original))}" '
            f'data-tip="HTML 파일 하나로 받기 (인터넷 없이 열림)" aria-label="HTML 파일 하나로 받기">{ICON_DL}</a>')
    nav = nav.replace(DOWNLOAD_MARK, link)
    text = unify_fonts(text, dest)
    text, nav = add_theme(text, nav, "prefers-color-scheme" in original)   # 끼운 목차 블록의 CSS가 아니라 원본 기준
    if totop:
        text = add_totop(text, "prefers-color-scheme" in original)
    text = add_copy(link_old_copy_buttons(text))   # 모든 페이지의 복사 버튼을 같은 아이콘으로
    text, n_body = re.subn(r"(<body[^>]*>)", lambda m: m.group(1) + nav + ANALYTICS, text, count=1)
    assert n_body == 1, f"<body> 없음: {src}"
    out = PUBLIC / dest
    out.mkdir(parents=True, exist_ok=True)
    (out / "index.html").write_text(text, encoding="utf-8")
    (out / "download.html").write_text(original, encoding="utf-8")   # 사이트 메뉴·통계 없는 원본
    for name in FILES.get(dest, []):
        shutil.copy2(src / name, out / name)
    note = f" (사이트에 없는 링크 {n_links}개를 글자로)" if n_links else ""
    note += f" (공개 전 가이드 링크 {n_hidden}개를 글자로)" if n_hidden else ""
    print(f"  /{dest}/ ← {src.relative_to(HERE)}{note}")


def insert_after_title(text, block):
    """요약 페이지의 제목 머리(<h1>을 감싼 <header>) 바로 뒤에 넣는다. 머리가 없으면 </h1> 뒤."""
    m = re.search(r"<h1\b", text)
    assert m, "<h1> 없음"
    end = text.find("</header>", m.end())
    nxt = min([i for i in (text.find("<section", m.end()), text.find("<h2", m.end())) if i != -1], default=len(text))
    if end != -1 and end < nxt:
        # 머리 안쪽 끝(제목과 같은 폭의 감싸개 안)에 넣는다: <header><div class="wrap">…</div></header>이면 그 </div> 앞
        inner = text[m.end():end].rstrip()
        before = text[text.rfind("<header", 0, m.start()):m.start()]
        wrapped = before.count("<div") - before.count("</div>") > 0      # 제목이 머리 안의 <div> 감싸개 속에 있다
        at = m.end() + len(inner) - len("</div>") if wrapped and inner.endswith("</div>") else end
    else:
        at = text.find("</h1>", m.end()) + len("</h1>")
    light = "" if "prefers-color-scheme" in text else " lt-light"   # 다크 모드가 없는 요약은 블록도 밝게 둔다
    return text[:at] + f'\n<div class="lt-top{light}">{block}</div>\n' + text[at:]

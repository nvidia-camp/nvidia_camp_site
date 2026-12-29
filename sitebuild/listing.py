"""목록 페이지: 홈, 과목 페이지, 요약 전 강의 목차 페이지."""
import html

from .config import COMMON_GROUPS, DAY_SUBPAGES, HERE, ICON_ARROW, ICON_VIEW, PAGES, PRACTICE, PROJECTS, RELEASE, SITE_NAME, SUBJECT_SEMESTER, SUBJECTS, TODAY, TRACKS_BY_SUBJECT, chapter_order, has_all, refs_of, setup_items, web
from .tree import day_top, read_tree
from .data import PLANNED_TITLES, day_title, has_page, image_data, md, page_h1
from .nav import ANALYTICS, DOWNLOAD_MARK, THEME_BTN, THEME_HEAD, THEME_MARK, nav_html


# ── 목록 페이지 (홈, 과목) ───────────────────────────────────────────────
# 이 저장소에서 그린 아이콘: 두 테마 모두에서 보이는 색이라 다크 모드 흰 받침을 깔지 않는다
OWN_ICONS = {"code.svg", "terminal.svg", "path.svg", "career.svg"}
# 어두운 배경에서 안 보이는 로고 → 공식 다크 버전 (출처는 assets/logos/README.md)
DARK_LOGOS = {"ollama.png": "ollama-dark.png"}


PAGE_CSS = "\n" + web("list.css")



def day_range(ds):
    """과목·트랙의 Day 범위. 같은 날 두 번째 회차 표시(-2)는 뺀다: Day9–11, 하루짜리는 Day49"""
    a, b = ds[0]["n"].split("-")[0], ds[-1]["n"].split("-")[0]
    return f"Day{a}" if a == b else f"Day{a}–{b}"


# 과목·트랙 번호(챕터): 1학기(01~06)에서 이어 2학기 트랙(07~10)·프로젝트(11)까지 순서대로 매긴다
CHAPTER = {key: i for i, key in enumerate(chapter_order(), 1)}


def build_units(days, today):
    """홈·목록에 보여 줄 단위(1학기 과목 + 2학기 트랙)를 만든다.
    반환: (started_units, track_pages) — track_pages는 전용 날짜 목록 페이지를 생성할 트랙 단위 목록."""
    started, track_pages = [], []
    for name, (key, _) in SUBJECTS.items():
        ds = [d for d in days if d["subject"] == name]
        if not key or not ds:
            continue
        sem = SUBJECT_SEMESTER.get(key, 1)
        tracks = TRACKS_BY_SUBJECT.get(key)
        if not tracks:
            unit = {
                "key": key, "subject_key": key, "short": ds[0]["short"], "title": ds[0]["subject"],
                "href": f"{key}/", "days": ds, "semester": sem, "is_track": False,
                "is_project": key in PROJECTS, "has_summary": key not in PROJECTS,
                "all_href": f"{key}/" if has_all(key) else None,
                "all_title": page_h1(PAGES / key / "all") if has_all(key) else f'{ds[0]["short"]} {len(ds)}일 종합',
            }
            if ds[0]["date"] <= today or (not RELEASE and any(d["src"] or d["tree"] or d["lecture"] for d in ds)):
                started.append(unit)
            continue
        for tr in tracks:
            tkey = f'{key}/{tr["id"]}'
            tds = [d for d in ds if d["track"] == tkey]
            if not tds:
                continue
            all_path = tr.get("all_path")
            has_all_page = bool(all_path and has_all(key))
            unit = {
                "key": tkey, "subject_key": key, "short": tr["short"], "title": tr["name"],
                "href": all_path if has_all_page else f"{tkey}/", "days": tds, "semester": sem,
                "is_track": True, "is_project": False, "has_summary": tr.get("has_summary", True),
                "all_href": all_path if has_all_page else None,
                "all_title": tr.get("all_title") or f'{tr["short"]} {len(tds)}일 종합',
            }
            ready = tds[0]["date"] <= today or (not RELEASE and any(d["src"] or d["tree"] or d["lecture"] for d in tds))
            if ready:
                started.append(unit)
            if not has_all_page and (ready or any(d["src"] or d["tree"] for d in tds)):
                track_pages.append(unit)
    return started, track_pages


def list_page(title, body, nav="", up=""):
    return f"""<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<link rel="stylesheet" href="{up}fonts/pretendard/pretendardvariable-dynamic-subset.css">
<style>{PAGE_CSS}</style>
{THEME_HEAD}
{ANALYTICS}
</head>
<body>{nav.replace(THEME_MARK, THEME_BTN)}
<main>
{body}
</main>
</body>
</html>
"""


def day_links(d, up):
    """Day 한 줄 오른쪽의 작은 버튼: 강의 자료(사이트의 강의 HTML) · Slack 로고 · 하위 페이지"""
    href = f'{up}{d["key"]}/{d["ymd"]}/'
    out = []
    if d["lecture"]:
        out.append(f'<a class="mini view" href="{href}lecture/" data-tip="강의 자료 보기" aria-label="강의 자료 보기">{ICON_VIEW}<span class="v-lbl">강의 자료</span></a>')
    if d["link"]:
        out.append(slack_link(d["link"], "mini slack").replace('title="Slack"', 'data-tip="Slack 강의 자료 게시물 (새 탭)"'))
    for sub, label in DAY_SUBPAGES.get(f'{d["key"]}/{d["ymd"]}', []):
        out.append(f'<a class="mini" href="{href}{sub}/">{ICON_ARROW}{html.escape(label)}</a>')
    if d["colab"]:
        out.append(colab_link(d["colab"], "mini colab").replace('title="Colab 실습 폴더 (Google Drive)"', 'data-tip="Colab 실습 폴더 · Google Drive (새 탭)"'))
    return "".join(out)


def slack_link(url, cls, text=""):
    """Slack 게시물 링크: Slack 로고 (+ 글자). 화살표 대신 로고로 도착지를 보인다."""
    img = f'<img src="{image_data(HERE / "assets" / "logos" / "slack.svg")}" alt="" width="16" height="16">'
    label = f'<span>{html.escape(text)}</span>' if text else ""
    return (f'<a class="{cls}" href="{html.escape(url)}" target="_blank" rel="noopener" '
            f'title="Slack" aria-label="Slack (새 탭)">{img}{label}</a>')


def colab_link(url, cls, text=""):
    """Colab 실습 폴더(Google Drive) 링크: 공식 Colab 로고 (+ 글자)"""
    img = f'<img src="{image_data(HERE / "assets" / "logos" / "colab.png")}" alt="" width="27" height="16">'
    label = f'<span>{html.escape(text)}</span>' if text else ""
    return (f'<a class="{cls}" href="{html.escape(url)}" target="_blank" rel="noopener" '
            f'title="Colab 실습 폴더 (Google Drive)" aria-label="Colab 실습 폴더 (Google Drive, 새 탭)">{img}{label}</a>')


def logo_span(logo):
    """참고 칩 로고. 다크 모드에서도 받침 없이 투명. 검은 로고는 공식 다크 버전(DARK_LOGOS)으로 바꿔 보인다."""
    own = " own" if logo in OWN_ICONS else ""
    img = lambda name, cls="": (f'<img{cls} src="{image_data(HERE / "assets" / "logos" / name)}" alt="" width="32" height="22">')
    dark = DARK_LOGOS.get(logo)
    imgs = img(logo, ' class="lg-l"') + img(dark, ' class="lg-d"') if dark else img(logo)
    return f'<span class="ref-logo{own}">{imgs}</span>'


def shelf_block(units, up):
    """참고 문서 모음: 공통 가이드 묶음 + 과목 참고 문서. 보일 것이 없는 칸은 main에서만 '준비 중'."""
    cols = []
    for group in COMMON_GROUPS:
        items = [(f"setup/{k}/", name, logo) for k, name, logo, desc, g in setup_items() if g == group]
        links = "".join(f'<a href="{up}{p}">{logo_span(lg)}<span>{html.escape(n)}</span></a>' for p, n, lg in items)
        if links or not RELEASE:
            cols.append(f'<div class="col"><h2>{html.escape(group)}</h2>{links or "<span class=soon>준비 중</span>"}</div>')
    refs, seen = [], set()
    for u in units:
        for r in refs_of(u["key"]):
            if r[0] not in seen:
                seen.add(r[0])
                refs.append(r)
    if refs:
        links = "".join(f'<a href="{up}{p}" title="{html.escape(desc)}">{logo_span(lg)}<span>{html.escape(n)}</span></a>'
                        for p, n, lg, desc in refs)
        cols.append(f'<div class="col"><h2>과목 참고 문서</h2>{links}</div>')
    return f'<section class="shelf" aria-label="참고 문서 모음">{"".join(cols)}</section>' if cols else ""


def chapter_block(unit, up, link_head=True):
    """과목·트랙 한 블록: 왼쪽 챕터 번호·이름·범위, 오른쪽 종합 + Day 목록(요약이 없으면 제목 + '요약 준비 중')"""
    key, ds = unit["key"], unit["days"]
    made = [d for d in ds if d["src"]]
    has_unit_page = bool(made or unit["all_href"] or any(d["tree"] for d in ds))
    today = TODAY
    name = html.escape(unit["short"])
    if link_head and has_unit_page:
        name = f'<a href="{up}{unit["href"]}">{name}</a>'
    rng = day_range(ds)
    refs = "".join(f'<a href="{up}{p}" title="{html.escape(desc)}">{logo_span(lg)}<span>{html.escape(n)}</span></a>'
                   for p, n, lg, desc in refs_of(key))
    refs = f'<div class="ch-refs" aria-label="참고 문서">{refs}</div>' if refs else ""
    status = '' if has_unit_page or unit["is_project"] else '<span class="soon">준비 중</span>'
    side = (f'<div class="ch-side"><span class="ch-no">{CHAPTER[key]:02d}</span><h2 title="{html.escape(unit["title"])}">{name}</h2>'
            f'<span class="ch-meta">{rng}</span>{status}{refs}</div>')
    sec_id = key.replace("/", "-")
    if unit["is_project"]:   # 팀 프로젝트: Day 줄·종합 없이 기간 한 줄
        span = f'{md(ds[0]["date"])}–{md(ds[-1]["date"])}'
        row = (f'<li><span class="row off"><span class="no">기간</span><span class="t">팀 프로젝트 · {len(ds)}일</span>'
               f'<span class="d">{span}</span></span><span class="lk"></span></li>')
        return f'<section class="chapter" id="{sec_id}">{side}<ol class="rows">{row}</ol></section>'
    pend = '<span class="pend">요약 준비 중</span>'
    rows = []
    # 과목·트랙 종합: 하루짜리 등 has_summary=False이면 생략
    if unit["has_summary"]:
        all_title = html.escape(unit["all_title"])
        if unit["all_href"]:
            rows.append(f'<li class="all"><a class="row" href="{up}{unit["all_href"]}"><span class="no">종합</span>'
                        f'<span class="t" title="{all_title}">{all_title}</span><span class="d">{len(ds)}일</span></a><span class="lk"></span></li>')
        else:
            rows.append(f'<li class="all"><span class="row off"><span class="no">종합</span>'
                        f'<span class="t has-pend" title="{all_title}"><span class="tt">{all_title}</span>{pend}</span><span class="d">{len(ds)}일</span></span><span class="lk"></span></li>')
    for d in reversed(ds):
        if d["src"]:
            title = html.escape(page_h1(d["src"]))
            rows.append(f'<li><a class="row" href="{up}{d["key"]}/{d["ymd"]}/"><span class="no">Day{d["n"]}</span>'
                        f'<span class="t" title="{title}">{title}</span><span class="d">{md(d["date"])}</span></a>'
                        f'<span class="lk">{day_links(d, up)}</span></li>')
        elif d["tree"]:   # 요약은 없지만 강의 트리가 있으면 그날 페이지(강의 목차)로 간다
            title = html.escape(day_title(d))
            rows.append(f'<li><a class="row" href="{up}{d["key"]}/{d["ymd"]}/"><span class="no">Day{d["n"]}</span>'
                        f'<span class="t has-pend" title="{title}"><span class="tt">{title}</span>{pend}</span><span class="d">{md(d["date"])}</span></a>'
                        f'<span class="lk">{day_links(d, up)}</span></li>')
        elif d["date"] <= today or d["lecture"]:   # 요약이 아직 없으면 예정 제목 + '요약 준비 중' (강의 HTML이 있으면 미리 보임)
            title = html.escape(day_title(d) if d["lecture"] else PLANNED_TITLES.get(f'{d["key"]}/{d["ymd"]}', ""))
            rows.append(f'<li><span class="row off"><span class="no">Day{d["n"]}</span><span class="t has-pend" title="{title}"><span class="tt">{title}</span>{pend}</span>'
                        f'<span class="d">{md(d["date"])}</span></span><span class="lk">{day_links(d, up)}</span></li>')
    return f'<section class="chapter" id="{sec_id}">{side}<ol class="rows">{"".join(rows)}</ol></section>'


def cover_card(days, units, today):
    """지금 과목·트랙 표지: 오늘이 속한(없으면 마지막으로 시작한) 단위"""
    unit = units[-1]
    key, ds = unit["key"], unit["days"]
    n_done = len([d for d in ds if d["date"] <= today])
    shown = [d for d in ds if has_page(d) and (d["date"] <= today or not RELEASE)]
    if shown:
        go_href, go_text = f'{shown[-1]["key"]}/{shown[-1]["ymd"]}/', f'Day{shown[-1]["n"]} · {day_title(shown[-1])}'
    else:
        go_href, go_text = f'#{key.replace("/", "-")}', f'{unit["short"]} 보기'
    eyebrow = f'CHAPTER {CHAPTER[key]:02d} · 2학기 · 지금 트랙' if unit["is_track"] else f'CHAPTER {CHAPTER[key]:02d} · 지금 과목'
    return (f'<a class="cover" href="{go_href}"><span class="wm" aria-hidden="true">{CHAPTER[key]:02d}</span>'
            f'<span class="eyebrow">{eyebrow}</span>'
            f'<b>{html.escape(unit["short"])}</b><span class="c-n">{html.escape(unit["title"])}</span>'
            f'<span class="prog"><span class="bar"><i style="width:{round(100 * n_done / len(ds))}%"></i></span>'
            f'<span class="c-k">{n_done} / {len(ds)}일</span></span>'
            f'<span class="c-go"><span>{html.escape(go_text)}</span>{ICON_ARROW}</span></a>')


def timeline(days, today):
    last = max((d["date"] for d in days if d["date"] <= today), default=None)   # 오늘까지 가장 최근 수업일
    groups, current = [], None
    for d in days:
        gkey = (d["semester"], d["tl_name"])
        if gkey != current:
            groups.append((d["semester"], d["tl_name"], []))
            current = gkey
        state = "has" if has_page(d) else ("past" if d["date"] <= today else "")
        if d["date"] == last:
            state += " today"
        tip_subj = d["crumb_name"] if d["track"] else d["subject"]
        tip = html.escape(f'Day{d["n"]} · {md(d["date"])} · {tip_subj}')
        if has_page(d):
            groups[-1][2].append(f'<a class="cell {state}" href="{d["key"]}/{d["ymd"]}/" data-tip="{tip}" aria-label="{tip}"></a>')
        elif d["lecture"]:
            tip = html.escape(f'Day{d["n"]} · {md(d["date"])} · 강의 자료')
            groups[-1][2].append(f'<a class="cell {state}" href="{d["key"]}/{d["ymd"]}/lecture/" data-tip="{tip}" aria-label="{tip}"></a>')
        elif d["link"]:
            tip = html.escape(f'Day{d["n"]} · {md(d["date"])} · 강의 자료')
            groups[-1][2].append(f'<a class="cell {state}" href="{html.escape(d["link"])}" target="_blank" rel="noopener" '
                                 f'data-tip="{tip}" aria-label="{tip}"></a>')
        else:
            groups[-1][2].append(f'<span class="cell {state}" title="{tip}"></span>')
    rows_by_sem = {1: [], 2: []}
    for sem, name, cells in groups:
        rows_by_sem[sem].append(f'<div class="tl"><span class="tl-name">{html.escape(name)}</span><span class="tl-cells">{"".join(cells)}</span></div>')
    if not rows_by_sem[2]:
        return "".join(rows_by_sem[1])
    return (f'<div class="tl-row"><span class="tl-sem">1학기</span><div class="tl-track">{"".join(rows_by_sem[1])}</div></div>'
            f'<div class="tl-row tl-s2"><span class="tl-sem">2학기</span><div class="tl-track">{"".join(rows_by_sem[2])}</div></div>')


def tree_day_page(d):
    """요약이 아직 없는 날: 머리 + 자료 줄 + 강의 목차(강사님 자료 기준) + 요약 준비 중 표시"""
    book, _ = read_tree(d["tree"])
    title = PLANNED_TITLES.get(f'{d["key"]}/{d["ymd"]}') or book or f'Day{d["n"]}'
    sub = f'<p class="sub">교재 · {html.escape(book)}</p>' if book and book != title else ""
    body = f"""<header class="day-head"><p class="eyebrow">Day{d["n"]} · {md(d["date"])} · {html.escape(d["crumb_name"])}</p>
<h1>{html.escape(title)}</h1>{sub}</header>
<div class="lt-top">{day_top(d)}</div>
<p class="sum-empty">요약 준비 중입니다.</p>"""
    nav = nav_html(2, [(d["crumb_name"], d["crumb_path"])], here=f'Day{d["n"]}', lecture=d["link"], colab=d["colab"],
                   view="lecture/" if d["lecture"] else None).replace(DOWNLOAD_MARK, "")
    return list_page(f'Day{d["n"]} {title} · {SITE_NAME}', body, nav, up="../../")


def _part_header(sem, show_roadmap=False):
    if sem == 2:
        roadmap = f'<a class="part-all" href="agent/">2학기 전체 로드맵 {ICON_ARROW}</a>' if show_roadmap else ""
        return (f'<div class="part-head part-s2"><div class="part-l">'
                f'<span class="part-badge">2학기</span><strong>AI 시스템 엔지니어링</strong>'
                f'<span class="part-desc">Data · Infra · AI Core · Agent 트랙</span></div>{roadmap}</div>')
    return ('<div class="part-head"><div class="part-l">'
            '<span class="part-badge">1학기</span><strong>AI 기초 ~ LLM·RAG</strong>'
            '<span class="part-desc">Python · ML · DL · Vision · LLM·RAG · 1차 프로젝트</span></div></div>')


def home_page(days, units, today):
    dates = sorted({d["date"] for d in days})
    done = sum(x <= today for x in dates)
    shown = [d for d in days if has_page(d) and (d["date"] <= today or not RELEASE)]
    latest = shown[-1] if shown else None
    pend = '<span class="pend">요약 준비 중</span>'
    recent_items = []
    for d in reversed(shown[-4:]):
        title = html.escape(day_title(d))
        t_html = (f'<span class="t" title="{title}">{title}</span>' if d["src"]
                  else f'<span class="t has-pend" title="{title}"><span class="tt">{title}</span>{pend}</span>')
        recent_items.append(
            f'<li class="{"on" if d is latest else ""}"><a href="{d["key"]}/{d["ymd"]}/"><span class="no">Day{d["n"]}</span>'
            f'{t_html}<span class="d">{md(d["date"])}</span><span class="go">{ICON_ARROW}</span></a></li>')
    recent = "".join(recent_items)
    practice = "".join(f'<a href="{html.escape(url)}" target="_blank" rel="noopener">'
                       f'<img src="{image_data(HERE / "assets" / "logos" / logo)}" alt="" width="20" height="20">{name}</a>'
                       for name, logo, url in PRACTICE)
    sesac = image_data(HERE / "assets" / "branding" / "sesac.png")
    nvidia = image_data(HERE / "assets" / "branding" / "nvidia.svg")
    has_sem2 = any(u["semester"] == 2 for u in units)
    parts, prev_sem = [], None
    for u in reversed(units):
        if has_sem2 and u["semester"] != prev_sem:
            parts.append(_part_header(u["semester"], show_roadmap=has_all("agent")))
            prev_sem = u["semester"]
        parts.append(chapter_block(u, ""))
    chapters = "".join(parts)
    body = f"""<header class="top">
<div class="brand"><span class="brand-logos"><img src="{sesac}" alt="새싹(SeSAC)" height="32"><span class="brand-sep" aria-hidden="true"></span><img src="{nvidia}" alt="NVIDIA" height="32"></span>
<p>청년취업사관학교 · AI 코어 엔지니어 2기</p></div>
<div class="top-r"><nav class="links" aria-label="문제 풀이">{practice}</nav>{THEME_BTN}</div>
</header>
<section class="hero"><div class="hero-l"><h1 class="title">{SITE_NAME}</h1>
<p class="count">수업 <b>{done}</b> / {len(dates)}일</p>
<div><p class="label">최근 수업</p><ol class="recent">{recent}</ol></div></div>
{cover_card(days, units, today)}</section>
<div class="timeline" aria-label="과정 전체 일정">{timeline(days, today)}</div>
{shelf_block(list(reversed(units)), "")}
{chapters}"""
    return list_page(SITE_NAME, body)


def subject_page(key, ds):
    unit = {
        "key": key, "subject_key": key, "short": ds[0]["short"], "title": ds[0]["subject"],
        "href": f"{key}/", "days": ds, "semester": SUBJECT_SEMESTER.get(key, 1),
        "is_track": False, "is_project": key in PROJECTS, "has_summary": key not in PROJECTS,
        "all_href": None, "all_title": f'{ds[0]["short"]} {len(ds)}일 종합',
    }
    nav = nav_html(1, [], here=unit["short"])
    return list_page(f'{unit["short"]} · {SITE_NAME}', chapter_block(unit, "../", link_head=False), nav, up="../")


def track_page(unit):
    """2학기 트랙 전용 날짜 카드 목록 페이지 (예: /agent/ai-core/)"""
    crumbs = [("2학기 전체", f'{unit["subject_key"]}/')] if has_all(unit["subject_key"]) else []
    nav = nav_html(2, crumbs, here=unit["short"])
    return list_page(f'{unit["short"]} · {SITE_NAME}', chapter_block(unit, "../../", link_head=False), nav, up="../../")

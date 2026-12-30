# template.html 하나로 전체 그림(index.html)과 영역 4개(<영역>/index.html)를 만든다.
# 실행 (site 폴더에서): python3 pages/llm/all/build.py
import json
import re
from pathlib import Path

HERE = Path(__file__).parent
# 상자 안 그림은 scenes.js, 영역마다의 배치·문구·흐름은 areas.js
AREA_JS = (HERE / "areas.js").read_text(encoding="utf-8")
SCENES = (HERE / "scenes.js").read_text(encoding="utf-8")
# 색은 AI Core 종합과 같은 토큰을 그대로 가져온다
ai_core = (HERE.parents[1] / "agent/all/ai-core/template.html").read_text(encoding="utf-8")
TOKENS = re.search(r"<style>\n(.*?)\n\* \{ box-sizing", ai_core, re.S).group(1)

AREAS = [
    {"id": "api-db", "name": "API·DB", "c": "--d1", "days": "Day17–19",
     "lead": "요청이 들어와 검증되고, DB에 저장·조회되어 돌아옵니다."},
    {"id": "llm", "name": "LLM", "c": "--d4", "days": "Day20–22",
     "lead": "문장이 토큰이 되어 다음 단어가 나오고, 프롬프트로 원하는 형식의 답을 받습니다."},
    {"id": "rag", "name": "RAG", "c": "--d2", "days": "Day23–24 · Day26–28",
     "lead": "문서를 잘라 벡터로 저장하고, 질문과 가까운 근거를 찾아 답하고, 잘 찾았는지 평가합니다."},
    {"id": "agent", "name": "Agent", "c": "--d3", "days": "Day29 · Day32",
     "lead": "LLM이 도구를 고르고, 결과를 보고, 더 할지 끝낼지 정합니다."},
]
MINI = {"api-db": (240, 50, 260, 490), "agent": (580, 50, 260, 200), "llm": (920, 50, 260, 200), "rag": (580, 340, 380, 220)}


def nav(now):
    """영역 페이지 위: 작은 전체 그림(지금 위치) + 영역 이름."""
    shapes = "".join(
        f'<a href="../{a["id"]}/" data-site tabindex="-1" class="{"now" if a["id"] == now else ""}" style="--c: var({a["c"]})">'
        '<rect x="{}" y="{}" width="{}" height="{}" rx="24"/></a>'.format(*MINI[a["id"]]) for a in AREAS)
    mini = ('<svg class="mini" viewBox="0 20 1200 550" aria-hidden="true"><path d="M190 150H920M500 435H580M710 250V330"/>'
            f'<g style="--c: var(--color-muted)"><rect x="20" y="100" width="170" height="100" rx="24"/></g>{shapes}</svg>')
    tabs = '<a href="../" data-site style="--c: var(--color-primary)">전체 그림</a>' + "".join(
        f'<a href="../{a["id"]}/" data-site style="--c: var({a["c"]})"{" aria-current=page" if a["id"] == now else ""}>{a["name"]}</a>' for a in AREAS)
    return f'<nav class="where" aria-label="종합 영역">{mini}<div class="tabs">{tabs}</div></nav>'


def step(i):
    """영역 페이지 아래: 이전 · 다음 영역."""
    def link(j, label):
        return f'<a href="../{AREAS[j]["id"]}/" data-site>{label.format(AREAS[j]["name"])}</a>'
    prev = link(i - 1, "← {}") if i else '<a href="../" data-site>← 전체 그림</a>'
    after = link(i + 1, "{} →") if i + 1 < len(AREAS) else '<a href="../" data-site>전체 그림으로 →</a>'
    return f'<nav class="step" aria-label="이전 다음 영역">{prev}{after}</nav>'


template = (HERE / "template.html").read_text(encoding="utf-8")


def write(path, **values):
    page = template
    for key, value in {"TOKENS": TOKENS, "SCENES": SCENES, "AREA_JS": AREA_JS, "AREAS": json.dumps(AREAS, ensure_ascii=False), **values}.items():
        page = page.replace(f"__{key}__", value)
    path.write_text(page, encoding="utf-8")
    print(f"{path.relative_to(HERE)} {len(page.encode()):,} bytes")


write(HERE / "index.html", TITLE="LLM·RAG 종합", DAYS="Day17–33", PAGE="null", NAV="", STEP="",
      LEAD="질문 하나가 화면에서 출발해 답변으로 돌아오는 길입니다. 네 영역 중 하나를 누르면 그 안으로 들어갑니다.",
      SAY='<p class="say" aria-hidden="true"></p>')
for i, a in enumerate(AREAS):
    write(HERE / a["id"] / "index.html", TITLE=f'LLM·RAG 종합 · {a["name"]}', DAYS=a["days"], PAGE=json.dumps(a["id"]),
          LEAD=a["lead"], NAV=nav(a["id"]), STEP=step(i),
          SAY='<p class="say" aria-hidden="true"></p>')

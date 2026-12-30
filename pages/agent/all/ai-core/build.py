# template.html에 facts.json(Day50~52 원천 데이터·실험 수치)을 넣어 index.html을 만든다.
# 실행 (site 폴더에서): python3 pages/agent/all/ai-core/build.py
import json
from pathlib import Path

HERE = Path(__file__).parent
facts = json.loads((HERE / "facts.json").read_text(encoding="utf-8"))
page = (HERE / "template.html").read_text(encoding="utf-8")
assert page.count("/*FACTS*/") == 1
# 페이지가 쓰는 값만 넣는다. 실험 결과 등 나머지는 facts.json에만 남긴다.
USED = {"bean": ["cols", "sample"], "img": ["cat_src", "cat_224", "cat_tiny"], "power": ["win28", "target"]}
facts = {k: {n: facts[k][n] for n in names} for k, names in USED.items()}
payload = (
    json.dumps(facts, ensure_ascii=False, separators=(",", ":"))
    .replace("</", "<\\/")
    .replace("font-family", "font\\u002dfamily")
)
page = page.replace("/*FACTS*/", payload)
(HERE / "index.html").write_text(page, encoding="utf-8")
print(f"index.html {len(page.encode()):,} bytes")

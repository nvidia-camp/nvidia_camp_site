# template.html에 원천에서 뽑은 실제 값(facts.json · samples.json · 원본 HTML)을 넣어 index.html을 만든다.
# 실행: python3 build.py   (facts.json · samples.json을 다시 만들려면 make_facts.py · make_samples.py 먼저)
import json
from pathlib import Path

HERE = Path(__file__).parent
DS = HERE.parents[4] / "07_agent/01_data_engineering/20261218/semester_02_datasets"
all_facts = json.loads((HERE / "facts.json").read_text(encoding="utf-8"))
samples = json.loads((HERE / "samples.json").read_text(encoding="utf-8"))
bean = all_facts["bean"]
# 페이지에 쓰는 값만 넣는다. 원본 HTML 견본의 font-family는 사이트 빌드가 글꼴을 바꾸지 않도록 \u002d로 적는다
facts = {
    "cat": all_facts["cat"]["tiny"],
    "bean": {"rows": bean["rows"], "cols": bean["cols"], "columns": bean["columns"], "head": bean["head"]},
    "usgs": all_facts["usgs"],
    "html": (DS / "02_semi_structured/html/nginx_index.html").read_text(encoding="utf-8"),
    **samples,
}
page = (HERE / "template.html").read_text(encoding="utf-8")
assert page.count("/*FACTS*/") == 1
page = page.replace("/*FACTS*/", json.dumps(facts, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/").replace("font-family", "font\\u002dfamily"))
(HERE / "index.html").write_text(page, encoding="utf-8")
print(f"index.html {len(page.encode()):,} bytes")

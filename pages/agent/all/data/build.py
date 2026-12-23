# template.html에 facts.json(원천에서 뽑은 실제 값)을 넣어 index.html을 만든다.
# 실행: python3 build.py   (facts.json을 다시 만들려면 make_facts.py 먼저)
import json
from pathlib import Path

HERE = Path(__file__).parent
all_facts = json.loads((HERE / "facts.json").read_text(encoding="utf-8"))
# 페이지에 쓰는 값만 넣는다
facts = {"rows": all_facts["bean"]["rows"], "dup": all_facts["bean"]["dup"], "chunks": all_facts["day22"]["chunks"],
         "docs": all_facts["day22"]["document_records"], "cat": all_facts["cat"]["tiny"]}
page = (HERE / "template.html").read_text(encoding="utf-8")
assert page.count("/*FACTS*/") == 1
page = page.replace("/*FACTS*/", json.dumps(facts, ensure_ascii=False, separators=(",", ":")))
(HERE / "index.html").write_text(page, encoding="utf-8")
print(f"index.html {len(page.encode()):,} bytes")

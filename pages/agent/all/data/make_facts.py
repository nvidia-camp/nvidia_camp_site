# Data Engineering 4일 종합에 넣을 실제 값을 원천에서 뽑아 facts.json으로 저장한다.
# 실행 (site 폴더에서): uv run -q --no-project --with 'pandas<3' --with openpyxl --with pillow --with pypdf python pages/agent/all/data/make_facts.py
import base64
import io
import json
from pathlib import Path

import pandas as pd
from PIL import Image
from pypdf import PdfReader

HERE = Path(__file__).parent
CAMP = HERE.parents[4]
DS = CAMP / "07_agent/01_data_engineering/20261218/semester_02_datasets"
PREV = CAMP / "07_agent/01_data_engineering/20261223/previous_results"

facts = {}
bean = pd.read_excel(DS / "01_structured/excel/dry_bean/Dry_Bean_Dataset.xlsx", sheet_name=0)
facts["bean"] = {"rows": len(bean), "cols": bean.shape[1], "columns": list(bean.columns),
                 "classes": bean["Class"].value_counts().to_dict(), "dup": int(bean.duplicated().sum()),
                 "head": bean.head(4).round(3).values.tolist()}
iris_lines = (DS / "01_structured/csv/iris/iris.csv").read_text(encoding="utf-8").splitlines()
facts["iris"] = {"lines": iris_lines[:4], "rows": len(iris_lines) - 1}
wine = pd.read_csv(DS / "01_structured/csv/wine/wine_measurements.csv")
facts["wine"] = {"shape": list(wine.shape), "magnesium": sorted(wine["magnesium"].tolist())}
motion = pd.read_csv(DS / "01_structured/csv/motion/frame_positions.csv")
facts["motion"] = {"shape": list(motion.shape), "pts": motion.iloc[::8][["frame", "x_px", "y_px"]].round(1).values.tolist()}
geo = json.loads((DS / "02_semi_structured/json/cities.geojson").read_text(encoding="utf-8"))
facts["geo"] = [[f["properties"]["name"], round(f["geometry"]["coordinates"][0], 1), round(f["geometry"]["coordinates"][1], 1)]
                for f in geo["features"]]
facts["usgs"] = json.loads((DS / "02_semi_structured/reference/usgs_published_event.json").read_text(encoding="utf-8"))
img = Image.open(DS / "03_images/cat/chelsea.png").convert("RGB")
facts["cat"] = {"w": img.width, "h": img.height}
small = img.resize((img.width // 3, img.height // 3))
buf = io.BytesIO()
small.save(buf, "JPEG", quality=72)
facts["cat"]["jpg"] = "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()
tiny = img.crop((60, 0, 360, 300)).resize((48, 48))
buf = io.BytesIO()
tiny.save(buf, "JPEG", quality=70)
facts["cat"]["tiny"] = "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()
# 고양이 눈 주변 6×6 픽셀의 실제 RGB
facts["cat"]["patch_at"] = [150, 110]
facts["cat"]["patch"] = [[list(img.getpixel((150 + x, 110 + y))) for x in range(6)] for y in range(6)]
facts["pdf_pages"] = len(PdfReader(DS / "06_documents/pdf/biber.pdf").pages)
q = json.loads((PREV / "day03/quality_report.json").read_text(encoding="utf-8"))
facts["day22"] = {k: q[k] for k in ["pdf_pages", "html_documents", "document_records", "chunks", "table_rows", "excel_rows", "images", "chunk_size", "overlap"]}
chunks = [json.loads(line) for line in (PREV / "day03/chunks.jsonl").read_text(encoding="utf-8").splitlines()]
facts["chunk_avg"] = round(sum(len(c["text"]) for c in chunks) / len(chunks))
facts["chunk_first"] = [{"start": c["start_char"], "end": c["end_char"], "page": c["page_number"]} for c in chunks[:3]]
facts["bean"]["nulls"] = int(bean.isna().sum().sum())
man = json.loads((PREV / "day01/collection_manifest.json").read_text(encoding="utf-8"))
facts["day18"] = [{"source": m["source"], "status": m["status"], "url": m["source_url"].split("/")[2]} for m in man]
facts["day18_status"] = json.loads((PREV / "day01/run_summary.json").read_text(encoding="utf-8"))["status"]
(HERE / "facts.json").write_text(json.dumps(facts, ensure_ascii=False, indent=1), encoding="utf-8")
print({k: (v if k not in ("cat", "geo", "bean", "wine", "motion", "usgs") else "...") for k, v in facts.items()})
print(len(facts["cat"]["jpg"]), facts["cat"]["patch"][0], facts["geo"][:3], facts["bean"]["classes"])
q1, q3 = pd.Series(facts["wine"]["magnesium"]).quantile([.25, .75]); print("wine mg q1 q3", q1, q3, [m for m in facts["wine"]["magnesium"] if m > q3 + 1.5 * (q3 - q1)])

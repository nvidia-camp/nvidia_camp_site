# 원천 팝업에 넣을 견본(PDF 한 페이지 그림·텍스트, 이미지 전처리 결과)을 원천에서 만들어 samples.json으로 저장한다.
# 실행 (site 폴더에서): uv run -q --no-project --with 'pandas<3' --with openpyxl --with pillow --with pypdf python pages/agent/all/data/make_samples.py
import base64
import io
import json
import subprocess
import tempfile
from pathlib import Path

import pandas as pd
from PIL import Image, ImageOps
from pypdf import PdfReader

HERE = Path(__file__).parent
DS = HERE.parents[4] / "07_agent/01_data_engineering/20261218/semester_02_datasets"


def jpg_uri(img, q=72):
    buf = io.BytesIO()
    img.convert("RGB").save(buf, "JPEG", quality=q, optimize=True)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()


s = {}
# 정형: 12/21~12/23 실습의 주 데이터 Iris. 품종 3개가 다 보이도록 품종마다 2행
iris = pd.read_excel(DS / "01_structured/excel/iris_measurements.xlsx", sheet_name=0)
s["iris"] = {"rows": len(iris), "columns": list(iris.columns), "sample": iris.iloc[[0, 1, 50, 51, 100, 101]].values.tolist()}
pdf = DS / "06_documents/pdf/biber.pdf"
reader = PdfReader(pdf)
PAGE = 1
with tempfile.TemporaryDirectory() as tmp:
    subprocess.run(["pdftoppm", "-f", str(PAGE), "-l", str(PAGE), "-r", "60", "-png", str(pdf), f"{tmp}/p"], check=True)
    page_png = next(Path(tmp).glob("p*.png"))
    s["pdf_img"] = jpg_uri(Image.open(page_png), 70)
text = reader.pages[PAGE - 1].extract_text()
s["pdf_text"] = " ".join(text.split())[:260]
s["pdf_pages"] = len(reader.pages)

cat = Image.open(DS / "03_images/cat/chelsea.png").convert("RGB")
s["cat_wh"] = [cat.width, cat.height]
s["cat_src"] = jpg_uri(cat.resize((cat.width // 2, cat.height // 2)), 70)
# Resize · Padding 예: 비율을 지켜 긴 변을 224로 줄이고 남는 곳을 여백으로 채움
pad = ImageOps.pad(cat, (224, 224), color=(40, 40, 40))
s["cat_pad"] = jpg_uri(pad, 72)
(HERE / "samples.json").write_text(json.dumps(s, ensure_ascii=False), encoding="utf-8")
print({k: (len(v) if isinstance(v, str) else v) for k, v in s.items()})

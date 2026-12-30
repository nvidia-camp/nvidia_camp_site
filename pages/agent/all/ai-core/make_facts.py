# Day50~52(AI Core 3일) 원천 자료에서 실제 데이터 견본·실험 지표를 뽑아 facts.json으로 저장한다.
# 실행 (site 폴더에서): uv run -q --no-project --with pillow python pages/agent/all/ai-core/make_facts.py
import base64
import csv
import datetime
import io
import json
import math
import re
from collections import Counter
from pathlib import Path

from PIL import Image, ImageOps

HERE = Path(__file__).parent
SITE = HERE.parents[3]
CAMP = SITE.parent
AI_CORE = CAMP / "07_agent/03_ai_core"


def jpg_uri(img, q=74):
    buf = io.BytesIO()
    img.convert("RGB").save(buf, "JPEG", quality=q, optimize=True)
    return "data:image/jpeg;base64," + base64.b64encode(buf.getvalue()).decode()


def read_csv_rows(path):
    with path.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


# 1. Day50 · Dry Bean 표 데이터 + 시험 지표
bean_rows = read_csv_rows(AI_CORE / "20261228/mentor/basic/data/custom/dry_bean.csv")
bean_cols = [k for k in bean_rows[0].keys() if k != "target"]
pick_classes = ["SEKER", "BARBUNYA", "CALI", "DERMASON"]
show_cols = ["Area", "Perimeter", "MajorAxisLength", "AspectRation", "roundness"]
bean_sample = []
seen = set()
for r in bean_rows:
    cls = r["target"]
    if cls in pick_classes and cls not in seen:
        seen.add(cls)
        bean_sample.append([
            int(round(float(r["Area"]))),
            round(float(r["Perimeter"]), 1),
            round(float(r["MajorAxisLength"]), 1),
            round(float(r["AspectRation"]), 2),
            round(float(r["roundness"]), 3),
            cls,
        ])
    if len(seen) == len(pick_classes):
        break
bean_sample.sort(key=lambda row: pick_classes.index(row[-1]))

# 실제 시험 평가 결과 및 전처리·잔차 비교 실측 (mentor/basic/예시)
day50_ex = AI_CORE / "20261228/mentor/basic/예시"
day50_base = read_csv_rows(day50_ex / "test.csv")
day50_res = read_csv_rows(day50_ex / "residual_test.csv")
day50_scores = []
for row in day50_base:
    label = "Logistic Regression (기준)" if row["model"] == "ML" else "첫 DNN (16→32→16→7)"
    day50_scores.append({
        "name": label,
        "acc": round(float(row["accuracy"]), 4),
        "f1": round(float(row["macro_f1"]), 4),
    })
for row in day50_res:
    day50_scores.append({
        "name": f'{row["model"]} (잔차 블록 ×2)',
        "acc": round(float(row["accuracy"]), 4),
        "f1": round(float(row["macro_f1"]), 4),
    })

# 품종별 건수 분포 (불균형 확인용)
bean_counts = Counter(r["target"] for r in bean_rows)
top_cls, top_n = bean_counts.most_common(1)[0]
min_cls, min_n = bean_counts.most_common()[-1]

# split.csv 기준 train 행 통계로 첫 SEKER 행의 표준화 전/후 실제 값 계산
split_rows = read_csv_rows(day50_ex / "split.csv")
train_ids = {int(r["row_id"]) for r in split_rows if r["split"] == "train"}
demo_cols = ["Area", "Perimeter", "MajorAxisLength", "AspectRation", "roundness"]
seker0 = next(r for r in bean_rows if r["target"] == "SEKER")
scale_demo = []
for col in demo_cols:
    vals = [float(bean_rows[i][col]) for i in train_ids]
    mu = sum(vals) / len(vals)
    sd = math.sqrt(sum((v - mu) ** 2 for v in vals) / len(vals))
    raw_v = float(seker0[col])
    scale_demo.append({
        "col": col,
        "raw": int(round(raw_v)) if col == "Area" else round(raw_v, 3 if col == "roundness" else 1 if col != "AspectRation" else 2),
        "z": round((raw_v - mu) / sd, 2),
    })

# ranking.csv: 표준화 적용(base) vs 미적용(raw) 3-seed 평균 검증 Macro F1·loss
ranking_map = {r["name"]: r for r in read_csv_rows(day50_ex / "ranking.csv")}
scale_exp = {
    "base_f1": round(float(ranking_map["base"]["mean_f1"]), 4),
    "base_loss": round(float(ranking_map["base"]["mean_loss"]), 4),
    "raw_f1": round(float(ranking_map["raw"]["mean_f1"]), 4),
    "raw_loss": round(float(ranking_map["raw"]["mean_loss"]), 4),
}

# residual_compare.csv: 같은 파라미터(3,399) · 5 epoch · 3-seed 평균 Path A(잔차 없음) vs Path B(MyNet_B)
res_cmp_rows = read_csv_rows(day50_ex / "residual_compare.csv")
res_exp = {}
for path_key in ("A", "B"):
    grp = [r for r in res_cmp_rows if r["path"] == path_key]
    res_exp[path_key] = {
        "params": int(grp[0]["params"]),
        "epochs": int(grp[0]["epochs"]),
        "first_grad": round(sum(float(r["first_grad"]) for r in grp) / len(grp), 3),
        "val_loss": round(sum(float(r["val_loss"]) for r in grp) / len(grp), 4),
        "val_f1": round(sum(float(r["val_f1"]) for r in grp) / len(grp), 4),
    }

# 2. Day51 · 동물 사진 2,000장 구성 + Chelsea(CC0) 기준 사진
img_root = AI_CORE / "20261229/common/data"
animal_classes = sorted(p.name for p in (img_root / "train").iterdir() if p.is_dir())
img_splits = {
    sp: sum(1 for _ in (img_root / sp).rglob("*.jpg"))
    for sp in ("train", "valid", "test")
}
def resize_crop_224(img):
    # Day51 support.py·Day52 ai_core.py의 평가 변환(Resize(256) → CenterCrop(224))과 같은 비율·영역으로 자른다.
    w, h = img.size
    if w < h:
        nw, nh = 256, int(round(h * 256 / w))
    else:
        nh, nw = 256, int(round(w * 256 / h))
    resized = img.resize((nw, nh), Image.Resampling.BILINEAR)
    left = (nw - 224) // 2
    top = (nh - 224) // 2
    return resized.crop((left, top, left + 224, top + 224))


chelsea = Image.open(AI_CORE / "20261229/mentor/01_basic/chelsea.png").convert("RGB")
cat_tiny = jpg_uri(ImageOps.fit(chelsea, (56, 56)), 74)
cat_src = jpg_uri(chelsea.resize((chelsea.width // 2, chelsea.height // 2)), 74)
cat_224 = jpg_uri(resize_crop_224(chelsea), 76)

html51 = (SITE / "pages/agent/20261229/lecture/index.html").read_text(encoding="utf-8")
m51 = re.search(r"const DATA=", html51)
d51, _ = json.JSONDecoder().raw_decode(html51, m51.end())
r51_mid = {r["run"]: r for r in d51["real"][1]["rows"]}
r51_adv = {r["run"]: r for r in d51["real"][2]["rows"]}
day51_scores = [
    {"name": "직접 설계 CNN (Intermediate)", "params": int(r51_mid["intermediate"]["trainable"]), "epochs": int(r51_mid["intermediate"]["epoch"]), "acc": round(float(r51_mid["intermediate"]["val_acc"]), 4), "f1": round(float(r51_mid["intermediate"]["val_f1"]), 4)},
    {"name": "ResNet18 · head만 학습", "params": int(r51_mid["head"]["trainable"]), "epochs": int(r51_mid["head"]["epoch"]), "acc": round(float(r51_mid["head"]["val_acc"]), 4), "f1": round(float(r51_mid["head"]["val_f1"]), 4)},
    {"name": "ResNet18 · layer3·4 fine-tuning", "params": int(r51_mid["two"]["trainable"]), "epochs": int(r51_mid["two"]["epoch"]), "acc": round(float(r51_mid["two"]["val_acc"]), 4), "f1": round(float(r51_mid["two"]["val_f1"]), 4)},
    {"name": "ResNet18 · 전체 fine-tuning", "params": int(r51_adv["all"]["trainable"]), "epochs": int(r51_adv["all"]["epoch"]), "acc": round(float(r51_adv["all"]["val_acc"]), 4), "f1": round(float(r51_adv["all"]["val_f1"]), 4)},
]

# 3. Day52 · 독일 일별 전력 소비량 + 세 모델 검증 결과 + 4경로 통합 추론 결과
html52 = (SITE / "pages/agent/20261230/lecture/index.html").read_text(encoding="utf-8")
pos = html52.find('"sizes":[3259,731,365]')
m = list(re.finditer(r"(?:const|let|var)\s+([a-zA-Z0-9_$]+)\s*=\s*\{", html52[:pos]))[-1]
d52, _ = json.JSONDecoder().raw_decode(html52, m.end() - 1)

# 2006-01-01부터 4,383일 중 예시 입력 구간 2014-12-04 ~ 2014-12-31 (28일) + 정답일 2015-01-01
start_date = datetime.date(2006, 1, 1)
seq_gwh = [v / 1000.0 for v in d52["seq"]]
win_start = (datetime.date(2014, 12, 4) - start_date).days
win_28 = [
    {
        "d": (start_date + datetime.timedelta(days=win_start + i)).isoformat(),
        "w": (start_date + datetime.timedelta(days=win_start + i)).weekday(),
        "v": round(seq_gwh[win_start + i], 1),
    }
    for i in range(28)
]
target_idx = win_start + 28
target_day = {
    "d": (start_date + datetime.timedelta(days=target_idx)).isoformat(),
    "actual": round(seq_gwh[target_idx], 1),
}

dm = d52["m"]
day52_scores = [
    {
        "name": "7일 전 계절 기준선",
        "params": 0,
        "mae": round(dm["baseline"]["mae"], 1),
        "rmse": round(dm["baseline"]["rmse"], 1),
        "winner": False,
    }
]
name_map = {"rnn": "RNN", "lstm": "LSTM", "transformer": "Transformer"}
for info in dm["models"]:
    day52_scores.append({
        "name": name_map[info["kind"]],
        "params": info["params"],
        "mae": round(info["mae"], 1),
        "rmse": round(info["rmse"], 1),
        "winner": info["kind"] == dm["winner"],
    })

paths = d52["real"][0]["paths"]
# 4경로 동등성 검증: direct, http, tool, mcp가 모두 같은 응답을 반환하는지 확인
for k in ("http", "tool", "mcp"):
    assert paths["direct"] == paths[k], f"경로 불일치: {k}"

facts = {
    "bean": {
        "raw_rows": 13611,
        "rows": len(bean_rows),
        "n_features": len(bean_cols),
        "n_classes": len({r["target"] for r in bean_rows}),
        "splits": [8125, 2709, 2709],
        "cols": show_cols + ["품종"],
        "sample": bean_sample,
        "scores": day50_scores,
        "imbalance": {"top_cls": top_cls, "top_n": top_n, "min_cls": min_cls, "min_n": min_n, "ratio": round(top_n / min_n, 1)},
        "scale_demo": scale_demo,
        "scale_exp": scale_exp,
        "res_exp": res_exp,
    },
    "img": {
        "total": sum(img_splits.values()),
        "splits": [img_splits["train"], img_splits["valid"], img_splits["test"]],
        "classes": animal_classes,
        "cat_wh": [chelsea.width, chelsea.height],
        "cat_tiny": cat_tiny,
        "cat_src": cat_src,
        "cat_224": cat_224,
        "scores": day51_scores,
    },
    "power": {
        "days": len(seq_gwh),
        "samples": sum(dm["sizes"]),
        "splits": dm["sizes"],
        "mean": round(d52["mean"], 1),
        "std": round(d52["std"], 1),
        "win28": win_28,
        "target": target_day,
        "scores": day52_scores,
        "swap": {
            "rnn": round(d52["out"]["rnn"]["value"], 1),
            "lstm": round(d52["out"]["lstm"]["value"], 1),
            "transformer": round(d52["out"]["transformer"]["value"], 1),
        },
    },
    "core": {
        "direct": paths["direct"],
        "head_ref": next(
            {"label": x["label"], "score": x["score"]}
            for x in d52["out"]["basic-head"]
            if x["task"] == "image"
        ),
    },
}

out = HERE / "facts.json"
out.write_text(json.dumps(facts, ensure_ascii=False), encoding="utf-8")
print(f"facts.json {out.stat().st_size:,} bytes")
print("  bean:", facts["bean"]["rows"], "rows,", len(facts["bean"]["scores"]), "models")
print("  img:", facts["img"]["total"], "imgs,", len(facts["img"]["classes"]), "classes")
print("  power:", facts["power"]["days"], "days,", facts["power"]["splits"], "target:", facts["power"]["target"])
print("  core:", facts["core"]["direct"])

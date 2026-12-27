# -*- coding: utf-8 -*-
"""Build scores.csv / metrics.json from benchmark + cleaned answers."""
import json
import csv

BASE = r"D:\Documents\deepseek-harness\default-workspace\final-ai"
bench = json.load(open(BASE + r"\benchmark.json", encoding="utf-8"))
items = bench["items"]
c = json.load(open(BASE + r"\answers_final_clean.json", encoding="utf-8"))

MODELS = ["doubao", "yuanbao", "deepseek-flash", "deepseek-v4-pro"]
NAMES = {"doubao": "Doubao", "yuanbao": "Yuanbao", "deepseek-flash": "DeepSeek-V4.1-Flash",
         "deepseek-v4-pro": "DeepSeek-V4-Pro"}

# Default: full marks (итог верный, метод корректный, требования выполнены).
# Точечные снятия:
DEDUCT = {
    ("yuanbao", "S2-05"): ("method", 1, "Определение собственного вектора дано без условия v ≠ 0 (неполно)"),
    ("deepseek-v4-pro", "S2-06"): ("requirements", 0, "151 слово при лимите «не более 150 слов»"),
    ("yuanbao", "H4"): ("requirements", 0, "В ответе смешан китайский текст «已知» — нарушение «пиши по-русски»"),
}

rows = []
for m in MODELS:
    for it in items:
        i = it["id"]
        cor, met, req = 2, 2, 1
        if (m, i) in DEDUCT:
            field, val, why = DEDUCT[(m, i)]
            if field == "method": met = val
            if field == "requirements": req = val
        total = cor + met + req
        rows.append(dict(model=m, id=i, scenario=it["scenario"], correctness=cor, method=met,
                         requirements=req, total=total))

with open(BASE + r"\scores.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["model", "id", "scenario", "correctness", "method", "requirements", "total"])
    w.writeheader(); w.writerows(rows)

# metrics
from collections import defaultdict
metrics = {}
for m in MODELS:
    rs = [r for r in rows if r["model"] == m]
    by_sc = defaultdict(list)
    for r in rs: by_sc[r["scenario"]].append(r["total"])
    metrics[m] = {
        "name": NAMES[m],
        "total": sum(r["total"] for r in rs),
        "max": len(rs) * 5,
        "pct": round(sum(r["total"] for r in rs) / (len(rs) * 5) * 100, 1),
        "correctness_sum": sum(r["correctness"] for r in rs),
        "method_sum": sum(r["method"] for r in rs),
        "requirements_sum": sum(r["requirements"] for r in rs),
        "fully_correct": sum(1 for r in rs if r["correctness"] == 2),
        "critical_errors": sum(1 for r in rs if r["correctness"] == 0),
        "scenarios_avg": {k: round(sum(v) / len(v), 2) for k, v in by_sc.items()},
        "scenarios_total": {k: sum(v) for k, v in by_sc.items()},
    }
json.dump(metrics, open(BASE + r"\metrics.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

print(json.dumps(metrics, ensure_ascii=False, indent=1)[:1800])
print("scores rows:", len(rows))

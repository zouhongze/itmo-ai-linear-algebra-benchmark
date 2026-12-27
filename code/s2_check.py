# -*- coding: utf-8 -*-
import json
import re

BASE = r"D:\Documents\deepseek-harness\default-workspace\final-ai"
clean = json.load(open(BASE + r"\answers_final_clean.json", encoding="utf-8"))

CHECKS = {
    "S2-01": ["знак", "перестанов", "транспозиц", "чётн", "слагаем", "пример"],
    "S2-02": ["площад", "параллелограмм", "ориентац", "знак", "вырожд", "0"],
    "S2-03": ["линейно независим", "строк", "столбц", "ступенчат", "нулев"],
    "S2-04": ["транспонир", "A^T", "Aᵀ", "единичн", "ортонорм", "столбц", "длин"],
    "S2-05": ["Av", "A v", "собственн", "определитель", "det", "ненулев", "направлен"],
    "S2-06": ["расширенн", "элементарн", "ступенчат", "обратн", "подстанов", "треугольн"],
}

for i in ["S2-01", "S2-02", "S2-03", "S2-04", "S2-05", "S2-06"]:
    print("=" * 20, i)
    for m in clean:
        b = clean[m][i].lower()
        hits = [c for c in CHECKS[i] if c.lower() in b]
        print(f"  {m:16s} {len(hits)}/{len(CHECKS[i])}  hits={hits}")

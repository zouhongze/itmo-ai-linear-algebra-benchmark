# -*- coding: utf-8 -*-
import json
import re

BASE = r"D:\Documents\deepseek-harness\default-workspace\final-ai"
c = json.load(open(BASE + r"\answers_final_clean.json", encoding="utf-8"))

print("=== CJK chars in responses ===")
for m in c:
    for i in c[m]:
        t = c[m][i]
        k = re.findall(r"[\u4e00-\u9fff]+", t)
        if k:
            print(m, i, k[:5])

print("\n=== verification keyword rates ===")
for m in c:
    cnt = sum(1 for i in c[m] if any(w in c[m][i].lower() for w in ["проверк", "подстановк", "проверим", "проверьте"]))
    print(m, cnt, "/30")

print("\n=== Ответ presence for required items (23 items: all except S2-*, H5) ===")
for m in c:
    miss = [i for i in c[m] if not i.startswith("S2-") and i != "H5" and "Ответ" not in c[m][i]]
    print(m, "missing:", miss)

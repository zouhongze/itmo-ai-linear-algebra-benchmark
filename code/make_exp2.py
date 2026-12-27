# -*- coding: utf-8 -*-
"""Build second-experiment prompts (S1 + explicit self-verification requirement)."""
import json

BASE = r"D:\Documents\deepseek-harness\default-workspace\final-ai"
b = json.load(open(BASE + r"\benchmark.json", encoding="utf-8"))
s1 = [it for it in b["items"] if it["scenario"] == "S1"]
extra = "\nПосле решения обязательно выполни проверку: подставь найденный ответ в исходное условие (или пересчитай другим способом) и явно напиши строку «Проверка: …»."
exp2 = []
for it in s1:
    exp2.append({
        "id": it["id"],
        "scenario": it["scenario"],
        "prompt": it["prompt_used"] + extra,
        "baseline_prompt": it["prompt_used"],
    })
json.dump(exp2, open(BASE + r"\exp2_prompts.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("exp2 items:", len(exp2))

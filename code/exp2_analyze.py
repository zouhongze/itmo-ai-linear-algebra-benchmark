# -*- coding: utf-8 -*-
import json
import re

BASE = r"D:\Documents\deepseek-harness\default-workspace\final-ai"
bench = json.load(open(BASE + r"\benchmark.json", encoding="utf-8"))
items = {it["id"]: it for it in bench["items"]}


def body_yuanbao(t, prompt):
    idx = t.rfind(prompt[:50])
    b = t[idx + len(prompt):] if idx >= 0 else t
    b = b.replace("\\n", "\n")
    b = re.sub(r"\\uE[0-9A-Fa-f]{3}", " ", b)
    for mk in ["\n对话\n", "有问题，尽管问", "\uE0D2"]:
        j = b.find(mk)
        if j > 50:
            b = b[:j]
    return b.strip()


out = []
exp = {}
for fn, model in [("exp2_yuanbao.jsonl", "yuanbao"),
                  ("exp2_deepseek_deepseek-flash.jsonl", "deepseek-flash"),
                  ("exp2_deepseek_deepseek-v4-pro.jsonl", "deepseek-v4-pro")]:
    for line in open(BASE + "\\" + fn, encoding="utf-8"):
        r = json.loads(line)
        t = r.get("responseText") or r.get("response") or ""
        b = body_yuanbao(t, r["prompt"]) if model == "yuanbao" else t
        exp.setdefault(model, {})[r["id"]] = b

for m in exp:
    for i in exp[m]:
        b = exp[m][i]
        has = ("Проверка" in b) or ("проверк" in b.lower())
        wc = len(re.findall(r"[А-Яа-яЁёA-Za-z0-9]+", b))
        # last line with Ответ
        lines = [l.strip() for l in b.split("\n") if l.strip()]
        ans = next((l for l in reversed(lines) if l.lower().startswith("ответ")), lines[-1] if lines else "")
        out.append(f"{m} | {i} | prov={has} | words={wc} | {ans[:160]}")

open(BASE + r"\exp2_summary.txt", "w", encoding="utf-8").write("\n".join(out))
json.dump(exp, open(BASE + r"\exp2_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("ok")

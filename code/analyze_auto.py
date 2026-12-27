# -*- coding: utf-8 -*-
"""Compute automatic metrics / cleanup for the 96 responses."""
import json
import re

BASE = r"D:\Documents\deepseek-harness\default-workspace\final-ai"
bench = json.load(open(BASE + r"\benchmark.json", encoding="utf-8"))
items = {it["id"]: it for it in bench["items"]}
ans = json.load(open(BASE + r"\answers_clean.json", encoding="utf-8"))


def strip_ui(body):
    # remove literal \uE0xx escapes
    b = body.replace("\\n", "\n")
    b = re.sub(r"\\uE[0-9A-Fa-f]{3}", " ", b)
    # cut trailing UI: find earliest marker
    for m in ["\n对话\n", "\n快速\n", "随时随地", "深度思考", "\n项目\n", "发消息或按住"]:
        j = b.find(m)
        if j > 200:
            b = b[:j]
    # collapse whitespace
    b = re.sub(r"[ \t]+", " ", b)
    b = re.sub(r"\n{2,}", "\n", b)
    return b.strip()


def words(b):
    return len(re.findall(r"[А-Яа-яЁёA-Za-z0-9]+", b))


def russian_share(b):
    ru = len(re.findall(r"[А-Яа-яЁё]", b))
    lat = len(re.findall(r"[A-Za-z]", b))
    cjk = len(re.findall(r"[\u4e00-\u9fff]", b))
    tot = ru + lat + cjk
    return round(ru / tot, 2) if tot else 0


print("MODEL | len | words | rus | hasOtvet")
for m in ans:
    ws = [words(strip_ui(ans[m][i]["body"])) for i in items]
    has = sum(1 for i in items if "Ответ" in ans[m][i]["body"] or "Ответ" in ans[m][i]["body"])
    print(m, sum(ws) // len(ws), "avg words", sum(ws), "hasOtvet", has)

# S2 word counts per model
print("\nS2 word counts (limit 150):")
for m in ans:
    row = []
    for i in ["S2-01", "S2-02", "S2-03", "S2-04", "S2-05", "S2-06"]:
        b = strip_ui(ans[m][i]["body"])
        row.append(words(b))
    print(m, row, sum(x > 150 for x in row), "over")

# cleaned bodies
clean = {m: {i: strip_ui(ans[m][i]["body"]) for i in items} for m in ans}
json.dump(clean, open(BASE + r"\answers_final_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# Russian share by model
for m in ans:
    sh = [russian_share(clean[m][i]) for i in items]
    print(m, "avg rus share", round(sum(sh) / len(sh), 2), "min", min(sh))

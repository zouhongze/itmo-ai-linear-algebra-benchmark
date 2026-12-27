# -*- coding: utf-8 -*-
"""Extract clean answer text + final answer line for all 96 responses."""
import json
import re

BASE = r"D:\Documents\deepseek-harness\default-workspace\final-ai"
bench = json.load(open(BASE + r"\benchmark.json", encoding="utf-8"))
items = {it["id"]: it for it in bench["items"]}


def clean_web(text, kind):
    # cut everything before the prompt (sidebar etc.)
    p = "Вычисли"  # generic start? better: find last occurrence of prompt prefix
    return text


def extract_answer_body(text, prompt, kind):
    # find the last occurrence of a distinctive prompt prefix
    prefix = prompt[:50]
    idx = text.rfind(prefix)
    if idx < 0:
        # try shorter
        prefix = prompt[:30]
        idx = text.rfind(prefix)
    if idx < 0:
        return text
    body = text[idx + len(prompt):].strip("\n ")
    # cut trailing UI
    cut_markers = ["Notifications alt+T", "发消息或", "有问题，尽管问", "内容由AI生成", "立即下载App", "安装电脑版"]
    cut_at = len(body)
    for m in cut_markers:
        j = body.find(m)
        if j >= 0 and j < cut_at:
            cut_at = j
    body = body[:cut_at]
    # collapse the ￼ noise and control glyphs
    body = body.replace("￼", " ").replace("\\n", "\n")
    body = re.sub(r"[\uE000-\uF8FF]", " ", body)
    return body.strip()


def final_answer_line(body):
    lines = [l.strip() for l in body.split("\n") if l.strip()]
    # find last line starting with Ответ (case-insens)
    for l in reversed(lines):
        if l.lower().startswith("ответ"):
            return l[:400]
    # fallback: last non-empty line
    return lines[-1][:400] if lines else ""


allrec = {}
for fn, model in [("raw_doubao.jsonl", "doubao"), ("raw_yuanbao.jsonl", "yuanbao")]:
    for line in open(BASE + "\\" + fn, encoding="utf-8"):
        if not line.strip():
            continue
        r = json.loads(line)
        body = extract_answer_body(r["responseText"], r["prompt"], model)
        allrec.setdefault(model, {})[r["id"]] = {"body": body, "final": final_answer_line(body)}

for model in ["deepseek-flash", "deepseek-v4-pro"]:
    for line in open(BASE + rf"\raw_deepseek_{model}.jsonl", encoding="utf-8"):
        if not line.strip():
            continue
        r = json.loads(line)
        body = (r.get("response") or "").strip()
        allrec.setdefault(model, {})[r["id"]] = {"body": body, "final": final_answer_line(body)}

json.dump(allrec, open(BASE + r"\answers_clean.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# compact table for review
rows = []
for model in ["doubao", "yuanbao", "deepseek-flash", "deepseek-v4-pro"]:
    for i in items:
        rec = allrec.get(model, {}).get(i, {})
        rows.append(f"[{model} | {i}] {rec.get('final','<none>')[:350]}")
open(BASE + r"\final_lines.txt", "w", encoding="utf-8").write("\n".join(rows))
print("models:", {m: len(v) for m, v in allrec.items()})
print("empty finals:", [(m, i) for m in allrec for i in allrec[m] if not allrec[m][i]["final"]])

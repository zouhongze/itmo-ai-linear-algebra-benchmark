# -*- coding: utf-8 -*-
"""Run two DeepSeek models on all 24 benchmark items via API."""
import json
import time
import urllib.request

import os

BASE = r"D:\Documents\deepseek-harness\default-workspace\final-ai"
KEY = os.environ.get("DEEPSEEK_API_KEY", "")   # ключ берётся из переменной окружения
bench = json.load(open(BASE + r"\benchmark.json", encoding="utf-8"))
items = bench["items"]

for model in ["deepseek-flash", "deepseek-v4-pro"]:
    outpath = BASE + rf"\raw_deepseek_{model}.jsonl"
    done = set()
    try:
        for line in open(outpath, encoding="utf-8"):
            if line.strip():
                done.add(json.loads(line)["id"])
    except FileNotFoundError:
        pass
    print(model, "already done:", len(done), flush=True)
    with open(outpath, "a", encoding="utf-8") as f:
        for it in items:
            if it["id"] in done:
                continue
            body = json.dumps({
                "model": model,
                "messages": [{"role": "user", "content": it["prompt_used"]}],
            }).encode("utf-8")
            rec = {"id": it["id"], "scenario": it["scenario"], "model": model,
                   "prompt": it["prompt_used"]}
            try:
                req = urllib.request.Request(
                    "https://api.deepseek.com/chat/completions",
                    data=body,
                    headers={"Content-Type": "application/json",
                             "Authorization": "Bearer " + KEY},
                    method="POST",
                )
                with urllib.request.urlopen(req, timeout=300) as r:
                    resp = json.loads(r.read().decode("utf-8"))
                rec["response"] = resp["choices"][0]["message"]["content"]
                rec["usage"] = resp.get("usage")
                rec["error"] = None
                rec["model_returned"] = resp.get("model")
            except Exception as e:
                rec["response"] = None
                rec["error"] = str(e)
                rec["usage"] = None
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
            f.flush()
            print(model, it["id"], "ok" if rec.get("response") else rec.get("error", "")[:120], flush=True)
            time.sleep(1.5)
print("ALL DEEPSEEK DONE")

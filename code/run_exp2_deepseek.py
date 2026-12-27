# -*- coding: utf-8 -*-
"""Run second experiment on DeepSeek two models."""
import json
import time
import urllib.request

import os

BASE = r"D:\Documents\deepseek-harness\default-workspace\final-ai"
KEY = os.environ.get("DEEPSEEK_API_KEY", "")   # ключ берётся из переменной окружения
exp2 = json.load(open(BASE + r"\exp2_prompts.json", encoding="utf-8"))

for model in ["deepseek-flash", "deepseek-v4-pro"]:
    outpath = BASE + rf"\exp2_deepseek_{model}.jsonl"
    done = set()
    try:
        done = {json.loads(l)["id"] for l in open(outpath, encoding="utf-8") if l.strip()}
    except FileNotFoundError:
        pass
    with open(outpath, "a", encoding="utf-8") as f:
        for it in exp2:
            if it["id"] in done:
                continue
            body = json.dumps({"model": model, "messages": [{"role": "user", "content": it["prompt"]}]}).encode()
            req = urllib.request.Request("https://api.deepseek.com/chat/completions", data=body,
                                         headers={"Content-Type": "application/json",
                                                  "Authorization": "Bearer " + KEY}, method="POST")
            try:
                with urllib.request.urlopen(req, timeout=300) as r:
                    resp = json.loads(r.read().decode("utf-8"))
                rec = {"id": it["id"], "scenario": it["scenario"], "model": model,
                       "prompt": it["prompt"], "response": resp["choices"][0]["message"]["content"],
                       "usage": resp.get("usage"), "error": None}
            except Exception as e:
                rec = {"id": it["id"], "scenario": it["scenario"], "model": model,
                       "prompt": it["prompt"], "response": None, "error": str(e)}
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
            f.flush()
            print(model, it["id"], "ok" if rec.get("response") else str(rec.get("error"))[:100], flush=True)
            time.sleep(1.5)
print("EXP2 DEEPSEEK DONE")

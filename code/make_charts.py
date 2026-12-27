# -*- coding: utf-8 -*-
"""Charts for the final project."""
import json
import re
import statistics
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

BASE = r"D:\Documents\deepseek-harness\default-workspace\final-ai"
M = json.load(open(BASE + r"\metrics.json", encoding="utf-8"))
c = json.load(open(BASE + r"\answers_final_clean.json", encoding="utf-8"))
MODELS = ["doubao", "yuanbao", "deepseek-flash", "deepseek-v4-pro"]
SHORT = {"doubao": "Doubao", "yuanbao": "Yuanbao",
         "deepseek-flash": "DeepSeek-V4.1-Flash", "deepseek-v4-pro": "DeepSeek-V4-Pro"}
SHORT2 = {"doubao": "Doubao", "yuanbao": "Yuanbao", "deepseek-flash": "DS-V4.1-Flash",
          "deepseek-v4-pro": "DS-V4-Pro"}
COLOR = {"doubao": "#4C72B0", "yuanbao": "#DD8452",
         "deepseek-flash": "#55A868", "deepseek-v4-pro": "#C44E52"}

plt.rcParams["font.family"] = "DejaVu Sans"
plt.rcParams["figure.dpi"] = 150

# ── 1. overall total ────────────────────────────────────────────────
fig, ax = plt.subplots(figsize=(8, 4.2))
names = [SHORT2[m] for m in MODELS]
tot = [M[m]["total"] for m in MODELS]
bars = ax.bar(names, tot, color=[COLOR[m] for m in MODELS])
ax.set_ylim(0, 165)
ax.set_ylabel("Баллы (из 150)")
ax.set_title("Итоговый счёт по benchmark (30 задач × 5 баллов)")
for b, v in zip(bars, tot):
    ax.text(b.get_x() + b.get_width() / 2, v + 2, f"{v}", ha="center", va="bottom", fontweight="bold")
plt.tight_layout()
plt.savefig(BASE + r"\chart_total.png"); plt.close()

# ── 2. per scenario average ─────────────────────────────────────────
scen = ["S1", "S2", "S3", "S4", "S5"]
labels = ["S1 Вычисление", "S2 Объяснение", "S3 Поиск ошибки", "S4 Граничный", "S5 Сложные"]
x = list(range(len(scen)))
w = 0.2
fig, ax = plt.subplots(figsize=(10, 4.8))
for k, m in enumerate(MODELS):
    vals = [M[m]["scenarios_avg"][s] for s in scen]
    ax.bar([i + (k - 1.5) * w for i in x], vals, width=w, label=SHORT2[m], color=COLOR[m])
ax.set_xticks(x); ax.set_xticklabels(labels, fontsize=9)
ax.set_ylim(4.5, 5.05)
ax.set_ylabel("Средний балл за задачу (из 5)")
ax.set_title("Средний балл по сценариям")
ax.legend(fontsize=8, ncol=4, loc="upper center", bbox_to_anchor=(0.5, -0.12))
plt.tight_layout()
plt.savefig(BASE + r"\chart_scenarios.png"); plt.close()

# ── 3. criteria stack ───────────────────────────────────────────────
fig, ax = plt.subplots(figsize=(8, 3.6))
cor = [M[m]["correctness_sum"] for m in MODELS]
met = [M[m]["method_sum"] for m in MODELS]
req = [M[m]["requirements_sum"] for m in MODELS]
ax.barh(names, cor, color="#2E6DA4", label="Корректность (60)")
ax.barh(names, met, left=cor, color="#70B36C", label="Метод (60)")
ax.barh(names, req, left=[a + b for a, b in zip(cor, met)], color="#E0A83A", label="Требования (30)")
for i, m in enumerate(MODELS):
    ax.text(152, i, f"{M[m]['total']}/150", va="center", fontsize=9)
ax.set_xlim(0, 170)
ax.set_title("Баллы по критериям")
ax.legend(fontsize=8, loc="lower right")
plt.tight_layout()
plt.savefig(BASE + r"\chart_criteria.png"); plt.close()

# ── 4. average response length (words) ──────────────────────────────
def words(b): return len(re.findall(r"[А-Яа-яЁёA-Za-z0-9]+", b or ""))
avgw = {m: round(statistics.mean(words(c[m][i]) for i in c[m]), 1) for m in MODELS}
json.dump({"avg_words": avgw}, open(BASE + r"\word_stats.json", "w", encoding="utf-8"), ensure_ascii=False)
fig, ax = plt.subplots(figsize=(7, 3.6))
ax.bar(names, [avgw[m] for m in MODELS], color=[COLOR[m] for m in MODELS])
ax.set_ylabel("Средняя длина ответа, слов")
ax.set_title("Средняя длина ответа (30 задач)")
for i, m in enumerate(MODELS):
    ax.text(i, avgw[m] + 1, str(avgw[m]), ha="center", va="bottom", fontsize=9)
plt.tight_layout()
plt.savefig(BASE + r"\chart_lengths.png"); plt.close()

# ── 5. exp2: verification presence baseline vs exp2 ─────────────────
exp = json.load(open(BASE + r"\exp2_clean.json", encoding="utf-8"))
# baseline S1 verification mentions
base_ver = {}
for m in MODELS:
    base_ver[m] = sum(1 for i in ["S1-01", "S1-02", "S1-03", "S1-04", "S1-05", "S1-06"]
                      if "проверк" in c[m][i].lower())
exp_ver = {m: sum(1 for i in exp[m] if "проверк" in exp[m][i].lower()) for m in exp}
print("base_ver:", base_ver, "exp_ver:", exp_ver)

mods2 = [m for m in MODELS if m in exp]
fig, ax = plt.subplots(figsize=(8, 4))
x = list(range(len(mods2)))
b1 = [base_ver[m] for m in mods2]; b2 = [exp_ver[m] for m in mods2]
ax.bar([i - 0.2 for i in x], b1, width=0.4, label="Базовый промпт", color="#8FAAD6")
ax.bar([i + 0.2 for i in x], b2, width=0.4, label="Промпт + «Проверка»", color="#2E6DA4")
for i in x:
    ax.text(i - 0.2, b1[i] + 0.1, str(b1[i]), ha="center")
    ax.text(i + 0.2, b2[i] + 0.1, str(b2[i]), ha="center")
ax.set_xticks(x); ax.set_xticklabels([SHORT2[m] for m in mods2])
ax.set_ylabel("Задач с явной проверкой (из 6)"); ax.set_ylim(0, 7)
ax.set_title("Эксперимент 2: явная самопроверка в ответах (сценарий S1)")
ax.legend(fontsize=8)
plt.tight_layout()
plt.savefig(BASE + r"\chart_exp2_verify.png"); plt.close()

# ── 6. exp2 word count ──────────────────────────────────────────────
def words_exp(b): return len(re.findall(r"[А-Яа-яЁёA-Za-z0-9]+", b or ""))
print("exp2 avg words:", {m: round(statistics.mean(words_exp(exp[m][i]) for i in exp[m]), 1) for m in mods2})
json.dump({"exp2_verification": exp_ver, "baseline_verification": base_ver,
           "exp2_avg_words": {m: round(statistics.mean(words_exp(exp[m][i]) for i in exp[m]), 1) for m in mods2}},
          open(BASE + r"\exp2_metrics.json", "w", encoding="utf-8"), ensure_ascii=False)
print("charts done")

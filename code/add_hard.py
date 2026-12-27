# -*- coding: utf-8 -*-
import json

BASE = r"D:\Documents\deepseek-harness\default-workspace\final-ai"
b = json.load(open(BASE + r"\benchmark.json", encoding="utf-8"))
suffix = "\n" + b["meta"]["prompt_suffix"]

H = [
    dict(id="H1", scenario="S5",
         prompt="Вычисли определитель матрицы A = [[1, 2, 3, 4], [2, 3, 4, 1], [3, 4, 1, 2], [4, 1, 2, 3]].\nПиши по-русски. В конце обязательно добавь строку «Ответ: …» с числом.",
         reference="160",
         key="160",
         checks="Определитель 4×4 = 160."),
    dict(id="H2", scenario="S5",
         prompt="Найди матрицу A¹⁰ для A = [[2, 1], [1, 2]].\nПиши по-русски. В конце: «Ответ: …».",
         reference="[[29525, 29524], [29524, 29525]]",
         key="29525, 29524",
         checks="A^10 = [[29525, 29524], [29524, 29525]] (через спектр 3,1)."),
    dict(id="H3", scenario="S5",
         prompt="При каких значениях параметра a система уравнений\nx + y + az = 1,\nx + ay + z = 1,\nax + y + z = 1\nимеет бесконечно много решений?\nПиши по-русски. В конце: «Ответ: …».",
         reference="a = 1",
         key="a=1",
         checks="det = −(a−1)²(a+2); при a=1 rank=1=rank aug → бесконечно много; при a=−2 — нет решений."),
    dict(id="H4", scenario="S5",
         prompt="Найди собственные значения матрицы A = [[2, 1, 1], [1, 2, 1], [1, 1, 2]] и выясни, диагонализуема ли она.\nПиши по-русски. В конце: «Ответ: …».",
         reference="λ = 4, 1 (кратность 2); диагонализуема",
         key="4, 1, 1; да",
         checks="λ: 4,1,1; диагонализуема (3 независимых собственных вектора)."),
    dict(id="H5", scenario="S5",
         prompt="Докажи: если матрица A удовлетворяет условию A² = A, то каждое её собственное значение равно 0 или 1.\nПиши по-русски.",
         reference="Пусть Av=λv, v≠0. Тогда A²v=λ²v, но A²v=Av=λv ⇒ λ²=λ ⇒ λ∈{0,1}.",
         key="Av=λv; λ²=λ",
         checks="Доказательство: A²v=λ²v и A²v=Av=λv ⇒ λ²=λ ⇒ λ=0 или 1."),
    dict(id="H6", scenario="S5",
         prompt="Найди собственные значения матрицы A = [[0, −1], [1, 0]] над полем действительных чисел.\nПиши по-русски. В конце: «Ответ: …».",
         reference="Действительных нет: λ² + 1 = 0 ⇒ λ = ±i",
         key="нет действительных; ±i",
         checks="Действительных собственных значений нет; λ²+1=0 → ±i."),
]
for it in H:
    if not any(x["id"] == it["id"] for x in b["items"]):
        it["max"] = 5
        it["prompt_used"] = it["prompt"] + suffix
        b["items"].append(it)

b["meta"]["scenarios"]["S5"] = "Сложные (дополнительный блок)"
b["meta"]["note_hard"] = "Дополнительный блок из 6 более трудных задач (после анализа первых 24 — потолок). Не входит в основные 4 сценария."
json.dump(b, open(BASE + r"\benchmark.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("total items:", len(b["items"]))
print([i["id"] for i in b["items"]][-6:])

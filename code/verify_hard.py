# -*- coding: utf-8 -*-
import sympy as sp
import json

M = sp.Matrix
out = []

A1 = M([[1,2,3,4],[2,3,4,1],[3,4,1,2],[4,1,2,3]])
out.append(f"H1 det = {A1.det()}")

A2 = M([[2,1],[1,2]])
out.append(f"H2 A^10 = {(A2**10).tolist()}, A^10 exact: {A2**10}")

a = sp.symbols('a')
A3 = M([[1,1,a],[1,a,1],[a,1,1]])
out.append(f"H3 det = {sp.factor(A3.det())}")
# solve det=0
out.append(f"H3 det=0 -> {sp.solve(sp.Eq(A3.det(),0), a)}")
for av in [1, -2]:
    M2 = A3.subs(a, av)
    b = M([1,1,1])
    out.append(f" a={av}: rank(A)={M2.rank()}, rank(A|b)={M2.row_join(b).rank()}, rank aug = {M2.row_join(b).rank()}")

A4 = M([[2,1,1],[1,2,1],[1,1,2]])
out.append(f"H4 eigen = {A4.eigenvals()}, diag={A4.is_diagonalizable()}")

A6 = M([[0,-1],[1,0]])
out.append(f"H6 charpoly={A6.charpoly().as_expr()}, eigen={A6.eigenvals()}")

open(r"D:\Documents\deepseek-harness\default-workspace\final-ai\verify_hard.txt", "w", encoding="utf-8").write("\n".join(out))
print("ok")

# -*- coding: utf-8 -*-
import sympy as sp

M = sp.Matrix
out = []

A = M([[2, -1, 3], [0, 4, -2], [5, 1, 1]])
out.append(f"S1-01 det = {A.det()}")

A2 = M([[1, 2, 3], [0, 1, 4], [5, 6, 0]])
out.append(f"S1-02 det = {A2.det()}, inverse = {A2.inv().tolist()}")

b = M([14, 14, 17])
out.append(f"S1-03 solution = {A2.LUsolve(b).T}")

A4 = M([[4, 1], [2, 3]])
out.append(f"S1-04 eigenvalues = {A4.eigenvals()}")

A5 = M([[1, 2, 3, 4], [2, 4, 6, 8], [1, 0, 1, 2]])
out.append(f"S1-05 rank = {A5.rank()}")

A6 = M([[1, 2], [3, 4]])
B6 = M([[2, 0], [1, -1]])
out.append(f"S1-06 A*B = {(A6*B6).tolist()}")

out.append(f"S3-01 det [[1,2],[3,4]] = {M([[1,2],[3,4]]).det()}")
out.append(f"S3-02 inv [[2,1],[1,1]] = {M([[2,1],[1,1]]).inv().tolist()}")
out.append(f"S3-03 charpoly [[2,1],[1,2]] = {M([[2,1],[1,2]]).charpoly().as_expr()}, roots={sp.solve(M([[2,1],[1,2]]).charpoly().as_expr())}")
out.append(f"S3-04 solve x+y=3,2x-y=0 -> {sp.solve([sp.Eq(sp.Symbol('x')+sp.Symbol('y'),3), sp.Eq(2*sp.Symbol('x')-sp.Symbol('y'),0)])}")
out.append(f"S3-05 rank = {M([[1,2,3],[2,4,6],[1,0,1]]).rank()}")

out.append(f"S4-01 det [[1,2],[2,4]] = {M([[1,2],[2,4]]).det()}")
x, y, z = sp.symbols('x y z')
s42 = sp.solve([sp.Eq(x+y+z,1), sp.Eq(2*x+2*y+2*z,2), sp.Eq(x-y,0)], [x,y,z])
out.append(f"S4-02 solution: {s42}")
out.append(f"S4-03 no-solution check: {sp.solve([sp.Eq(x+y,1), sp.Eq(x+y,2)], [x,y])}")
A44 = M([[1,1],[0,1]])
out.append(f"S4-04 eigen={A44.eigenvals()}, diag={A44.is_diagonalizable()}, eigenspaces={A44.eigenvects()}")
out.append(f"S4-05 det basis matrix={M([[1,2,0],[0,1,2],[1,3,2]]).det()}")
A46 = M([[1,1],[1,-1]])
out.append(f"S4-06 A^T A = {(A46.T*A46).tolist()}, orthogonal? {A46* A46.T == sp.eye(2)}")

open(r"D:\Documents\deepseek-harness\default-workspace\final-ai\verify_answers.txt", "w", encoding="utf-8").write("\n".join(out))
print("ok")

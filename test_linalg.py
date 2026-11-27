"""Tests de linalg_scratch.py. Lance :  python test_linalg.py
Chaque ligne "OK" ou "A REVOIR" te dit si la fonction est bonne.
Une fonction pas encore ecrite affiche "A REVOIR" : c'est normal.
"""
import math
import numpy as np
import linalg_scratch as L


def check(nom, test):
    try:
        ok = bool(test())
    except Exception:
        ok = False  # fonction pas encore ecrite, ou resultat faux
    print(("OK        " if ok else "A REVOIR  ") + nom)


def close(M, N):
    return np.allclose(np.array(M, dtype=float), np.array(N, dtype=float))


def raises_value_error(f):
    try:
        f()
    except ValueError:
        return True
    return False


# ---------------------------------------------------------------------
print("--- Partie A : vecteurs")
check("dot_loop([1,2,3], [4,5,6]) = 32", lambda: L.dot_loop(np.array([1, 2, 3]), np.array([4, 5, 6])) == 32)
check("norm_loop([3,4]) = 5", lambda: math.isclose(L.norm_loop(np.array([3, 4])), 5.0))
check("distance([1,2], [4,6]) = 5", lambda: math.isclose(L.distance(np.array([1, 2]), np.array([4, 6])), 5.0))
check("cosine_sim([1,0], [1,1]) = 0.7071", lambda: math.isclose(L.cosine_sim(np.array([1, 0]), np.array([1, 1])), math.sqrt(2) / 2))
check("angle_deg([1,0], [1,1]) = 45", lambda: math.isclose(L.angle_deg(np.array([1, 0]), np.array([1, 1])), 45.0))

# ---------------------------------------------------------------------
print("--- Partie B : matrices")
check("identity(3)", lambda: L.identity(3) == [[1, 0, 0], [0, 1, 0], [0, 0, 1]])

A23 = [[1, 2, 3], [4, 5, 6]]
check("transpose 2x3 -> 3x2", lambda: L.transpose(A23) == [[1, 4], [2, 5], [3, 6]])
check("transpose(transpose(A)) = A", lambda: L.transpose(L.transpose(A23)) == A23)

# Example 2.3 du livre (MML p. 23)
A = [[1, 2, 3], [3, 2, 1]]
B = [[0, 2], [1, -1], [0, 1]]
check("matmul : AB du livre", lambda: L.matmul(A, B) == [[2, 3], [2, 5]])
check("matmul : BA du livre", lambda: L.matmul(B, A) == [[6, 4, 2], [-2, 0, 2], [3, 2, 1]])
check("matmul : A fois identite = A", lambda: L.matmul(A, L.identity(3)) == A)
check("matmul : tailles incompatibles -> ValueError", lambda: raises_value_error(lambda: L.matmul(A, A)))

rng = np.random.default_rng(0)
X = rng.integers(-5, 6, (3, 4)).tolist()
Y = rng.integers(-5, 6, (4, 2)).tolist()
check("matmul : 3x4 fois 4x2 comme NumPy", lambda: close(L.matmul(X, Y), np.array(X) @ np.array(Y)))
check("(XY)^T = Y^T X^T", lambda: close(L.transpose(L.matmul(X, Y)), L.matmul(L.transpose(Y), L.transpose(X))))

check("det2([[1,2],[3,4]]) = -2", lambda: L.det2([[1, 2], [3, 4]]) == -2)
check("det2([[2,0],[0,3]]) = 6", lambda: L.det2([[2, 0], [0, 3]]) == 6)
check("det2 matrice singuliere = 0", lambda: L.det2([[1, 2], [2, 4]]) == 0)

M = [[4, 7], [2, 6]]
check("inverse2([[4,7],[2,6]])", lambda: close(L.inverse2(M), [[0.6, -0.7], [-0.2, 0.4]]))
check("M fois son inverse = identite", lambda: close(L.matmul(M, L.inverse2(M)), L.identity(2)))
check("inverse2 singuliere -> ValueError", lambda: raises_value_error(lambda: L.inverse2([[1, 2], [2, 4]])))

print("\nQuand tout est OK : git add, git commit, et ecris ton journal.")
"""TP S01 - Lundi : vecteurs et matrices avec NumPy (70 min)

Mode d'emploi : remplace chaque `None` par ta reponse, puis lance
    python tp_lundi_s01.py
Chaque ligne "OK" ou "A REVOIR" te dit si ta reponse est bonne.
Essaie d'abord sans chercher, puis regarde la doc NumPy si tu bloques.
"""
import math
import numpy as np


def check(nom, test):
    try:
        ok = bool(test())
    except Exception:
        ok = False  # reponse pas encore remplie ou incorrecte
    print(("OK        " if ok else "A REVOIR  ") + nom)


# =====================================================================
# PARTIE 1 (25 min) : retrouver l'Example 2.3 du livre (MML p. 23)
# =====================================================================
A = np.array([[1, 2, 3], [3, 2, 1]])
B = np.array([[0, 2], [1, -1], [0, 1]])

# 1.1 Donne les tailles (lignes, colonnes) de A et de B, sans utiliser .shape
shape_A = (2, 3)  # TODO
shape_B = (3, 2)  # TODO
check("1.1 tailles de A et B", lambda: shape_A == A.shape and shape_B == B.shape)

# 1.2 Calcule AB avec le produit matriciel (indice : l'operateur @)
AB = A@B # TODO
shape_AB = AB.shape
print(shape_AB)
check("1.2 AB", lambda: np.array_equal(AB, [[2, 3], [2, 5]]))

# 1.3 Calcule BA et donne sa taille. Que remarques-tu par rapport a AB ?
BA = B@A # TODO
shape_BA = BA.shape  # TODO
print(shape_BA)
check("1.3 BA", lambda: np.array_equal(BA, [[6, 4, 2], [-2, 0, 2], [3, 2, 1]]) and shape_BA == (3, 3))

# 1.4 Que se passe-t-il avec A * B ? (rien a remplir : lis le message)
try:
    A * B
    message = "pas d'erreur"
except ValueError as e:
    message = str(e)
print("1.4 message d'erreur de A * B :", message)
# -> Ecris dans ton journal, avec tes mots, pourquoi cette erreur apparait.

# 1.5 Meme matrices M et N : calcule le produit case par case ET le produit matriciel
M = np.array([[1, 2], [3, 4]])
N = np.array([[5, 6], [7, 8]])
case_par_case = M * N #TODO
print(case_par_case)
print(case_par_case.shape)
produit_matriciel = M @ N  # TODO
print(produit_matriciel)
print(produit_matriciel.shape)
check("1.5 case par case", lambda: np.array_equal(case_par_case, [[5, 12], [21, 32]]))
check("1.5 produit matriciel", lambda: np.array_equal(produit_matriciel, [[19, 22], [43, 50]]))

# 1.6 Soit X de taille 3x4. Combien de lignes doit avoir Y pour que X @ Y existe ?
#     Si Y est de taille 4x2, quelle est la taille de X @ Y ?
lignes_Y = 4  # TODO
shape_XY = (3,2)  # TODO
check("1.6 regle des tailles", lambda: lignes_Y == 4 and shape_XY == (np.ones((3, 4)) @ np.ones((4, 2))).shape)

# =====================================================================
# PARTIE 2 (30 min) : vecteurs - somme, produit scalaire, norme
# =====================================================================
v = np.array([3, 4])
w = np.array([1, -2])

# 2.1 Somme, multiple et combinaison lineaire
somme = (4,2)  # TODO
triple_v = (9,12)  # TODO
combinaison = (3,14)  # TODO
check("2.1 somme", lambda: np.array_equal(somme, [4, 2]))
check("2.1 triple", lambda: np.array_equal(triple_v, [9, 12]))
check("2.1 combinaison 2v - 3w", lambda: np.array_equal(combinaison, [3, 14]))


# 2.2 Produit scalaire ecrit a la main avec une boucle for (sans np.dot) :
#     multiplie les composantes une a une, puis additionne.
def dot_loop(a, b):
    Total = 0
    for i in range(len(a)) :
        Total += a[i] * b[i]
    return Total  # TODO


check("2.2 dot_loop", lambda: dot_loop(v, w) == -5)


# 2.3 Norme (longueur) ecrite a la main : racine de la somme des carres.
def norm_loop(a):
    total = 0
    for i in range(len(a)) :
        total += a[i]**2
    return math.sqrt(total)  # TODO


check("2.3 norm_loop", lambda: math.isclose(norm_loop(v), 5.0))

# 2.4 Verifie avec NumPy (np.dot et np.linalg.norm)
np_dot = np.dot(v, w)  # TODO
np_norm = np.linalg.norm(v) # TODO
check("2.4 np.dot = dot_loop", lambda: np_dot is not None and np_dot == dot_loop(v, w))
check("2.4 np.linalg.norm = norm_loop", lambda: math.isclose(np_norm, norm_loop(v)))

# 2.5 Vecteur unitaire : divise v par sa norme
unit_v = v / np_norm  # TODO
check("2.5 vecteur unitaire", lambda: math.isclose(np.linalg.norm(unit_v), 1.0))

# 2.6 Trouve u2 non nul, orthogonal a u1 (produit scalaire = 0)
u1 = np.array([1, 2])
u2 = (2, -1)  # TODO
check("2.6 orthogonal", lambda: np.dot(u1, u2) == 0 and bool(np.any(u2 != 0)))

# =====================================================================
# PARTIE 3 (15 min) : erreurs de taille et vecteurs colonnes
# =====================================================================
# 3.1 Que se passe-t-il quand on additionne deux vecteurs de tailles differentes ?
try:
    np.array([1, 2, 3]) + np.array([1, 2])
    message = "pas d'erreur"
except ValueError as e:
    message = str(e)
print("3.1 message d'erreur de la somme :", message)

# 3.2 Transforme v (forme (2,)) en vecteur colonne de forme (2, 1)
col_v = v.reshape(2, 1)  # TODO
check("3.2 vecteur colonne", lambda: col_v.shape == (2, 1))

# 3.3 Calcule (col_v transposee) @ col_v. Compare avec np_norm ** 2.
gram = col_v.T @ col_v  # TODO
print(gram)
print(col_v.T)
check("3.3 v^T v", lambda: np.array_equal(gram, [[25]]))

print("\nFini ? Ecris 3 lignes dans ton journal : compris / flou / a revoir demain.")
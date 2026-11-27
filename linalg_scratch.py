"""linalg_scratch.py - ma mini-bibliotheque d'algebre lineaire, ecrite a la main.

Regles du jeu :
- Les matrices sont des listes de listes : [[1, 2], [3, 4]] est une matrice 2x2.
- Pour les fonctions de la partie B, pas de NumPy : tu ecris les boucles toi-meme.
  (NumPy ne sert qu'a verifier, dans test_linalg.py.)
- Lance les tests avec :  python test_linalg.py
"""
import math
import numpy as np

# =====================================================================
# PARTIE A : tes fonctions de la semaine (vecteurs)
# Colle ici TES versions ecrites pendant les TP du lundi et du mardi,
# sans les print de debug.
# =====================================================================


def dot_loop(a, b):
    """Produit scalaire de a et b, avec une boucle for."""
    Total = 0
    for i in range(len(a)) :
        Total += a[i] * b[i]

    return Total

def norm_loop(a):
    """Norme (longueur) du vecteur a."""
    total = 0
    for i in range(len(a)) :
        total += a[i]**2

    return math.sqrt(total)


def distance(a, b):
    """Distance entre a et b (norme de la difference)."""
    diff = b - a

    return np.linalg.norm(diff)


def cosine_sim(a, b):
    """cos(theta) entre a et b = (a . b) / (|a| |b|)."""
    scalar = dot_loop(a, b)
    norme_a = norm_loop(a)
    norme_b = norm_loop(b)

    costheta = scalar/(norme_a * norme_b)

    return costheta
    


def angle_deg(a, b):
    """Angle entre a et b, en degres."""
    c = cosine_sim(a,b)
    c = np.clip(c, -1, 1)

    angle_rad = math.acos(c)

    angle_degre = math.degrees(angle_rad)

    return angle_degre


# =====================================================================
# PARTIE B : les matrices (a ecrire)
# =====================================================================


def identity(n):
    """Matrice identite n x n : des 1 sur la diagonale, des 0 ailleurs.
    Exemple : identity(2) -> [[1, 0], [0, 1]]
    """
    I = []
    for i in range(n) :
        ligne = []
        for j in range(n) :
            if i == j :
                ligne.append(1)
            else :
                ligne.append(0)
        I.append(ligne)
    return I  # TODO


def transpose(A):
    """Transposee de A : les lignes deviennent les colonnes (MML Definition 2.4).
    Exemple : transpose([[1, 2, 3], [4, 5, 6]]) -> [[1, 4], [2, 5], [3, 6]]
    Indice : si A est m x n, le resultat est n x m, et resultat[j][i] = A[i][j].
    """
    m = len(A)
    n = len(A[0])
    T = []

    for j in range(n) :
        ligne = []
        for i in range(m) :
            ligne.append(A[i][j])
        T.append(ligne)
    return T # TODO


def matmul(A, B):
    """Produit matriciel A B (MML equation 2.13).
    - Si le nombre de colonnes de A est different du nombre de lignes de B,
      leve une erreur : raise ValueError("tailles incompatibles")
    - Sinon, C[i][j] = somme sur l de A[i][l] * B[l][j]
    Indice : trois boucles imbriquees (i, j, l). Cree d'abord C pleine de zeros
    de taille (lignes de A) x (colonnes de B).
    """
    ligne_A = len(A)
    colonne_A = len(A[0])
    ligne_B = len(B)
    colonne_B = len(B[0])

    if colonne_A != ligne_B :
        raise ValueError("Tailles incompatibles")

    C = []
    for i in range(ligne_A):
        ligne = []
        for j in range(colonne_B):
            total = 0
            for k in range(colonne_A):
                total += A[i][k] * B[k][j]
            ligne.append(total)
        C.append(ligne)
    return C  # TODO


def det2(A):
    """Determinant d'une matrice 2x2 : a11*a22 - a12*a21 (MML p. 24)."""
    D = A[0][0] * A[1][1] - A[1][0] * A[0][1]
    return D  # TODO


def inverse2(A):
    """Inverse d'une matrice 2x2 (MML equation 2.24) :
        A^-1 = 1/det * [[ a22, -a12], [-a21,  a11]]
    Si le determinant vaut 0, la matrice n'a pas d'inverse :
        raise ValueError("matrice singuliere")
    """
    D = det2(A)

    if D == 0 :
        raise ValueError("Matrice singuliere")

    m = [[A[1][1], -A[0][1]], [-A[1][0], A[0][0]]]

    C = 1/D

    Inv = []
    for i in range(len(m)):
        ligne = []
        for j in range(len(m[0])):
            ligne.append(C * m[i][j])
        Inv.append(ligne)
    return Inv  # TODO

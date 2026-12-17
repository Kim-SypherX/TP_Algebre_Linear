"""TP S02 - Rotation et etirement visualises avec Matplotlib (70 min)

Mode d'emploi : remplace chaque `None` par ta reponse, puis lance
    python tp_rotation_s02.py
Chaque ligne "OK" ou "A REVOIR" te dit si ta reponse est bonne.
Ce fichier doit etre dans le MEME dossier que linalg_scratch.py (on utilise ton det2).

Idee du TP : une matrice 2x2 est une machine qui deplace chaque point du plan.
On regarde ce qu'elle fait a un carre, puis a une maison.
"""
import math
import os
import numpy as np
import matplotlib.pyplot as plt
from linalg_scratch import det2  # TA fonction


def check(nom, test):
    try:
        ok = bool(test())
    except Exception:
        ok = False  # reponse pas encore remplie ou incorrecte
    print(("OK        " if ok else "A REVOIR  ") + nom)


# =====================================================================
# PARTIE 1 (15 min) : une matrice = une transformation
# =====================================================================
e1 = np.array([1, 0])
e2 = np.array([0, 1])
S = np.array([[2, 0], [0, 1]])  # etire l'axe x par 2

# 1.1 Calcule l'image de e1 et de e2 par S (indice : @)
S_e1 = S@e1
S_e2 = S@e2
check("1.1 images de e1 et e2", lambda: np.array_equal(S_e1, [2, 0]) and np.array_equal(S_e2, [0, 1]))
# -> Regarde S, S_e1, S_e2. Que remarques-tu ? Ecris-le dans ton journal.
# On remarque que S est former par l'image de e1 et e2


# 1.2 Rotation d'un angle theta (en degres), dans le sens inverse des aiguilles d'une montre :
#     [[cos(theta), -sin(theta)],
#      [sin(theta),  cos(theta)]]
def rotation_matrix(theta_deg):
    t = math.radians(theta_deg)
    return np.array([[math.cos(t), - math.sin(t)], [math.sin(t), math.cos(t)]])


R90 = rotation_matrix(90)
check("1.2 rotation de 90 degres : e1 devient e2", lambda: np.allclose(R90 @ e1, [0, 1]))
check("1.2 une rotation garde les longueurs", lambda: math.isclose(np.linalg.norm(rotation_matrix(30) @ np.array([3, 4])), 5.0))


# 1.3 Etirement : multiplie x par sx et y par sy
def stretch(sx, sy):
    return np.array([[sx , 0], [0, sy]])


check("1.3 stretch(2, 1) = S", lambda: np.array_equal(stretch(2, 1), S))
check("1.3 stretch(3, 0.5) @ [1, 1]", lambda: np.allclose(stretch(3, 0.5) @ np.array([1, 1]), [3, 0.5]))

# =====================================================================
# PARTIE 2 (20 min) : transformer toute une figure
# =====================================================================
# Chaque COLONNE est un point : le carre unite a 4 sommets (matrice 2 x 4).
carre = np.array([[0, 1, 1, 0],
                  [0, 0, 1, 1]])


# 2.1 apply(M, pts) renvoie les points transformes par M (une seule ligne !)
def apply(M, pts):
    return M @ pts

print(apply(S, carre))
print(apply(S, carre)[0])
check("2.1 S applique au carre : x = [0, 2, 2, 0]", lambda: np.array_equal(apply(S, carre)[0], [0, 2, 2, 0]))

# 2.2 Le cisaillement (shear) pousse chaque point vers la droite, proportionnellement a sa hauteur.
H = np.array([[1, 1], [0, 1]])
carre_H = apply(H, carre)  # H applique au carre
check("2.2 cisaillement : x = [0, 1, 2, 1]", lambda: np.array_equal(carre_H[0], [0, 1, 2, 1]))

# 2.3 Le determinant dit par combien l'AIRE est multipliee. Utilise ton det2 (liste de listes !)
#     det2(M.tolist()) ; calcule-le pour S, une rotation de 30 degres, H.
det_S = det2(S.tolist())
det_R = det2(rotation_matrix(30).tolist())
det_H = det2(H.tolist())
check("2.3 det de S = 2 (l'aire double)", lambda: math.isclose(det_S, 2.0))
check("2.3 det d'une rotation = 1", lambda: math.isclose(det_R, 1.0))
check("2.3 det du cisaillement = 1", lambda: math.isclose(det_H, 1.0))

# 2.4 Une matrice singuliere ecrase le plan. Transforme le carre par M0, puis donne le rang
#     de l'image (np.linalg.matrix_rank) : 2 = reste un vrai carre, 1 = tout est sur une droite.
M0 = np.array([[1, 2], [2, 4]])
rang_image = np.linalg.matrix_rank(M0)
check("2.4 le carre est aplati sur une droite (rang 1)", lambda: rang_image == 1)
check("2.4 det2(M0) = 0", lambda: det2(M0.tolist()) == 0)

# =====================================================================
# PARTIE 3 (20 min) : composer, inverser, tester la linearite
# =====================================================================
R = rotation_matrix(90)

# 3.1 "D'abord S, puis R" = R @ S  (on lit de droite a gauche, comme AB = appliquer B puis A).
S_puis_R = R @ S  # d'abord S, puis R
R_puis_S = S @ R  # d'abord R, puis S
check("3.1 d'abord S puis R : e1 -> [0, 2]", lambda: np.allclose(S_puis_R @ e1, [0, 2]))
check("3.1 d'abord R puis S : e1 -> [0, 1]", lambda: np.allclose(R_puis_S @ e1, [0, 1]))

# 3.2 L'ordre compte-t-il ? (True ou False)
meme_resultat = False
check("3.2 R@S et S@R sont-elles egales ?", lambda: meme_resultat is False)

# 3.3 L'inverse d'une rotation de 30 degres est la rotation de -30 degres.
R30 = rotation_matrix(30)
R30_inv = rotation_matrix(-30)
check("3.3 R30 @ R30_inv = identite", lambda: np.allclose(R30 @ R30_inv, np.eye(2)))
# Bonus : la transposee de R30 est-elle egale a R30_inv ? (True ou False)
transposee_egale_inverse = np.allclose(R30.T, R30_inv)
check("3.3 transposee = inverse", lambda: transposee_egale_inverse is True)


# 3.4 Ton test de linearite (la question de ce matin !) : T est lineaire si
#     T(a + b) = T(a) + T(b)   et   T(c a) = c T(a).
#     Ecris est_lineaire(T) : teste ces deux regles sur a = [1, 2], b = [3, -1], c = 2.
def est_lineaire(T):
    a = np.array([1, 2])
    b = np.array([3, -1])
    c = 2
    regle1 = np.allclose(T(a + b), T(a) + T(b))
    regle2 = np.allclose(T(c*a), c*T(a))
    return regle1 and regle2


check("3.4 x -> S x est lineaire", lambda: est_lineaire(lambda v: S @ v) is True)
check("3.4 x -> (x1^2, 0) n'est pas lineaire", lambda: est_lineaire(lambda v: np.array([v[0] ** 2, 0])) is False)
check("3.4 x -> (x1 + 1, x2) n'est pas lineaire", lambda: est_lineaire(lambda v: np.array([v[0] + 1, v[1]])) is False)

# =====================================================================
# PARTIE 4 (15 min) : dessiner avec Matplotlib
# =====================================================================
# Une maison : sommets dans l'ordre, le premier est repete a la fin pour fermer le dessin.
maison = np.array([[0, 1, 1, 0.5, 0, 0],
                   [0, 0, 1, 1.5, 1, 0]])


def dessiner(ax, pts, titre):
    """Fourni : trace les points relies, avec les axes et une grille."""
    ax.plot(pts[0], pts[1], "-o")
    ax.axhline(0, color="gray", linewidth=0.8)
    ax.axvline(0, color="gray", linewidth=0.8)
    ax.set_aspect("equal")
    ax.set_xlim(-3, 3)
    ax.set_ylim(-3, 3)
    ax.grid(True, alpha=0.3)
    ax.set_title(titre)


# 4.1 Remplace chaque None par la bonne matrice (la premiere est donnee).
transformations = [
    ("original", np.eye(2)),
    ("rotation 30 degres", R30),
    ("etirement x2", S),
    ("cisaillement", H),
]
check("4.1 quatre matrices 2x2", lambda: all(np.shape(M) == (2, 2) for _, M in transformations))

# 4.2 Ajoute une 5e transformation de ton choix : d'abord une rotation de 45 degres, puis un etirement
#     (2, 0.5). Ecris la matrice composee (attention a l'ordre !).
R45 = rotation_matrix(45)
M1 = stretch(2, 0.5) @ R45
transformations.append(("rotation puis etirement", M1))
check("4.2 matrice composee 2x2", lambda: np.shape(transformations[-1][1]) == (2, 2))

# Le dessin (fourni). Il ne marche que si 4.1 et 4.2 sont remplis.
try:
    fig, axes = plt.subplots(1, len(transformations), figsize=(4 * len(transformations), 4))
    for ax, (titre, M) in zip(axes, transformations):
        dessiner(ax, apply(M, maison), titre)
    plt.tight_layout()
    plt.savefig("rotation_etirement.png", dpi=120)
except Exception:
    pass
check("4.3 le fichier rotation_etirement.png existe", lambda: os.path.exists("rotation_etirement.png"))

print("\nFini ? Ouvre rotation_etirement.png. Journal : (1) que voit-on quand det = 0 ? ")
print("(2) pourquoi R@S et S@R donnent-elles des dessins differents ? (3) ce qui reste flou.")
if os.environ.get("MPLBACKEND") != "Agg":
    plt.show()
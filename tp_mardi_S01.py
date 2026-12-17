"""TP S01 - Mardi : distances et angles entre vecteurs (70 min)

Mode d'emploi : remplace chaque `None` par ta reponse, puis lance
    python tp_mardi_s01.py
Chaque ligne "OK" ou "A REVOIR" te dit si ta reponse est bonne.
Tout ce qu'il faut a deja ete vu : norme, produit scalaire, vecteur unitaire.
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
# PARTIE 1 (20 min) : distance entre deux vecteurs
# Idee : la distance de a a b est la LONGUEUR du vecteur qui va de a vers b.
# =====================================================================
a = np.array([1, 2])
b = np.array([4, 6])

# 1.1 Le vecteur qui va de a vers b (indice : une soustraction)
diff = b - a # TODO
print(diff)
check("1.1 vecteur de a vers b", lambda: np.array_equal(diff, [3, 4]))

# 1.2 La distance entre a et b = la norme de ce vecteur
dist = np.linalg.norm(diff)  # TODO
check("1.2 distance(a, b)", lambda: math.isclose(dist, 5.0))


# 1.3 Ecris la fonction distance(a, b) qui renvoie la distance entre a et b
def distance(a, b):
    dif = b - a
    return np.linalg.norm(dif)  # TODO


check("1.3 fonction distance", lambda: math.isclose(distance(a, b), 5.0))

# 1.4 La distance de b a a est-elle la meme que celle de a a b ?
d_ba = distance(b, a)  # TODO
check("1.4 symetrie", lambda: math.isclose(d_ba, dist))

# 1.5 Quel point est le plus proche de la cible ? Reponds par sa lettre ("A", "B", "C" ou "D").
#     (Indice : calcule les 4 distances. C'est l'idee de l'algorithme KNN.)
points = {
    "A": np.array([0, 0]),
    "B": np.array([5, 1]),
    "C": np.array([2, 2]),
    "D": np.array([-3, 0]),
}
cible = np.array([3, 1])

for nom, point in points.items():
    print(nom, distance(point, cible))
plus_proche = "C"  # TODO
check("1.5 point le plus proche", lambda: plus_proche == min(points, key=lambda k: distance(points[k], cible)))

# =====================================================================
# PARTIE 2 (25 min) : angle entre deux vecteurs
# Rappel : a . b = |a| |b| cos(theta), donc cos(theta) = a . b / (|a| |b|)
# =====================================================================


# 2.1 La similarite cosinus : cos(theta) entre a et b
def cosine_sim(a, b):
    scalar = np.dot(a,b)
    print(scalar)
    norme_a = np.linalg.norm(a)
    print(norme_a)
    norme_b = np.linalg.norm(b)
    print(norme_b)

    costheta = scalar / (norme_a * norme_b)
    print(costheta)
    return costheta  # TODO


u = np.array([1, 0])
w = np.array([1, 1])
check("2.1 cosine_sim([1,0], [1,1])", lambda: math.isclose(cosine_sim(u, w), math.sqrt(2) / 2))


# 2.2 L'angle en degres. Aides : math.acos, math.degrees.
#     Attention aux arrondis : une valeur comme 1.0000000000000002 fait planter acos.
#     np.clip(x, -1, 1) ramene x dans l'intervalle [-1, 1].
def angle_deg(a, b):

    c = cosine_sim(a, b)

    c = np.clip(c, -1, 1)

    angle_rad = math.acos(c)

    angle_degree = math.degrees(angle_rad)

    print(angle_degree)

    return angle_degree # TODO


check("2.2 angle([1,0], [1,1]) = 45", lambda: math.isclose(angle_deg(u, w), 45.0))

# 2.3 Trois cas particuliers : devine d'abord la valeur, puis calcule avec angle_deg.
#     Perpendiculaires, meme direction, directions opposees.
angle_perp = angle_deg(np.array([1,0]), np.array([0,1]))  # TODO
angle_meme = angle_deg(np.array([0,3]), np.array([0,5])) # TODO
angle_oppose = angle_deg(np.array([2,3]), np.array([-2,-3]))  # TODO
check("2.3 perpendiculaires", lambda: math.isclose(angle_perp, 90.0))
check("2.3 meme direction", lambda: math.isclose(angle_meme, 0.0, abs_tol=1e-3))
check("2.3 directions opposees", lambda: math.isclose(angle_oppose, 180.0))

# =====================================================================
# PARTIE 3 (25 min) : application - quel document ressemble a quel autre ?
# Chaque document est un vecteur : combien de fois chaque mot apparait.
# Vocabulaire : [chat, chien, voiture, route]
# =====================================================================
doc1 = np.array([3, 2, 0, 0])  # parle d'animaux
doc2 = np.array([2, 3, 0, 1])  # parle surtout d'animaux
doc3 = np.array([0, 0, 4, 3])  # parle de voitures

# 3.1 Similarite cosinus de doc1 avec doc2, puis de doc1 avec doc3
sim_12 = cosine_sim(doc1, doc2)  # TODO
sim_13 = cosine_sim(doc1, doc3)  # TODO
check("3.1 doc1 ressemble plus a doc2 qu'a doc3", lambda: sim_12 > sim_13)
check("3.1 doc1 et doc3 n'ont aucun mot en commun (cosinus = 0)", lambda: math.isclose(sim_13, 0.0, abs_tol=1e-9))

# 3.2 Quel document est le plus proche de doc1 ? Reponds "doc2" ou "doc3".
print(distance(doc1, doc2))
print(distance(doc1, doc3))
plus_proche_doc1 = "doc2"  # TODO
check("3.2 document le plus proche", lambda: plus_proche_doc1 == "doc2")

# 3.3 Un document 10 fois plus long, avec les memes proportions de mots :
#     quelle est sa similarite cosinus avec doc1 ? (Calcule, puis explique dans ton journal.)
sim_double = cosine_sim(doc1, 10 * doc1)  # TODO
print(sim_double)
print(distance(doc1, 10 * doc1))
check("3.3 la longueur ne compte pas", lambda: math.isclose(sim_double, 1.0))

print("\nFini ? Journal : (1) pourquoi la similarite cosinus ignore la longueur ?")
print("(2) quelle difference entre distance et similarite cosinus ? (3) ce qui reste flou.")

import numpy as np

# ==================================================
# 1. MANIPULATION DES LISTES
# ==================================================

print("========== 1. LISTES ==========")

# Création de listes
list_test = ["10", "55", "66", "80", "95"]
list_1 = [1, 2, 3, 4, 5]
list_2 = [10, 20, 30, 40, 50]

# Conversion de chaînes de caractères en entiers
new_list = list(map(int, list_test))
print("Liste convertie :", new_list)

# Multiplication de chaque élément par 4
a = 4
list_multipliee = list(map(lambda x: x * a, new_list))
print("Liste multipliée :", list_multipliee)

# Addition de deux listes élément par élément
list_somme = list(map(lambda x, y: x + y, list_1, list_2))
print("Somme des listes :", list_somme)

# Création d'une liste vide avec une boucle
list_vide = []
for s in list_test:
    list_vide.append(int(s))

print("Liste remplie avec une boucle :", list_vide)

# Accès aux éléments
print("Premier élément :", list_vide[0])
print("Dernier élément :", list_vide[-1])
print("Trois premiers éléments :", list_vide[:3])

# Modification des éléments
list_vide[0] = 100
print("Après modification :", list_vide)

# Ajout d'éléments
list_vide.append(120)
list_vide.insert(1, 200)
list_vide.extend([130, 140])

print("Après les ajouts :", list_vide)

# Suppression d'éléments
list_vide.remove(200)
element_supprime = list_vide.pop()

print("Élément supprimé :", element_supprime)
print("Liste finale :", list_vide)

# Fonctions intégrées sur les listes
print("Longueur :", len(list_vide))
print("Maximum :", max(list_vide))
print("Minimum :", min(list_vide))
print("Somme :", sum(list_vide))
print("Moyenne :", sum(list_vide) / len(list_vide))

# Tri
list_vide.sort()
print("Tri croissant :", list_vide)

list_vide.sort(reverse=True)
print("Tri décroissant :", list_vide)

# Filtrage avec filter()
nombres_pairs = list(filter(lambda x: x % 2 == 0, list_vide))
print("Nombres pairs :", nombres_pairs)

# Compréhension de liste
carres = [x ** 2 for x in list_vide]
print("Carrés :", carres)


# ==================================================
# 2. MANIPULATION DES TABLEAUX NUMPY
# ==================================================

print("\n========== 2. NUMPY ==========")

# Création d'un tableau NumPy
tableau = np.array([10, 20, 30, 40, 50])

print("Tableau :", tableau)

# Opérations mathématiques
print("Addition :", tableau + 5)
print("Soustraction :", tableau - 5)
print("Multiplication :", tableau * 2)
print("Division :", tableau / 2)
print("Puissance :", tableau ** 2)

# Calculs statistiques
print("Somme :", np.sum(tableau))
print("Moyenne :", np.mean(tableau))
print("Maximum :", np.max(tableau))
print("Minimum :", np.min(tableau))
print("Écart-type :", np.std(tableau))
print("Variance :", np.var(tableau))

# Produit scalaire
a = 4
list_v = np.dot(a, tableau)
print("Multiplication par un scalaire :", list_v)

# Produit scalaire de deux vecteurs
produit = np.dot([1, 2, 3], [4, 5, 6])
print("Produit scalaire :", produit)

# Création d'une matrice
matrice = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

print("Matrice :\n", matrice)
print("Dimensions :", matrice.shape)
print("Nombre de dimensions :", matrice.ndim)
print("Nombre d'éléments :", matrice.size)

# Accès aux éléments d'une matrice
print("Élément ligne 1, colonne 2 :", matrice[0, 1])
print("Première ligne :", matrice[0, :])
print("Deuxième colonne :", matrice[:, 1])

# Transposition
print("Matrice transposée :\n", matrice.T)

# Génération de valeurs
print("Zéros :", np.zeros(5))
print("Uns :", np.ones(5))
print("Valeurs de 0 à 10 :", np.arange(0, 11, 2))
print("5 valeurs entre 0 et 1 :", np.linspace(0, 1, 5))


# ==================================================
# 3. MANIPULATION DES LISTES DE NOMS
# ==================================================

print("\n========== 3. LISTES DE NOMS ==========")

noms = ["Adam", "Marwa", "Oussama"]

# Accès
print("Premier nom :", noms[0])

# Ajout
noms.append("Youssef")
noms.insert(1, "Salma")

# Modification
noms[2] = "Oussama El Hajj"

# Suppression
noms.remove("Adam")

# Recherche
if "Marwa" in noms:
    print("Marwa existe dans la liste")

# Parcours
for nom in noms:
    print("Bonjour", nom)

# Parcours avec indice
for i, nom in enumerate(noms):
    print(i, ":", nom)

# Tri alphabétique
noms.sort()

print("Liste finale des noms :", noms)


# ==================================================
# 4. MANIPULATION DES DICTIONNAIRES
# ==================================================

print("\n========== 4. DICTIONNAIRES ==========")

personnes = {
    "Adam": 25,
    "Marwa": 30,
    "Oussama": 35
}

# Accès aux valeurs
print("Âge d'Adam :", personnes["Adam"])

# Accès sécurisé avec get()
print("Âge de Youssef :", personnes.get("Youssef", "Inconnu"))

# Ajouter une personne
personnes["Youssef"] = 28

# Modifier une valeur
personnes["Adam"] = 26

# Supprimer une personne
del personnes["Marwa"]

# Supprimer avec pop()
age = personnes.pop("Oussama")
print("Âge supprimé :", age)

# Réinsérer une personne
personnes["Oussama"] = age

# Afficher les clés
print("Noms :", personnes.keys())

# Afficher les valeurs
print("Âges :", personnes.values())

# Afficher les couples clé-valeur
print("Informations :", personnes.items())

# Parcourir le dictionnaire
for nom, age in personnes.items():
    print(nom, "a", age, "ans")

# Calculer l'âge moyen
moyenne_age = sum(personnes.values()) / len(personnes)
print("Âge moyen :", moyenne_age)

# Vérifier l'existence d'une clé
if "Adam" in personnes:
    print("Adam existe dans le dictionnaire")

print("Dictionnaire final :", personnes)


# ==================================================
# 5. LES FONCTIONS PYTHON
# ==================================================

print("\n========== 5. FONCTIONS ==========")

# Fonction simple
def aucarre(x):
    return x ** 2

a = 4
resultat = aucarre(a)
print("Carré de", a, "=", resultat)

# Fonction avec plusieurs paramètres
def addition(a, b):
    return a + b

print("Addition :", addition(10, 20))

# Fonction avec une valeur par défaut
def saluer(nom="Etudiant"):
    return "Bonjour " + nom

print(saluer())
print(saluer("Adam"))

# Fonction qui retourne plusieurs valeurs
def calculer(a, b):
    return a + b, a - b, a * b

somme, difference, produit = calculer(10, 5)

print("Somme :", somme)
print("Différence :", difference)
print("Produit :", produit)

# Fonction pour calculer la moyenne
def calculer_moyenne(liste):
    if len(liste) == 0:
        return 0
    return sum(liste) / len(liste)

notes = [15, 18, 12, 16, 14]
print("Moyenne :", calculer_moyenne(notes))

# Fonction avec map()
resultat = list(map(aucarre, list_vide))
print("Carrés avec map() :", resultat)

# Fonction avec filter()
def est_pair(x):
    return x % 2 == 0

pairs = list(filter(est_pair, list_vide))
print("Nombres pairs :", pairs)

# Fonction avec lambda()
doubles = list(map(lambda x: x * 2, list_vide))
print("Doubles :", doubles)


# ==================================================
# 6. EXCEPTIONS ET GESTION DES ERREURS
# ==================================================

print("\n========== 6. GESTION DES ERREURS ==========")

def diviser(a, b):
    try:
        return a / b
    except ZeroDivisionError:
        return "Erreur : division par zéro impossible"
    except TypeError:
        return "Erreur : les paramètres doivent être numériques"

print(diviser(10, 2))
print(diviser(10, 0))
print(diviser("10", 2))


# ==================================================
# 7. APPLICATION PRATIQUE : GESTION DES NOTES
# ==================================================

print("\n========== 7. APPLICATION PRATIQUE ==========")

etudiants = {
    "Adam": [15, 16, 14],
    "Marwa": [18, 17, 19],
    "Oussama": [12, 13, 15],
    "Youssef": [10, 11, 12]
}

def afficher_resultats(etudiants):
    for nom, notes in etudiants.items():
        moyenne = np.mean(notes)

        if moyenne >= 10:
            decision = "Admis"
        else:
            decision = "Non admis"

        print(
            nom,
            "| Notes :", notes,
            "| Moyenne :", round(moyenne, 2),
            "| Décision :", decision
        )

afficher_resultats(etudiants)

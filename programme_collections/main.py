# ----------------------------------------------------
# Collections: tableaux, listes, dictionnaires, ensembles, tuples
# tuple = (1, 2, 3, 4, 5) même chose que les listes mais immuable (on ne peut pas modifier les éléments)
# liste = [1, 2, 3, 4, 5] mutable (on peut modifier les éléments)
# dictionnaire = {"clé1": "valeur1", "clé2": "valeur2"} mutable (on peut modifier les valeurs)
# ensemble = {1, 2, 3, 4, 5} mutable (on peut modifier les éléments)        
# ----------------------------------------------------

# -----------------------Tuples-----------------------
"""
personnes = ("Trent", "Bruce", "Static", "Ozzy", "King")
print(len(personnes))
for i in range(len(personnes)):
    print(personnes[i])
print(personnes[-1]) # dernier élément du tuple (particularité de Python : index négatif)
print(personnes[1:4]) # éléments 1, 2 et 3 du tuple (4 non inclus dans le slice)
print(personnes[10]) # Erreur car l'index 10 n'existe pas dans le tuple
for nom in personnes:
    print(nom)
    print(len(nom)) # nombre de caractères du nom
"""

"""
values = range(0, 10) # 0 1 2 3 4 5 6 7 8 9 
print(values[-1]) # dernier élément du range
"""

# La raison pour laquelle on utilise parfois des tuples est que l'on ne veut pas que les éléments soient modifiés, 
# par exemple pour des coordonnées (x, y) ou (latitude, longitude) ou encore pour des dates (jour, mois, année).
# Aussi les tuples sont plus rapides à traiter que les listes car ils sont immuables.

# ------------------listes----------------------------
"""
personnes = ["Trent", "Bruce", "Static", "Ozzy", "King"]
print(personnes)
nouvelle_personne = "Dracula"
personnes.append(nouvelle_personne) # ajout d'un élément à la fin de la liste
print(personnes)
del personnes[1] # suppression du deuxième élément de la liste
print(personnes)

def afficher_personnes(collection_personnes):
    for nom in collection_personnes:
        print(nom)
        print(len(nom)) # nombre de caractères du nom   
afficher_personnes(personnes)
"""

"""
Quand on passe une liste en paramètre d'une fonction, on passe en fait une référence à la liste 
et non pas une copie de la liste. Donc on passe un conteneur quand on passe une liste en paramètre 
d'une fonction. Donc si on modifie la liste dans la fonction, la liste originale sera modifiée aussi. 
C'est ce qu'on appelle le passage par référence. Alors que si on passe un entier ou une chaîne de 
caractères, on passe une copie de la valeur et non pas une référence. 
"""

""" 
def modifier_valeur(a):
    a = 10
test = 5
modifier_valeur(test)
print(test)

def modifier_valeur2(a):
    a[0] = 10
test2 = [1, 2, 3, 4]
print(test2)
modifier_valeur2(test2)
print(test2)
"""  

# ------------------fonctions et tuples----------------------------

""" 
def obtenir_informations():
    return "Ozzy", 37, 1.80

infos = obtenir_informations()
nom, age, taille = obtenir_informations()

def affichcher_informations(nom, age, taille):
    print(f"Informations: Nom: {nom}, Âge: {age} ans, Taille: {taille} m")

# affichcher_informations(infos) # Erreur car on passe un tuple à la place de trois paramètres
affichcher_informations(nom, age, taille) # Correct car on passe trois paramètres à la fonction
affichcher_informations(*infos) # Correct car on passe trois paramètres à la fonction 
                                # en utilisant l'opérateur * pour décompresser le tuple 

print(infos) # affiche le tuple ('Ozzy', 37, 1.8) 
print(*infos) # affiche Ozzy 37 1.8 car on décompresse le tuple avec l'opérateur *     
print(infos[0], infos[1], infos[2]) # affiche Ozzy 37 1.8 car on accède aux éléments du tuple par leur indice
"""

# ------------------les slices----------------------------

# [start, stop, step] 
# start = index de départ (inclus), stop = index de fin (exclus), step = pas (optionnel)    

"""
personnes = ("Trent", "Bruce", "Static", "Ozzy", "King", "Dracula", "Vampire", "Zombie", "Mummy", "Frankenstein")
for i in personnes[0:1]:
    print(i)
print()
for i in personnes[2:6]: 
    print(i)
print()
for i in personnes[2:8:2]:
    print(i)
print()
for i in personnes[::2]: # on peut omettre start et stop pour prendre tous les éléments
    print(i)
print()
for i in personnes[::-1]: # on peut omettre start et stop pour prendre tous les éléments
    print(i)              # -1 signifie qu'on prend les éléments dans l'ordre inverse
print()

# Pour les chaines de caractères, les slices fonctionnent de la même manière que pour les 
# tuples et les listes. Une chaine de caractères est un tuple de caractères immuable.
chaine = "Hello, World!"
print(chaine[0:5]) 
print(chaine[7:]) 
print(chaine[7:12]) 
print(chaine[::-1]) # Affiche la chaine à l'envers
"""

# ----------------------------------------------------
# Exercice: demander noms personnes et les stocker dans une liste, puis afficher la liste
# ----------------------------------------------------

personnes = []
while True:
    nom = input("Entrez un nom: ")
    if nom == "":
        break
    personnes.append(nom)
print(personnes)  
personnes.sort() # tri de la liste par ordre alphabétique
print(personnes)
print()

print("Liste des personnes:")
for nom in personnes:
    print("  " + nom)

# ----------------------------------------------------
# Exercice: demander les distances et trouver la plus petite distance
# ----------------------------------------------------

nom_chauffeur = ["Trent", "Bruce", "Static", "Ozzy", "King", "Dracula", "Vampire"]
distances_chauffeur_km = [1.5, 2.2, 0.4, 0.9, 7.1, 1.1, 0.6]
distance_min = distances_chauffeur_km[0]
index_min = 0
for i in range(len(distances_chauffeur_km)):
    if distances_chauffeur_km[i] < distance_min:
        distance_min = distances_chauffeur_km[i]
        index_min = i
print(f"La plus petite distance est: {distance_min} km")
print(f"Le chauffeur correspondant est: {nom_chauffeur[index_min]}")

# peut aussi se faire avec la fonction min() et index() de la manière suivante:
# distance_min = min(distances_chauffeur_km)
# mais on aurait besoin de l'index pour trouver le nom du chauffeur correspondant
# Donc on pourrait utiliser des tuples pour stocker les distances et les noms des 
# chauffeurs ensemble, puis utiliser la fonction min() pour trouver la plus petite 
# distance et l'index correspondant.

nom_et_distances = [("Trent", 1.5), ("Bruce", 2.2), ("Static", 0.4), ("Ozzy", 0.9), ("King", 7.1), ("Dracula", 1.1), ("Vampire", 0.6)]
nom_et_distance = nom_et_distances[3]
nom = nom_et_distance[0]
distance = nom_et_distance[1]
print(f"Le chauffeur {nom} a parcouru {distance} km.")
# ------------------------
# --------Partie 1--------
# ------------------------

personne = {
    "nom": "Slayer",
    "age": 30,
    "taille": 1.80
}

# print(personne["nom"], personne["age"], personne["taille"])  # Slayer 30 1.8
# print(personne.get("nom"), personne.get("age"), personne.get("taille"))  # Slayer 30 1.8 
# print(personne)  # {'nom': 'Slayer', 'age': 30, 'taille': 1.8}

personne["age"] = 31
# print(personne)  # {'nom': 'Slayer', 'age': 31, 'taille': 1.8}  

personne["ville"] = "St-Jérôme" # On peut ajouter une nouvelle clé et valeur dynamiquement
# print(personne)  # {'nom': 'Slayer', 'age': 31, 'taille': 1.8, 'ville': 'St-Jérôme'}

achats = ("bleuets", "fromage", "vin", "saucisson")
personne["achats"] = achats
# print(personne)

# for i in personne:
#     print(f"Clé: {i} - Valeur: {personne[i]}") 

# ------------------------
# --------Partie 2--------
# ------------------------

personnes = [
    ("NIN", 25, 1.70),
    ("Soulfly", 35, 1.76),
    ("Slayer", 24, 1.80),
    ("Napalm Death", 40, 1.63)
 ]

def obtenir_informations(nom, liste):
    for i in liste:
        if i[0] == nom:
            return i
    return None

infos = obtenir_informations("Slayer", personnes)
# print(infos)

personnes_dict = {
    "NIN": (25, 1.70),
    "Soulfly": (35, 1.76),
    "Slayer": (24, 1.80),
    "Napalm Death": (40, 1.63)    
}

infos = personnes_dict["Soulfly"] # On a un accès direct au lieu de boucler comme pour Partie 1 donc plus rapide
print(infos)

infos = personnes_dict["Patate"] # retourne une erreur 
infos = personnes_dict.get("Patate") # retourne None
# PS: on peut aussi faire un try catch mais solution plus élégante ci-haut

if not infos: # infos == None
    print("Vide")
else:
    print(infos)

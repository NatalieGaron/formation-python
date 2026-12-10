# POO EXERCICE DE MISE EN SITUATION 4

# ---
class Personne:
    def __init__(self, nom: str):
        self.nom = nom

    def SePresenter(self):
        print("Bonjour, je m'appelle " + self.nom)

# ---
nombre_personnes = 4
noms = []
for i in range(nombre_personnes):
    noms.append(input("Nom de la personne " + str(i + 1) + " : "))

liste_personnes = []

for nom in noms:
    liste_personnes.append(Personne(nom))

for personne in liste_personnes:
    personne.SePresenter()

# PS: pour tester des boucle ou des conditions, on peut utiliser la commande pass (ça ne fait rien)
# ex: for nom in noms:
#        pass
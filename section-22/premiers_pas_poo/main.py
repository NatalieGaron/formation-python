###
# VOS PREMIERS PAS EN POO (PROGRAMMATION ORIENTÉE OBJET)
###
# - Différence programmation impérative / objet
# - Le plus simple possible
# - Exercices, mises en situation

# Personne  (entité -> class)
#    Données : nom, age
#    Actions :  (méthodes)
#       - SePresenter()
#       - DemanderNom() / input
#  [Personne "Jean"]     [Personne "Paul"]

class EtreVivant:
    ESPECE_ETRE_VIVANT = "(être vivant non identifié)"

    def AfficherInfosEtreVivant(self):
        print("Info être vivant : " + self.ESPECE_ETRE_VIVANT)

class Chat(EtreVivant): # Chat hérite de EtreVivant
    ESPECE_ETRE_VIVANT = "Chat (Mammifère félin)"

    # On peut supprimer la fonction suivante grâce à l'héritage de EtreVivant
    # def AfficherInfosEtreVivant(self):  # fonction statique (pas d'instance)
    #     print("Info être vivant : " + Chat.ESPECE_ETRE_VIVANT)
class Personne(EtreVivant):
    ESPECE_ETRE_VIVANT = "Humain (Mammifère Homo sapiens)"   # variable de classe (1 pour toutes les Personnes)

    # Une bonne pratique est de toujours créer et initialiser les variables dans le constructeur même si c'est possible autrement
    def __init__(self, nom: str = "", age: int = 0): # certains api vont accepter un string dans paramètre age, d'autres vont donner un warning
        if nom == "":
            self.DemanderNom()
        else:
            self.nom = nom
        self.age = age
        print("Constructeur personne " + self.nom)

    def SePresenter(self):
        age_existe = self.age > 0
        txt_age = ", j'ai " + str(self.age) + " ans" if self.age > 0 else ""
        print("Bonjour, je m'appelle " + self.nom + txt_age)  
        if age_existe:
            print("Je suis", ("Majeur" if self.EstMajeur() else "Mineur"))

    def EstMajeur(self):
        return self.age > 17

    def DemanderNom(self):
        self.nom = input("Quel est ton nom? ")


# --- UTILISATION ---
# personne1 = Personne("Jean", 32)   # Je cree une personne
# personne2 = Personne("Paul", 15) 
# personne3 = Personne()
# personne4 = Personne(age=20) # On entre le nom du paramètre si ils ne sont pas dans le même ordre que la déclaration

# Personne.SePresenter(personne1)
# personne1.SePresenter()
# personne2.SePresenter()  
# personne3.SePresenter()
# personne4.SePresenter()

# liste_personnes = (personne1, personne2)
# liste_personnes = (Personne("Jean", 32), Personne("Paul", 15)) # meme chose
# liste_personnes = (Personne("Jean", 32), Personne("Paul", 15), Personne())
liste_personnes = [Personne("Jean", 32), 
                   Personne("Paul", 15), 
                   Personne("Zoé", 20)]

personne5 = Personne(age=22)
liste_personnes.append(personne5)

# Personne.ESPECE_ETRE_VIVANT = "Mutant"
liste_personnes[0].ESPECE_ETRE_VIVANT = "Gros mutant" # va afficher "Gros mutant" pour la personne 0 si on imprime 
                                                      # self.ESPECE_ETRE_VIVANT dans la fonction AfficherInfosEtreVivant

for personne in liste_personnes:
    personne.SePresenter()
    personne.AfficherInfosEtreVivant()
    print()
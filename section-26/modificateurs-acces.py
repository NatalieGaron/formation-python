# Modificateurs d’accès : Public, private, protected

# public : accès depuis l'intérieur et l'extérieur de la classe
# private : accès depuis l'intérieur de la classe uniquement
# protected : accès depuis l'intérieur de la classe et des classes dérivées

# Par défaut les variables sont publiques, on peut la rendre privée
# En Python, par convention, il n'existe pas vraiment de modificateur d'accès comme
# pour d'autres langages mais on peut les rendre private
# avec .__ et

class Personne:
    def __init__(self, nom, nom2, nom3):
        # private
        self.nom = nom # public
        self.__nom = nom2 # private
        self._nom = nom3 # protected

    def se_presenter_interne(self):
        print(f"Je suis étudiant, je m'appelle {self.nom} {self.__nom} {self._nom}")

class Etudiant(Personne):
    def se_presenter(self):
        print(f"Je suis étudiant, je m'appelle {self.nom} {self._nom}") # Ici, on ne peut pas utiliser {self.__nom} parce que __nom est privée

personne1 = Etudiant("Jean", "Guy", "Paul")
personne1.se_presenter_interne() # Je suis étudiant, je m'appelle Jean Guy Paul
personne1.se_presenter() # Je suis étudiant, je m'appelle Jean Paul

personne1.nom = "Xavier"
personne1.__nom = "Alexandre" 
personne1._nom = "Roger"
personne1.se_presenter_interne() # Je suis étudiant, je m'appelle Xavier Guy Roger
personne1.se_presenter() # Je suis étudiant, je m'appelle Xavier Roger

print(personne1.__dict__) # {'nom': 'Xavier', '_Personne__nom': 'Guy', '_nom': 'Roger', '__nom': 'Alexandre'}





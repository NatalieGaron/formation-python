# Méthodes d’instance, de classe et statiques



class Personne:
    TYPE = "Humain" # Variable de classe
    def __init__(self, nom):
        self.nom = nom
        
    # Méthode d'instance, la plus souvent utilisée (on utilise le self, le self est notre instance)
    def se_presenter(self):
        print(f"Je m'appelle {self.formater_chaine(self.nom)} - " + self.TYPE)

    # premier charactère en majuscule puis minuscules
    # méthode statique (elle ne dépend pas du self et on n'a pas besoin de créer instance)
    @staticmethod # ça plante si on enlève ceci 
    def formater_chaine(a):
        return a[0].upper() + a[1:].lower()

    # Méthode de classe, rarement utilisée
    @classmethod # À ajouter sinon il ne verra pas le paramètre cls
    def methode_de_classe(cls): # très peu utilisé
        print("Méthode de classe : " + cls.TYPE)

personne1 = Personne("jean", "françois")
personne1.se_presenter() # Je m'appelle Jean François - Humain

print(Personne.formater_chaine("toTo")) # Toto

Personne.methode_de_classe() # Méthode de classe : Humain

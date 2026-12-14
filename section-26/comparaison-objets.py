# Comparer des objets
# is / ==

class Personne:
    def __init__(self, nom, age):
        self.nom = nom
        self.age = age

    def AfficherInfos(self):
        print(f"Je m'appelle {self.nom}, j'ai {self.age} ans")

    def __eq__(self, other): # on redéfinit l'égalité en implémentant une fonction (__eq__ veut dire égal)
        return self.nom == other.nom and self.age == other.age # on définit les critères d'égalité


personne1 = Personne("Jean", 20)
personne1.AfficherInfos() # Je m'appelle Jean, j'ai 20 an

personne2 = Personne("Jean", 20)
personne2.AfficherInfos() # Je m'appelle Jean, j'ai 20 ans

personne3 = Personne("Nat", 30)
personne3.AfficherInfos() # Je m'appelle Nat, j'ai 30 ans

print(personne1 == personne2) # True (== compare les valeurs)
print(personne1 is personne2) # False (is compare les instances)
print(personne1.__dict__) # {'nom': 'Jean', 'age': 20}
print(personne1.__dict__ == personne2.__dict__) # True

personne3 = personne1 # ici on a pas créé personne3 on l'a mis à la même adresse donc personne 3 est le même objet que personne1
print(personne1 == personne3) # True
print(personne1 is personne3) # True


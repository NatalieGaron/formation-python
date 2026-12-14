# __str__ et __repr__

class Personne1:
    def __init__(self, nom, age):
        self.nom = nom
        self.age = age

    def AfficherInfos(self):
        print(f"Je m'appelle {self.nom}, j'ai {self.age} ans")

class Personne2:
    def __init__(self, nom, age):
        self.nom = nom
        self.age = age

    def AfficherInfos(self):
        print(f"Je m'appelle {self.nom}, j'ai {self.age} ans")

    # représentation chaine
    def __str__(self):
       return "STR"

class Personne3:
    def __init__(self, nom, age):
        self.nom = nom
        self.age = age

    def AfficherInfos(self):
        print(f"Je m'appelle {self.nom}, j'ai {self.age} ans")

    # dev
    def __repr__(self):
        return __class__.__name__ + " " + str(self.__dict__)

print("Personne1")
personne1 = Personne1("Jean", 20)
personne1.AfficherInfos() # Je m'appelle Jean, j'ai 20 ans
# sans re-définition def __repr__(self):
print(personne1) # <__main__.Personne object at 0x0000024B1F55D7F0>
print()

print("Personne2")
personne2 = Personne2("Jean", 20)
personne2.AfficherInfos() # Je m'appelle Jean, j'ai 20 ans
print(personne2) # STR
print()

print("Personne3")
personne3 = Personne3("Jean", 20)
personne3.AfficherInfos() # Je m'appelle Jean, j'ai 20 ans
print(personne3) # Personne3 {'nom': 'Jean', 'age': 20}
print()
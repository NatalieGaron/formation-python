# HERITAGE MULTIPLE : MULTIPLE-INHERITANCE
# Possible de faire de l'héritage multiple en Python
# mais très peu de langages le permettent
# (On peut aussi le faire en C++ mais pas en Java ou en C#)

class EtreVivant:
    def afficher_infos(self):
        print("Je suis un être vivant")

class Predateur():
    def chasser_et_manger_proie(self):
        print("miam miam")

class Lion(EtreVivant, Predateur):
    def afficher_infos(self):
        print("Je suis un lion")

class Personne(EtreVivant):
    def afficher_infos(self):
        print("Je suis une personne")

lion = Lion()
lion.afficher_infos()
lion.chasser_et_manger_proie()

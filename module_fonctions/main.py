"""
nom = "toto"
print("Je m'appelle " + nom) # Je m'appelle toto
# Dans le code suivant print fais la conversion et ajoute un espace avant de concaténer
print("Je m'appelle", nom, "et j'ai", 30, "ans")  # Je m'appelle toto et j'ai 30 ans
"""

""" 
nom = input("Votre nom? ") # Retourne le nom, fonction bloquante
print("Votre nom est " + nom)
"""

# *Note, en Python, les fonction doivent être définie avant les appels dans un fichier

# Le return sert à:
#    sortir d'un fonction 
#    retourner une valeur (facultatif)
# Le return n'est pas obligatoire
# C'est une mauvaise pratique de mettre un return inutile à la
# toute fin d'une fonction si on a rien à retourner
# C'est une mauvaise pratique d'avoir des return qui retournent une 
# valeur et des return qui n'en retournent pas dans la même fonction

"""
def afficher_infos_personne(nom="", age = -1):
    if nom == "":
        print("Vous n'avez pas passé de nom.")
        print()
        return
    
    if age == -1:
        print("La personne s'appelle", nom + ".")
    else:
        print("La personne s'appelle", nom + ", son âge est de", age, "ans.")
    
    print("Son nom comporte", len(nom), "caractères.")
    print()
"""

"""
afficher_infos_personne("Cappucc", 10)
afficher_infos_personne("Patate")
afficher_infos_personne(age=28)
afficher_infos_personne()
"""

# Dans le programme principal, on ne peut pas utiliser
# return pour sortir du programme principal mais on peut 
# utiliser exit(), on peut mettre un code dans le paramètre

def est_majeur(age: int) -> bool: # On spécifie le type de cette façon mais c'est facultatif dans la plupart des cas
    if age >= 18:
        return True
    return False

def recuperer_infos_personne(numero_personne):
    nom_personne = input(f"Nom de la personne " + str(numero_personne) + ":")
    age_personne = input(f"Age de la personne " + str(numero_personne) + ":")
    return nom_personne, int(age_personne)

def afficher_infos_personne(numero_personne, nom, age: int):
    print("La personne", numero_personne, "est", nom +", son age est", str(age) + ".")
    print("Le nom comporte ", len(nom), "caractères.")
    if est_majeur(age):
        print("Il est majeur")
    else:
        print("Il est mineur")

def recuperer_et_afficher_infos_personne(numero_personne):
    nom, age = recuperer_infos_personne(numero_personne)
    afficher_infos_personne(numero_personne, nom, age)

nb_personnes = 3
for i in range(nb_personnes): # 0 1 2
    recuperer_et_afficher_infos_personne(i + 1)


# ----------------------------------------------------
# fonctions récursives
# ----------------------------------------------------

def a(n, limit):
    print("n:", n)
    if n > limit:
        return
    a(n * n, limit)

# a(3, 1000000)

def demander_choix_utilisateur(min, max):
    reponse_str = input("Quel est votre choix entre " + str(min) + " et " + str(max) + "? ")
    try:
        reponse_int = int(reponse_str)
        if not min <= reponse_int <= max:
            print("ERREUR: Vous devez entrer un nombre entre", min, "et", max)
            return demander_choix_utilisateur(min, max)
        return reponse_int
    except:
        print("ERREUR: Vous devez entrer un nombre")
        return demander_choix_utilisateur(min, max)

# choix = demander_choix_utilisateur(1, 4)
# print("Coix de l'utilisateur:", choix)

# ----------------------------------------------------
# Call backs
# ----------------------------------------------------

""" un callback est simplement une fonction que tu passes à une autre fonction pour qu'elle soit appelée plus 
tard lorsqu'un événement ou une condition se produit. Donc les deux fonctions suivantes seront remplacées par 
une seule fonction qui prendra un callback en paramètre. Il y a aussi des options de fonctions synchrones et
asynchrones, mais ce n'est pas encore abordé dans ce cours."""

def afficher_table_multiplication(n): # remplacée par la fonction générique afficher_table
    for i in range(1, 10):
        print(i, "x", n, "= ", i * n)

def afficher_table_addition(n): # remplacée par la fonction générique afficher_table
    for i in range(1, 10):
        print(i, "+", n, "= ", i + n)

def afficher_table(n, operateur_str, operation_callback): ## Fonction générique qui prend un callback en paramètre
    for i in range(1, 10):
        print(i, operateur_str, n, "= ", operation_callback(i, n))

def addition_callback(a, b):
    return a + b

def multiplication_callback(a, b):
    return a * b

def power_callback(a, b):
    return pow(a, b) # return a ** b

""" 
afficher_table(2, "+", addition_callback)
print() 
afficher_table(2, "x", multiplication_callback)
print()
afficher_table(2, "^", power_callback)
"""

# On peut aussi utiliser des fonctions anonymes (lambda) pour les callbacks, ce qui est plus concis.
""" 
afficher_table(2, "+", lambda a, b: a + b)
afficher_table(2, "x", lambda a, b: a * b)
afficher_table(2, "^", lambda a, b: pow(a, b)) # ou a ** b  
"""

# ----------------------------------------------------
# Nombre variable de paramètres
# ----------------------------------------------------

def somme(*args):
    total = 0
    for arg in args:
        total += arg
    return total

def somme2(titre, *nombres):
    print("titre: ", titre)
    total = 0
    for nombre in nombres:
        total += nombre
    return total

def somme3(titre, **nombres): # permet de passer un nombre variable de paramètres nommés (key-value)
    print("titre: ", titre)
    total = 0
    for nom, valeur in nombres.items():
        total += valeur
    return total

print()
print(somme(1, 6, 3, 12, 5))
print(somme2("2- Somme des nombres")) 
print(somme2("2- Somme des nombres", 1, 6, 3, 12, 5))
print(somme3("3- Somme des nombres", a=1, b=6, c=3, d=12, e=5))
    
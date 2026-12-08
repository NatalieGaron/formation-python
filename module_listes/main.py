# LES COLLECTIONS: LISTES / TUPLES
# Append / Extend / += / Insert

""" noms = ["Turbo", "Cappucc", "Naboo"]
noms_supplementaires = ["Linus", "Wagner", "Gilles", "Rats"]
noms.append(noms_supplementaires) 
print(noms) # ['Turbo', 'Cappucc', 'Naboo', ['Linus', 'Wagner', 'Gilles', 'Rats']]

# On a une liste à l'intérieur de la liste comme un élément, on doit faire 
# autrement si on veut ajouter les éléments de la deuxième liste à la première

noms2 = ["Turbo", "Cappucc", "Naboo"]
noms_supplementaires2 = ["Linus", "Wagner", "Gilles", "Rats"]
for nom in noms_supplementaires2:
    noms2.append(nom)
print(noms2) # ['Turbo', 'Cappucc', 'Naboo', 'Linus', 'Wagner', 'Gilles', 'Rats']

noms3 = ["Turbo", "Cappucc", "Naboo"]
noms_supplementaires3 = ["Linus", "Wagner", "Gilles", "Rats"]
noms3.extend(noms_supplementaires) # donne même chose que boucle for sans avoir à faire une boucle
print(noms3) # ['Turbo', 'Cappucc', 'Naboo', 'Linus', 'Wagner', 'Gilles', 'Rats']

noms4 = ["Turbo", "Cappucc", "Naboo"]
noms_supplementaires4 = ["Linus", "Wagner", "Gilles", "Rats"]
noms4 += noms_supplementaires4 # donne même chose que boucle for sans avoir à faire une boucle
print(noms4) # ['Turbo', 'Cappucc', 'Naboo', 'Linus', 'Wagner', 'Gilles', 'Rats']
noms4.append("Kiki") # Ajoute "Kiki" à la fin
print(noms4) # ['Turbo', 'Cappucc', 'Naboo', 'Linus', 'Wagner', 'Gilles', 'Rats', 'Kiki']
noms4.insert(2, "Belzébuth") # Ajoute "Belzébuth" à l'index 2 (troisième élément)
print(noms4) # ['Turbo', 'Cappucc', 'Belzébuth', 'Naboo', 'Linus', 'Wagner', 'Gilles', 'Rats', 'Kiki']
 """

# LES COLLECTIONS: LISTES / TUPLES
# Slices

""" noms = ["Turbo", "Cappucc", "Naboo", "Linus", "Wagner", "Gilles", "Rats"]
print(noms[2:5]) # ['Naboo', 'Linus', 'Wagner']
print(noms[0:4]) # ['Turbo', 'Cappucc', 'Naboo', 'Linus']
print(noms[:4]) # ['Turbo', 'Cappucc', 'Naboo', 'Linus']
print(noms[0:]) # ['Turbo', 'Cappucc', 'Naboo', 'Linus', 'Wagner', 'Gilles', 'Rats']
 
# Pour le code suivant:
#   Dans le premier cas ça pointe sur la même liste en mémoire 
#   Dans le deuxième cas (avec [:]) ce sont deux blocs différents

# Cas 1
slices_noms = noms
slices_noms[0] = "Kiki"
print(slices_noms) # ['Kiki', 'Cappucc', 'Naboo', 'Linus', 'Wagner', 'Gilles', 'Rats']
print(noms) # ['Kiki', 'Cappucc', 'Naboo', 'Linus', 'Wagner', 'Gilles', 'Rats']

# Cas 2
noms2 = ["Turbo", "Cappucc", "Naboo", "Linus", "Wagner", "Gilles", "Rats"]
slices_noms2 = noms2[:]
slices_noms2[0] = "Kiki"
print(slices_noms2) # ['Kiki', 'Cappucc', 'Naboo', 'Linus', 'Wagner', 'Gilles', 'Rats']
print(noms2) # ['Turbo', 'Cappucc', 'Naboo', 'Linus', 'Wagner', 'Gilles', 'Rats']
slices_noms3 = noms2[:len(noms2)-1] # slices_noms va contenir la liste sauf le dernier élément
print(slices_noms3) # ['Turbo', 'Cappucc', 'Naboo', 'Linus', 'Wagner', 'Gilles']
slices_noms4 = noms2[:-1] # fait la même chose
print(slices_noms4) # ['Turbo', 'Cappucc', 'Naboo', 'Linus', 'Wagner', 'Gilles'] """

# LES COLLECTIONS: LISTES / TUPLES
# Tris : Sort / Sorted

# Une opération inplace est quand on ne créé pas de nouvelle liste mais travaille 
# sur la liste existante, donc sort est une opération inplace

""" noms = ["Turbo", "Cappucc", 'Wagner', "Naboo", "Linus", "Wagner"]
print(noms) # ['Turbo', 'Cappucc', 'Wagner', 'Naboo', 'Linus']
noms.sort()
print(noms) # ['Cappucc', 'Linus', 'Naboo', 'Turbo', 'Wagner']
noms.reverse()
print(noms) # ['Wagner', 'Wagner', 'Turbo', 'Naboo', 'Linus', 'Cappucc']

noms2 = ["Turbo", "Cappucc", 'Wagner', "Naboo", "Linus", "Wagner"]
print(noms2) # ['Turbo', 'Cappucc', 'Wagner', 'Naboo', 'Linus']
noms2.sort(reverse=True)
print(noms2) # ['Wagner', 'Wagner', 'Turbo', 'Naboo', 'Linus', 'Cappucc']

noms3 = ["Turbo", "Cappucc", "Wagner", "Naboo", "Linus"]
noms3_tries = sorted(noms3) # pas inplace
print (noms3) # ['Turbo', 'Cappucc', 'Wagner', 'Naboo', 'Linus']
print(noms3_tries) # ['Cappucc', 'Linus', 'Naboo', 'Turbo', 'Wagner']

noms4 = ["Turbo", "Cappucc", 'Wagner', "Naboo", "Linus"]
print(noms4) # ['Turbo', 'Cappucc', 'Wagner', 'Naboo', 'Linus']
noms4_tries = sorted(noms4, reverse=True) 
print(noms4_tries) # ['Cappucc', 'Linus', 'Naboo', 'Turbo', 'Wagner']

# Par défaute .sort() trie par ordre alphabétique pour chaîne caractère
# Pour nombres du plus petit au plus grand

noms5 = ["Turbo", "Cappucc", 'Wagner', "Naboo", "Linus"]
noms5.sort(key=lambda  x : x) # il va simplement trier x en ordre alphabétique (similaire à Linq)
print(noms5) # ['Cappucc', 'Linus', 'Naboo', 'Turbo', 'Wagner']

noms6 = ["Turbo", "Cappucc", 'Wagner', "Naboo", "Linus", "Jill"]
noms6.sort(key=lambda  nom : len(nom)) # il va trier en ordre de nombres de caractères
print(noms6) # ['Jill', 'Turbo', 'Naboo', 'Linus', 'Wagner', 'Cappucc']

# Si on veut écrire notre fonction pour mettre dedans

def tri_lomgueur_car(nom):
    return len(nom)

noms7 = ["Turbo", "Cappucc", 'Wagner', "Naboo", "Linus", "Jill"]
noms7.sort(key=tri_lomgueur_car)
print(noms7) # ['Jill', 'Turbo', 'Naboo', 'Linus', 'Wagner', 'Cappucc'] """

# LES COLLECTIONS: LISTES / TUPLES
# Opérations sur éléments : min, max, in, sum

""" noms = ["Turbo", "Cappucc", 'Wagner', "Naboo", "Linus"]
ages = [21, 20, 30, 25, 22]
print(min(ages)) # 20
print(max(ages)) # 30
print(min(noms)) # Cappucc plus bas dans ordre alphabétique
print(max(noms)) # Wagner

# Existe
if "Naboo" in noms:
    print("Existe")
else:
    print("Absent")

# Absent
if "Bouette" in noms:
    print("Existe")
else:
    print("Absent")
 """

# LES COLLECTIONS: LISTES / TUPLES
# Swapper (échanger) deux éléments d'une site

""" noms = ["Turbo", "Cappucc", 'Wagner', "Naboo", "Linus"]
print(noms) # ['Turbo', 'Cappucc', 'Wagner', 'Naboo', 'Linus']
temp = noms[4]
noms[4] = noms[0]
noms[0] = temp
print(noms) # ['Linus', 'Cappucc', 'Wagner', 'Naboo', 'Turbo']
noms[1], noms[3] = noms[3], noms[1] # Autre façon de permuter
print(noms) # ['Linus', 'Naboo', 'Wagner', 'Cappucc', 'Turbo']
noms[1], noms[3], noms[0] = noms[3], noms[1], "Patate"
print(noms) # ['Patate', 'Cappucc', 'Wagner', 'Naboo', 'Turbo']
 """

# LES COLLECTIONS: LISTES / TUPLES
# join et split

""" noms = ["Turbo", "Cappucc", 'Wagner', "Naboo", "Linus"]
noms_join = ", ".join(noms)
print(noms_join) # Turbo, Cappucc, Wagner, Naboo, Linus
noms2 = noms_join.split(", ")
print(noms2) # ['Turbo', 'Cappucc', 'Wagner', 'Naboo', 'Linus'] """

# LES COLLECTIONS: LISTES / TUPLES
# index, find et count

""" noms = ["Turbo", "Cappucc", "Wagner", "Naboo", "Linus"]
# print(noms.index("Naboo")) # 3, on se prend un exception si on entre une valeur inexistante
element_cherche = "Cappucc"
# 1
if element_cherche in noms:
    print(noms.index(element_cherche))
else:
    print("Pas là")
noms2 = ["Turbo", "Cappucc", "Wagner", "Naboo", "Linus", "Wagner"]
print(noms2.index("Wagner")) # 2 (premier élément trouvé de la liste)
print(noms2.index("Wagner", 3)) # 5 (premier élément trouvé à partir de l'index 3)

# nb_occurences = 2
# Élément recherché trouvé à 0
# Élément recherché trouvé à 1
element_cherche = "Wagner"
nb_occurences = noms2.count("Wagner")
print("nb_occurences =", nb_occurences) # 2
if nb_occurences > 0:
    index_occurence = 0
    for i in range(nb_occurences):
        index_occurence = noms2.index(element_cherche, index_occurence)
        print("Élément recherché trouvé à", index_occurence)
        index_occurence += 1
else:
    print("Pas là")

a = "Wagner-Naboo-Linus"
i = a.find("Naboo")
print(i) # 7
 """

# LES COLLECTIONS: LISTES / TUPLES
# Les Complétions de listes

""" noms = ["Turbo", "Cappucc", "Wagner", "Naboo", "Linus"]

longueur_noms = []
for nom in noms:
    longueur_noms.append(len(nom))
print(longueur_noms) # [5, 7, 6, 5, 5]

longueur_noms2 = [nom for nom in noms]
print(longueur_noms2) # ['Turbo', 'Cappucc', 'Wagner', 'Naboo', 'Linus']
longueur_noms3 = [len(nom) for nom in noms]
print(longueur_noms3) # [5, 7, 6, 5, 5]
longueur_noms4 = [len(nom) for nom in noms if len(nom) < 7]
print(longueur_noms4) # [5, 6, 5, 5]
longueur_noms5 = [len(nom) if len(nom) < 7 else 0 for nom in noms]
print(longueur_noms5) # [5, 0, 6, 5, 5]

a = [i for i in range(5)]
print(a) # [0, 1, 2, 3, 4]
a2 = [i for i in range(5) if (i // 2) * 2 == i] # Pour obtenir nombres pairs
print(a2) # [0, 2, 4]
a3 = [True if (i // 2) * 2 == i else False for i in range(5)] 
print(a3) # [True, False, True, False, True]
a4 = [(i, True if (i // 2) * 2 == i else False) for i in range(5)] # Pour des tuples
print(a4) # [(0, True), (1, False), (2, True), (3, False), (4, True)] """

# LES COLLECTIONS: LISTES / TUPLES
# any / all

""" noms = ["Turbo", "Cappucc", "Wagner", "Naboo", "Linus"]
a = [False, True, False, False, True]
print(any(a)) # True
print(all(a)) # False

# Touvé
found = False
for nom in noms:
    if "n" in nom.lower():
        found = True
        break
if (found):
    print("Trouvé")
else:
    print("Pas trouvé")

noms_avec_z = [True if "n" in nom.lower() else False for nom in noms]
print(noms_avec_z) # [False, False, True, True, True]
noms_avec_z_existe = any(noms_avec_z)
print(noms_avec_z_existe) # True
noms_tous_avec_z = all(noms_avec_z)
print(noms_tous_avec_z) # False """

# Tester si une chaînes contient des chiffres
# any / isdigit

""" def chaine_contient_chiffre(ma_chaine):
    contient = False
    for c in ma_chaine:
        if c.isdigit():
            return True
    return False

print("45".isdigit()) # True
print("aaddd45".isdigit()) # False

print(chaine_contient_chiffre("gfdsgdsgfdsgfs")) # False
print(chaine_contient_chiffre("gf67sgdsg33sgfs")) # True

# nom = input("Quel est le nom?")
# if nom == "":
#     print("Nom vide")
# elif chaine_contient_chiffre(nom):
#     print("Le nom contient des chiffres")
# else:
#     print("Ok")

nom2 = "toto12"
digits = [c for c in nom2]
print(digits) # ['t', 'o', 't', 'o', '1', '2']

isdig = [c.isdigit() for c in nom2]
print(isdig) # [False, False, False, False, True, True]

contient_chiffre = any([c.isdigit() for c in nom2])
print(contient_chiffre) # True """

# LES COLLECTIONS: LISTES / TUPLES
# Exercice insensible à case

""" def element_dans_liste(e, l):
    for i in l:
        if i.lower() == e.lower():
            return True
    return False

def element_dans_liste2(e, l):
    l_lower = [el.lower() for el in l]
    return e.lower() in l_lower

noms = ["Turbo", "Cappucc", "Wagner", "Naboo", "Linus"]

# Là
if element_dans_liste("CappUCc", noms):
    print("Là")
else:
    print("Pas là")

# Là
if element_dans_liste2("CappUCc", noms):
    print("Là")
else:
    print("Pas là") """

# LES COLLECTIONS : LISTES / TUPLES
# Exercice "Extraire les extensions"

'''
Sortie doit être ceci:
notepad.exe (Executable)
mon.fichier.perso.doc (Document Word)
notes.TXT (Document Texte)
vacances.jpeg (Image JPEG)
planning (Aucune extension)
data.dat (Extension non connue)
Utiliser:
 lower/upper 
 in / index / for
 split
 -1
'''

""" fichiers = ("notepad.exe", "mon.fichier.perso.doc", "notes.TXT", "vacances.jpeg", "planning", "data.dat")

definition_extensions = (("doc", "Document Word"),
                        ("exe", "Executable"),
                        ("txt", "Document Texte"),
                        ("jpeg", "Image JPEG"))

# équivalent de definition_extensions mais avec un dictionnaire (plus simple à travailler)
# sera abordé plus târd
definition_extensions_dict = {"doc": "Document Word",
                             "exe": "Executable",
                             "txt": "Document Texte",
                             "jpeg": "Image JPEG"}

def get_extension(name):
    parts = name.split(".")
    n = len(parts)
    if n == 1:
        return "(Aucune extension)"
    else:
        return get_definition_ext(parts[-1])

def get_definition_ext(ext):
    for paireval in definition_extensions:
        if paireval[0].lower() == ext.lower():
            return "(" + paireval[1] + ")"
    return "(Extension non connue)"

for fname in fichiers:
    print(fname, get_extension(fname)) """

# LES COLLECTIONS : LISTES / TUPLES
# Exercice "Nombre total de caractères"

""" #          0        1        2           3           4      5
noms = ["Jean", "Sophie", "Martin", "Christophe", "Zoe", "Martin"]

# 1- Avec for et len
nombre_char = 0
for nom in noms:
    nombre_char += len(nom)
print(nombre_char) # 35

# 2- Complétion de liste + sum
nombre_char2 = [len(nom) for nom in noms]
print(sum(nombre_char2)) # 35

# 3- Join et len
noms_colle = "".join(noms)
print(len(noms_colle)) # 35 """

# LES COLLECTIONS : LISTES / TUPLES
# Collections: Zip

""" pizzas_nom = ("All dressed", "Végétarienne", "Bacon")
pizzas_prix = (10.5, 11.25, 11.40)

# On peut générer un tuple avec la fonction zip
# Par contre on ne peut voir les éléments d'un zip
# On doit appeller list

noms_prix = list(zip(pizzas_nom, pizzas_prix))
print("Liste:", noms_prix) # Liste: [('All dressed', 10.5), ('Végétarienne', 11.25), ('Bacon', 11.4)]
print()

# All dressed - 10.5 $
# Végétarienne - 11.25 $
# Bacon - 11.4 $
for (nom, prix) in noms_prix:
    print(f"{nom} - {prix} $")

print()
list_unzipped = list(zip(*noms_prix)) 
print(list_unzipped) # [('All dressed', 'Végétarienne', 'Bacon'), (10.5, 11.25, 11.4)]

print()
pn, pp = list(zip(*noms_prix)) 
print(pn)
print(pp) """

# LES COLLECTIONS : LISTES / TUPLES
# Le Set

noms = ["Marie", "Paul", "Jean", "Marc", "Emilie", "Marie"]
noms_sans_doublons = list(set(noms))
print(noms_sans_doublons) # ['Marie', 'Jean', 'Paul', 'Marc', 'Emilie']
print(noms_sans_doublons[0]) # Marie
print()

# Marc
# Emilie
# Jean
# Paul
# Marie
for s in noms_sans_doublons:
    print(s)
print()

# Le set n'a pas de notion d'ordre
# Les doublons ont disparu
# Et on ne peut pas l'indexer

set_noms = { "Marie", "Paul", "Jean", "Marc", "Emilie", "Marie" }
print(set_noms) # {'Marie', 'Paul', 'Marc', 'Jean', 'Emilie'} Le doublon est enlevé

# Marie
# Paul
# Jean
# Marc
# Emilie
for s in set_noms:
    print(s)

# PS: Une fonction in-place est une fonction qui modifie directement les qu'elle 
# reçoit, plutôt que de créer une copie et de retourner un nouvel objet.
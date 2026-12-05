# LES COLLECTIONS: LISTES / TUPLES
# Append / Extend / += / Insert

"""
noms = ["Turbo", "Cappucc", "Naboo"]
noms_supplementaires = ["Linus", "Wagner", "Gilles", "Rats"]
"""

# donne ['Turbo', 'Cappucc', 'Naboo', ['Linus', 'Wagner', 'Gilles', 'Rats']]
# noms.append(noms_supplementaires) 

# On a une liste à l'intérieur de la liste comme un élément, on doit
# faire autrement si on veut ajouter les éléments de la deuxième liste 
# à la première

# donne ['Turbo', 'Cappucc', 'Naboo', 'Linus', 'Wagner', 'Gilles', 'Rats']
"""
for nom in noms_supplementaires:
    noms.append(nom)
"""
# noms.extend(noms_supplementaires) # donne même chose que boucle for sans avoir à faire une boucle
# noms += noms_supplementaires # donne même chose que boucle for sans avoir à faire une boucle
# noms.append("Kiki") # Ajoute "Kiki" à la fin
# noms.insert(1, "Kiki") # Ajoute "Kiki" à l'index 1 (deuxième élément)

# print(noms)

# LES COLLECTIONS: LISTES / TUPLES
# Slices

""" 
noms = ["Turbo", "Cappucc", "Naboo", "Linus", "Wagner", "Gilles", "Rats"]
print(noms[2:5]) # ['Naboo', 'Linus', 'Wagner']
print(noms[0:4]) # ['Turbo', 'Cappucc', 'Naboo', 'Linus']
print(noms[:4]) # ['Turbo', 'Cappucc', 'Naboo', 'Linus']
print(noms[0:]) # ['Turbo', 'Cappucc', 'Naboo', 'Linus', 'Wagner', 'Gilles', 'Rats']
""" 

""" 
Pour le code suivant:
Dans le premier cas ça pointe sur la même liste en mémoire alors que 
dans le deuxième cas (avec [:]) ce sont deux blocs différents
"""
""" 
# Cas 1
slices_noms = noms
slices_noms[0] = "Kiki"
print(slices_noms) # ['Kiki', 'Cappucc', 'Naboo', 'Linus', 'Wagner', 'Gilles', 'Rats']
print(noms) # ['Kiki', 'Cappucc', 'Naboo', 'Linus', 'Wagner', 'Gilles', 'Rats']

# Cas 2
slices_noms = noms[:]
slices_noms[0] = "Kiki"
print(slices_noms) # ['Kiki', 'Cappucc', 'Naboo', 'Linus', 'Wagner', 'Gilles', 'Rats']
print(noms) # ['Turbo', 'Cappucc', 'Naboo', 'Linus', 'Wagner', 'Gilles', 'Rats']

slices_noms = noms[:len(noms)-1] # slices_noms va contenir la liste sauf le dernier élément
slices_noms = noms[:-1] # fait la même chose

""" 


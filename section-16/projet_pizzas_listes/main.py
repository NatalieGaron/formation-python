pizzas = ["Margherita", "Pepperoni", "All dressed", "Vegetarian"]
# pizzas = []

def tri_personnalise(pizza):
    return len(pizza) # tri par longueur du nom de la pizza

def afficher_pizzas(pizzas, n_premiers = -1):
    # pizzas.sort() # tri par ordre alphabétique
    # pizzas.sort(reverse=True) # tri par ordre alphabétique inversé
    # pizzas.sort(key=tri_personnalise) # tri personnalisé
    
    c = pizzas  
    if not n_premiers == -1:
        c = pizzas[:n_premiers]  # par défaut, premier élément à l'index 0

    if len(c) == 0:
        print("Aucune pizza dans la liste.")
        return # equivalent à mettre un else pour ne pas exécuter le reste de la fonction
    print(f"Liste des pizzas ({len(c)}):")
    for pizza in c:
        print(pizza)
    print("Première pizza de la liste:", c[0])
    print("Dernière pizza de la liste:", c[-1])

def ajouter_pizza_utilisateur(pizzas):
    input_pizza = input("Entrez le nom d'une pizza à ajouter (ou appuyez sur Entrée pour terminer): ")
    if pizza_existe(input_pizza, pizzas):
        print("Cette pizza est déjà dans la liste.")
        return
    pizzas.append(input_pizza)

def pizza_existe(pizza, pizzas):
    for i in pizzas:
        if pizza.lower() == i.lower():
            return True
    # return pizza in pizzas fonctionne aussi

ajouter_pizza_utilisateur(pizzas)
afficher_pizzas(pizzas)
print()

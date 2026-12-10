# nom, prix, ingrédients, végétarienne

class Pizza:
    def __init__(self, pnom, pprix, pingredients, pvege=False):
        self.nom = pnom
        self.prix = pprix
        self.ingredients = pingredients
        self.vege = pvege

    def Afficher(self):
        # print(self.nom, self.prix, "$")
        print(f"PIZZA {self.nom}: {self.prix} $ {"- Végé" if self.vege else ""}")
        print(", ".join(self.ingredients))
        print()

pizza1 = Pizza("All dressed", 13.45, ("olives", "tomates", "oignons", "bacon"))
pizza2 = Pizza("Végé", 11.45, ("olives", "tomates", "oignons", "poivrons", "champignons"), True)
pizza3 = Pizza("Oignons-bacon", 12.45, ("oignons", "bacon"))
pizza4 = Pizza("Pepperoni", 10.45, ("pepperoni",))
pizza5 = Pizza("Oignons-herbes", 9.45, ("oignons", "persil", "origan", "ciboulette"), True)

pizzas = (pizza1, pizza2, pizza3, pizza4, pizza5)

# Boucles : Afficher
print("------------ Pizzas ------------")
for p in pizzas:
        p.Afficher()

# (1) Les pizzas végétariennes
print("------------ Pizzas ------------")
for p in pizzas:
    if p.vege:
        p.Afficher()

# (2) Les pizzas non-végétariennes
print("------------ Pizzas ------------")
for p in pizzas:
    if not p.vege:
        p.Afficher()

# (3) Les pizzas contenant de la tomate
print("------------ Pizzas ------------")
for p in pizzas:
    if "tomates" in p.ingredients: 
        p.Afficher()

# (4) Les pizzas de moins de 11.00 $
print("------------ Pizzas ------------")
for p in pizzas:
    if p.prix < 11.00: 
        p.Afficher()
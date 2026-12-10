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

pizzas = [
    Pizza("All dressed", 13.45, ("olives", "tomates", "oignons", "bacon")), 
    Pizza("Végé", 11.45, ("olives", "tomates", "oignons", "poivrons", "champignons"), True), 
    Pizza("Oignons-bacon", 12.45, ("oignons", "bacon")), 
    Pizza("Pepperoni", 10.45, ("pepperoni",)), 
    Pizza("Oignons-herbes", 9.45, ("oignons", "persil", "origan", "ciboulette"), True)
]

def tri_nom(e):
    return e.nom

def tri_prix(e):
    return e.prix

def tri_nombre_ingredients(e):
    return len(e.ingredients)

pizzas.sort(key=tri_nom)
print("----------Triées par noms-----------")
print()
for p in pizzas:
        p.Afficher()

pizzas.sort(key=tri_prix)
print("----------Triées par prix----------")
print()
for p in pizzas:
        p.Afficher()

pizzas.sort(key=tri_prix, reverse=True)
print("----------Triées par prix en ordre inversé----------")
print()
for p in pizzas:
        p.Afficher()

pizzas.sort(key=tri_nombre_ingredients)
print("----------Triées par nombre ingrédients----------")
print()
for p in pizzas:
        p.Afficher()
# nom, prix, ingrédients, végétarienne

class Pizza:
    def __init__(self, pnom, pprix, pingredients, pvege=False):
        self.nom = pnom
        self.prix = pprix
        self.ingredients = pingredients
        self.vege = pvege

    def Afficher(self):
        print(f"PIZZA {self.nom}: {self.prix} $ {"- Végé" if self.vege else ""}")
        print(", ".join(self.ingredients))
        print()

class PizzaPersonnalisee(Pizza):
    PRIX_BASE = 8.0
    PRIX_INGREDIENT = 2.5

    dern_numero = 0

    def __init__(self):
        PizzaPersonnalisee.dern_numero += 1
        self.numero = PizzaPersonnalisee.dern_numero
        super().__init__("Personnalisée " + str(self.numero), 0, [])
        self.demander_ingredients_utilisateur()
        self.Calculer_prix()

    def demander_ingredients_utilisateur(self):
         print(f"Ingrédients pour la pizza personnalisée {self.numero}")

         while True:
            ingredient = input("Ajouter un ingrédient (Enter pour terminer): ")
            if ingredient == "":
                return
            self.ingredients.append(ingredient)
            print(f"Vous avez {len(self.ingredients)} ingrédient(s) : {', '.join(self.ingredients)}")

    def Calculer_prix(self):
        self.prix = self.PRIX_BASE + (len(self.ingredients) * self.PRIX_INGREDIENT)

pizzas = [
    Pizza("All dressed", 13.45, ("olives", "tomates", "oignons", "bacon")), 
    Pizza("Végé", 11.45, ("olives", "tomates", "oignons", "poivrons", "champignons"), True), 
    Pizza("Oignons-bacon", 12.45, ("oignons", "bacon")), 
    Pizza("Pepperoni", 10.45, ("pepperoni",)), 
    Pizza("Oignons-herbes", 9.45, ("oignons", "persil", "origan", "ciboulette"), True),
    PizzaPersonnalisee(),
    PizzaPersonnalisee()
]

print()
for p in pizzas:
        p.Afficher()
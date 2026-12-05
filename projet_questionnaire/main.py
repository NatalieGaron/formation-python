# ------------------------
# --------Partie 1--------
# ------------------------

"""
def poser_question(question, choix_a, choix_b, choix_c, choix_d, reponse_correcte):
    global score

    print("Question:", question)
    print("(a)", choix_a)
    print("(b)", choix_b)
    print("(c)", choix_c)
    print("(d)", choix_d)

    ret = False
    choix_user = input("Votre réponse: ")
    if choix_user == reponse_correcte:
        score += 1
        ret = True
        print("C'est beau")
    else:
        print("C'est pas ça")
    print()
    

score = 0
poser_question("Quelle est la capitale de la France?", "Marseille", "Nice", "Paris", "Nantes", "c")
poser_question("Quelle est la capitale de l'Italie?", "Rome", "Venise", "Pise", "Florence", "a")
print(f"Votre score: {score}")
"""

# ------------------------
# --------Partie 2--------
# ------------------------

def demander_reponse_numerique_utilisateur(min, max):
    reponse_str = input(f"Votre réponse entre " + str(min) + " et " + str(max) + ": ")

    try:
        reponse_int = int(reponse_str)
        if min <= reponse_int <= max: 
            return reponse_int
        print(f"ERREUR: Entrez un nombre entre {min} et {max}")
    except:
        print("ERREUR: Entrez uniquement des chiffres")
        
    return demander_reponse_numerique_utilisateur(min, max)

def poser_question(question):
    # global score # n'est plus nécessaire car score géré et affiché autrement maintenant

    titre = question[0]
    choix = question[1]
    bonne_reponse = question[2]

    print("   " + titre)
    for i in range(len(choix)):
        print("   ", i+1, "-", choix[i])
    print()

    reponse_int = demander_reponse_numerique_utilisateur(1, len(choix))
    if choix[reponse_int - 1].lower() == bonne_reponse.lower():
        # score += 1 # n'est plus nécessaire car score géré et affiché autrement maintenant
        print("C'est beau")
        print()
        return True
    else:
        print("C'est pas ça")
    print()
    return False

def lancer_questionnaire(questionnaire):
    score = 0
    for question in questionnaire:
        if poser_question(question):
            score += 1
    print("Score final:", score, "sur", len(questionnaire))

questionnaire = (
    ("Quelle est la capitale de la France?", ("Marseille", "Nice", "Paris", "Nantes"), "Paris"), 
    ("Quelle est la capitale de l'Italie?", ("Rome", "Venise", "Pise", "Florence"), "Rome"), 
    ("Quelle est la capitale de la Belgique?", ("Anvers", "Bruxelles", "Bruges", "Liège"), "Bruxelles")
    )

lancer_questionnaire(questionnaire)

# print(f"Votre score: {score}")  # la variable score n'est plus globale

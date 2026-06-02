# ===============================
# Mini Gestionnaire de Recettes de Cuisine par ZOUBIR BENLAFQUIH
# ===============================

# Liste des recettes
recettes = []

# Catégories fixes (tuple — immuable)
CATEGORIES = (
    "Entrée",
    "Plat principal",
    "Dessert",
    "Boisson",
    "Snack"
)

# Identifiant automatique
next_id = 1


# ===============================
# MENU
# ===============================

def afficher_menu():
    print("\n===== Mini Gestionnaire de Recettes =====")
    print("1) Ajouter une recette")
    print("2) Lister les recettes")
    print("3) Voir les détails d'une recette")
    print("4) Rechercher une recette")
    print("5) Filtrer par catégorie")
    print("6) Modifier les ingrédients d'une recette")
    print("7) Supprimer une recette")
    print("8) Statistiques")
    print("0) Quitter")


# ===============================
# AJOUTER
# ===============================

def ajouter_recette():
    global next_id

    print("\n--- Ajouter une recette ---")

    # str.strip() — supprime les espaces en début/fin
    # str.title() — met en majuscule la première lettre de chaque mot
    titre = input("Titre de la recette : ").strip().title()

    if not titre:
        print("Le titre ne peut pas être vide.")
        return

    description = input("Description : ").strip()

    # Affichage des catégories (tuple)
    print("\nCatégories disponibles :")
    for i, cat in enumerate(CATEGORIES, start=1):
        print(f"  {i}) {cat}")

    choix_cat = input("Choisir une catégorie (numéro) : ").strip()

    # str.isdigit() — vérifie si la chaîne est un nombre entier
    if not choix_cat.isdigit():
        print("Choix invalide.")
        return

    index_cat = int(choix_cat) - 1

    if index_cat < 0 or index_cat >= len(CATEGORIES):
        print("Catégorie invalide.")
        return

    # Accès à un élément du tuple par index
    categorie = CATEGORIES[index_cat]

    # Ingrédients → set (éléments uniques, pas d'ordre)
    # str.split(",") — découpe la chaîne en liste
    # str.strip().lower() — normalise chaque ingrédient
    ingredients_saisie = input("Ingrédients (séparés par virgule) : ")
    ingredients = {
        ing.strip().lower()
        for ing in ingredients_saisie.split(",")
        if ing.strip()
    }

    # Allergènes → set (sous-ensemble possible des ingrédients)
    allergenes_saisie = input("Allergènes (séparés par virgule, laisser vide si aucun) : ")
    allergenes = {
        al.strip().lower()
        for al in allergenes_saisie.split(",")
        if al.strip()
    }

    # Étapes de préparation → list (ordre important)
    etapes = []
    print("Étapes de préparation (laisser vide pour terminer) :")
    numero_etape = 1

    while True:
        etape = input(f"  Étape {numero_etape} : ").strip()

        if not etape:
            break

        # list.append() — ajoute un élément en fin de liste
        etapes.append(etape)
        numero_etape += 1

    if not etapes:
        print("Une recette doit avoir au moins une étape.")
        return

    # Temps de préparation
    temps_saisie = input("Temps de préparation (en minutes) : ").strip()
    temps = int(temps_saisie) if temps_saisie.isdigit() else 0

    # Tags → set (mots-clés uniques)
    tags_saisie = input("Tags (séparés par virgule) : ")
    tags = {
        tag.strip().lower()
        for tag in tags_saisie.split(",")
        if tag.strip()
    }

    # Dictionnaire représentant la recette
    recette = {
        "id": next_id,
        "titre": titre,
        "description": description,
        "categorie": categorie,
        "ingredients": ingredients,
        "allergenes": allergenes,
        "etapes": etapes,
        "temps": temps,
        "tags": tags
    }

    # list.append() — ajoute la recette à la liste globale
    recettes.append(recette)

    # str.replace() — remplace "Plat principal" par sa version courte dans le message
    cat_affichee = categorie.replace("principal", "").strip()
    print(f" Recette '{titre}' ({cat_affichee}) ajoutée avec succès !")

    next_id += 1


# ===============================
# LISTER
# ===============================

def lister_recettes():

    if not recettes:
        print("Aucune recette enregistrée.")
        return

    print(f"\n--- {len(recettes)} recette(s) enregistrée(s) ---")

    for recette in recettes:

        # str.join() — assemble les tags en une seule chaîne
        tags_affichage = ", ".join(sorted(recette["tags"])) if recette["tags"] else "—"

        print(f"""
  ID        : {recette['id']}
  Titre     : {recette['titre']}
  Catégorie : {recette['categorie']}
  Temps     : {recette['temps']} min
  Tags      : {tags_affichage}
  {'—' * 35}""")


# ===============================
# DÉTAILS
# ===============================

def voir_details():

    choix = input("ID de la recette à afficher : ").strip()

    if not choix.isdigit():
        print("ID invalide.")
        return

    id_cible = int(choix)

    for recette in recettes:

        if recette["id"] == id_cible:

            # str.upper() — affiche le titre en majuscules
            print(f"\n{'=' * 42}")
            print(f"  {recette['titre'].upper()}")
            print(f"{'=' * 42}")

            print(f"Catégorie    : {recette['categorie']}")
            print(f"Description  : {recette['description']}")
            print(f"Temps        : {recette['temps']} minutes")

            # set trié et joint pour l'affichage
            print(f"Ingrédients  : {', '.join(sorted(recette['ingredients']))}")

            if recette["allergenes"]:
                print(f"Allergènes   : {', '.join(sorted(recette['allergenes']))}")
            else:
                print("Allergènes   : aucun")

            # list — affichage numéroté avec enumerate
            print("\nÉtapes de préparation :")
            for i, etape in enumerate(recette["etapes"], start=1):
                print(f"  {i}. {etape}")

            tags_affichage = ", ".join(sorted(recette["tags"])) if recette["tags"] else "—"
            print(f"\nTags : {tags_affichage}")
            return

    print("Recette introuvable.")


# ===============================
# RECHERCHE
# ===============================

def rechercher_recette():

    mot = input("Mot-clé (titre, description ou ingrédient) : ").strip().lower()

    if not mot:
        print("Veuillez saisir un mot-clé.")
        return

    resultats = []

    for recette in recettes:

        # str.lower() — recherche insensible à la casse
        titre_lower = recette["titre"].lower()
        desc_lower = recette["description"].lower()

        # str.__contains__ (opérateur in) sur str et sur set
        dans_titre = mot in titre_lower
        dans_desc = mot in desc_lower
        dans_ingredients = mot in recette["ingredients"]

        # any() avec une expression sur le set d'ingrédients
        dans_ingredient_partiel = any(mot in ing for ing in recette["ingredients"])

        if dans_titre or dans_desc or dans_ingredients or dans_ingredient_partiel:
            resultats.append(recette)

    if not resultats:
        print(f"Aucune recette trouvée pour « {mot} ».")
    else:
        print(f"\n{len(resultats)} résultat(s) pour « {mot} » :")
        for r in resultats:
            print(f"  [{r['id']}] {r['titre']}  —  {r['categorie']}")


# ===============================
# FILTRER PAR CATÉGORIE
# ===============================

def filtrer_par_categorie():

    print("\nCatégories :")
    for i, cat in enumerate(CATEGORIES, start=1):
        print(f"  {i}) {cat}")

    choix = input("Choisir une catégorie (numéro) : ").strip()

    if not choix.isdigit() or not (1 <= int(choix) <= len(CATEGORIES)):
        print("Choix invalide.")
        return

    cat_choisie = CATEGORIES[int(choix) - 1]

    # Filtrage avec une liste en compréhension
    filtrees = [r for r in recettes if r["categorie"] == cat_choisie]

    if not filtrees:
        print(f"Aucune recette dans la catégorie « {cat_choisie} ».")
        return

    print(f"\nRecettes dans « {cat_choisie} » ({len(filtrees)}) :")
    for r in filtrees:
        print(f"  [{r['id']}] {r['titre']}  —  {r['temps']} min")


# ===============================
# MODIFIER LES INGRÉDIENTS
# ===============================

def modifier_ingredients():

    choix = input("ID de la recette à modifier : ").strip()

    if not choix.isdigit():
        print("ID invalide.")
        return

    id_cible = int(choix)

    for recette in recettes:

        if recette["id"] == id_cible:

            print(f"\nRecette : {recette['titre']}")
            print(f"Ingrédients actuels : {', '.join(sorted(recette['ingredients']))}")

            print("\n  a) Ajouter un ingrédient")
            print("  b) Retirer un ingrédient")
            print("  c) Voir les ingrédients communs avec une autre recette")

            action = input("Votre choix (a/b/c) : ").strip().lower()

            if action == "a":
                nouvel_ing = input("Ingrédient à ajouter : ").strip().lower()
                if nouvel_ing:
                    # set.add() — ajoute un élément dans le set
                    recette["ingredients"].add(nouvel_ing)
                    print(f" « {nouvel_ing} » ajouté.")

            elif action == "b":
                ing_retirer = input("Ingrédient à retirer : ").strip().lower()
                # set.discard() — retire l'élément s'il existe (sans erreur sinon)
                recette["ingredients"].discard(ing_retirer)
                print(f" « {ing_retirer} » retiré (si présent).")

            elif action == "c":
                autre_id_saisie = input("ID de l'autre recette : ").strip()

                if not autre_id_saisie.isdigit():
                    print("ID invalide.")
                    return

                autre_id = int(autre_id_saisie)

                for autre in recettes:
                    if autre["id"] == autre_id and autre["id"] != id_cible:
                        # set.intersection() — ingrédients en commun
                        communs = recette["ingredients"].intersection(autre["ingredients"])
                        # set.difference() — ingrédients uniquement dans cette recette
                        uniquement_ici = recette["ingredients"].difference(autre["ingredients"])
                        # set.union() — tous les ingrédients des deux recettes
                        tous = recette["ingredients"].union(autre["ingredients"])

                        print(f"\nCommuns avec « {autre['titre']} » : {', '.join(sorted(communs)) if communs else 'aucun'}")
                        print(f"Uniquement dans « {recette['titre']} » : {', '.join(sorted(uniquement_ici)) if uniquement_ici else 'aucun'}")
                        print(f"Total combiné : {len(tous)} ingrédient(s) unique(s)")
                        return

                print("Recette introuvable.")
            else:
                print("Action invalide.")

            return

    print("Recette introuvable.")


# ===============================
# SUPPRIMER
# ===============================

def supprimer_recette():

    if not recettes:
        print("La liste est vide.")
        return

    choix = input("ID de la recette à supprimer : ").strip()

    if not choix.isdigit():
        print("ID invalide.")
        return

    id_supprimer = int(choix)

    for i, recette in enumerate(recettes):

        if recette["id"] == id_supprimer:

            # list.pop(i) — retire et retourne l'élément à l'index i
            supprimee = recettes.pop(i)
            print(f" Recette « {supprimee['titre']} » supprimée.")
            return

    print("Recette introuvable.")


# ===============================
# STATISTIQUES
# ===============================

def afficher_statistiques():

    if not recettes:
        print("Aucune donnée disponible.")
        return

    print("\n--- Statistiques globales ---")

    # dict — comptage par catégorie
    compteur_categories = {}

    for recette in recettes:
        cat = recette["categorie"]
        # dict.get() — retourne 0 si la clé n'existe pas encore
        compteur_categories[cat] = compteur_categories.get(cat, 0) + 1

    print("\nRecettes par catégorie :")
    # dict.items() — itère sur les paires clé-valeur
    for cat, nombre in compteur_categories.items():
        print(f"  {cat} : {nombre}")

    # set.union() — tous les ingrédients uniques de toutes les recettes
    tous_ingredients = set()
    for recette in recettes:
        tous_ingredients = tous_ingredients.union(recette["ingredients"])

    print(f"\nIngrédients uniques au total : {len(tous_ingredients)}")
    # str.join() + sorted() sur le set
    print(f"  {', '.join(sorted(tous_ingredients))}")

    # list.sort() — tri des recettes par temps de préparation (copie)
    par_temps = sorted(recettes, key=lambda r: r["temps"])

    print(f"\nRecette la plus rapide  : {par_temps[0]['titre']} ({par_temps[0]['temps']} min)")
    print(f"Recette la plus longue  : {par_temps[-1]['titre']} ({par_temps[-1]['temps']} min)")

    # Calcul du temps moyen (dict.values() → liste des temps)
    temps_total = sum(r["temps"] for r in recettes)
    temps_moyen = temps_total // len(recettes)
    print(f"Temps moyen de préparation : {temps_moyen} min")

    # Catégorie la plus populaire via dict.keys() / max()
    if compteur_categories:
        cat_top = max(compteur_categories, key=compteur_categories.get)
        print(f"\nCatégorie la plus représentée : {cat_top} ({compteur_categories[cat_top]} recette(s))")


def main():

    while True:

        afficher_menu()

        choix = input("Votre choix : ").strip()

        if choix == "1":
            ajouter_recette()

        elif choix == "2":
            lister_recettes()

        elif choix == "3":
            voir_details()

        elif choix == "4":
            rechercher_recette()

        elif choix == "5":
            filtrer_par_categorie()

        elif choix == "6":
            modifier_ingredients()

        elif choix == "7":
            supprimer_recette()

        elif choix == "8":
            afficher_statistiques()

        elif choix == "0":
            print("Bon appétit ! À bientôt !")
            break

        else:
            print("Choix invalide.")


if __name__ == "__main__":
    main()

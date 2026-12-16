from copy import deepcopy


STOCK_BOUTIQUE: dict = {
    "forgeron": {
        "sabre": {"categorie": "corps_a_corps", "prix": 80, "quantite": 2},
        "hachette": {"categorie": "corps_a_corps", "prix": 60, "quantite": 2},
        "arc court": {"categorie": "distance", "prix": 100, "quantite": 1},
        "bouclier en bois": {"categorie": "bouclier", "prix": 70, "quantite": 2},
    },
    "apothicaire": {
        "petite potion de soin": {"categorie": "soin", "prix": 20, "quantite": 3},
        "potion de soin": {"categorie": "soin", "prix": 45, "quantite": 2},
        "grande potion de soin": {"categorie": "soin", "prix": 75, "quantite": 1},
        "potion de force": {"categorie": "objets", "prix": 50, "quantite": 2},
        "elixir de rage": {"categorie": "objets", "prix": 90, "quantite": 1},
    },
}


def acheter(gameState: dict, vendeur: str) -> None:
    """Affiche le stock d'un vendeur et permet d'acheter un objet."""
    if vendeur not in STOCK_BOUTIQUE:
        print("Vendeur inconnu.")
        return

    if "stock_boutique" not in gameState:
        gameState["stock_boutique"] = deepcopy(STOCK_BOUTIQUE)

    stock: dict = gameState["stock_boutique"][vendeur]
    articles: list[str] = [
        nom for nom in stock if stock[nom]["quantite"] > 0
    ]

    if not articles:
        print("Le vendeur n'a plus rien à vendre.")
    else:
        print("Stock du " + vendeur + " :")
        for numero, nom in enumerate(articles, start=1):
            article: dict = stock[nom]
            print(
                f"{numero}. {nom} - {article['prix']} pièces "
                f"({article['quantite']} en stock)"
            )
        print("0. Quitter")

        choix: str = input("Votre choix : ").strip()
        while choix != "0" and (
            not choix.isdigit() or int(choix) < 1 or int(choix) > len(articles)
        ):
            print("Choix invalide.")
            choix = input("Votre choix : ").strip()

        if choix != "0":
            nom: str = articles[int(choix) - 1]
            article = stock[nom]
            if gameState["Or"] < article["prix"]:
                print("Vous n'avez pas assez de pièces.")
            else:
                categorie: str = article["categorie"]
                equipement: dict = {
                    "corps_a_corps": "Armes corps à corps",
                    "distance": "Armes à distance",
                    "bouclier": "Boucliers",
                }

                remplacer: bool = True
                if categorie in equipement:
                    cle: str = equipement[categorie]
                    actuel = gameState[cle]
                    if actuel not in ("", "?", None):
                        confirmation: str = input(
                            f"Remplacer {actuel} par {nom} ? "
                            "Tapez '+' pour confirmer : "
                        ).strip()
                        remplacer = confirmation == "+"

                    if remplacer:
                        gameState[cle] = nom
                else:
                    potions: dict = gameState["Potion"]
                    potions[nom] = potions.get(nom, 0) + 1

                if remplacer:
                    gameState["Or"] -= article["prix"]
                    article["quantite"] -= 1
                    print(f"Vous achetez {nom}.")
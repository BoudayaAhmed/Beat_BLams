from OUTILS.donnees import ARMES_CORPS_A_CORPS, ARMES_DISTANCE, BOUCLIERS


def decrire(categorie: str, objet: str) -> str:
    """Retourne l'objet avec ses caracteristiques."""
    nouveau: str = objet
    if categorie == "corps_a_corps":
        nouveau = f"{objet} (dégâts : {ARMES_CORPS_A_CORPS[objet]})"
    elif categorie == "distance":
        nouveau = f"{objet} (dégâts : {ARMES_DISTANCE[objet][0]}, dégâts subis en moins : {ARMES_DISTANCE[objet][1]})"
    elif categorie == "bouclier":
        nouveau = f"{objet} (dégâts subis en moins : {BOUCLIERS[objet]})"
    return nouveau


def ajouter_equipement(gameState: dict, categorie: str, objet: str) -> None:
    """
    Ajoute un objet a l'inventaire.
    categorie : "corps_a_corps", "distance", "bouclier", "soin" ou "objets"
    Pour arme / bouclier : si le joueur en a deja un, il choisit de remplacer ou non.
    """
    inventaire: dict = gameState["inventaire"]

    if categorie == "soin" or categorie == "objets":
        inventaire[categorie].append(objet)
        print(f"{objet} ajouté à l'inventaire !")
    elif inventaire[categorie] is None:
        inventaire[categorie] = objet
        print(f"Vous équipez {decrire(categorie, objet)}.")
    else:
        print(f"Vous allez remplacer {decrire(categorie, inventaire[categorie])}")
        print(f"par {decrire(categorie, objet)}.")
        choix: str = input("Tapez '+' pour remplacer, autre chose pour garder l'actuel : ").strip()
        if choix == "+":
            inventaire[categorie] = objet
            print(f"Vous équipez {objet}.")
        else:
            print(f"Vous gardez {inventaire[categorie]}.")
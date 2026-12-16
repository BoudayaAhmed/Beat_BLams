from OUTILS.donnees import (
    ARMES_CORPS_A_CORPS,
    ARMES_DISTANCE,
    BOUCLIERS,
    POTIONS_BOOST,
    POTIONS_SOIN,
)
from OUTILS.interface import choix, red
from OUTILS.potions import booster, soigner


def combat(
    gameState: dict,
    ennemie: dict,
    fuite: bool = True,
    Epartgner: bool = False,
) -> bool | None:
    """Retourne True si l'ennemi est vaincu, False si le héros perd, None s'il fuit."""
    inventaire: dict = gameState["inventaire"]
    if "vie_max" not in gameState:
        gameState["vie_max"] = gameState["vie"]
    if "bonus_degats" not in gameState:
        gameState["bonus_degats"] = 0

    vie_ennemie: int = ennemie["vie"]
    resultat: bool | None = None
    combat_actif: bool = True
    epargne: bool = False

    print(red("Ennemi en approche : " + ennemie["nom"]))
    print(
        "Vie : " + str(vie_ennemie)
        + " | Force : " + str(ennemie["force"])
    )

    if gameState["vie"] <= 0:
        resultat = False
        combat_actif = False
    elif vie_ennemie <= 0:
        resultat = True
        combat_actif = False

    while combat_actif:
        potions_disponibles: list[str] = []
        if gameState["vie"] < gameState["vie_max"]:
            for potion in inventaire["soin"]:
                if potion in POTIONS_SOIN:
                    potions_disponibles.append(potion)
        for potion in inventaire["objets"]:
            if potion in POTIONS_BOOST:
                potions_disponibles.append(potion)

        print(f"\nVotre vie : {gameState['vie']}/{gameState['vie_max']}")
        print(f"Vie de {ennemie['nom']} : {vie_ennemie}")

        actions: list[str] = ["Attaquer"]
        action_potion: int = 0
        action_fuite: int = 0
        action_epargner: int = 0
        if potions_disponibles:
            actions.append("Utiliser une potion")
            action_potion = len(actions)
        if fuite:
            actions.append("Fuir")
            action_fuite = len(actions)
        if Epartgner:
            actions.append("Épargner")
            action_epargner = len(actions)

        action: int = choix(gameState, actions)
        arme_distance_utilisee: bool = False

        if action == 1:
            armes: list[tuple[str, str, int]] = []
            arme_corps_a_corps = inventaire.get("corps_a_corps")
            arme_distance = inventaire.get("distance")

            if arme_corps_a_corps is not None:
                armes.append(
                    (
                        arme_corps_a_corps,
                        "corps_a_corps",
                        ARMES_CORPS_A_CORPS[arme_corps_a_corps],
                    )
                )
            if arme_distance is not None:
                armes.append(
                    (arme_distance, "distance", ARMES_DISTANCE[arme_distance][0])
                )

            if len(armes) > 1:
                numero_arme: int = choix(
                    gameState, [arme[0] for arme in armes]
                ) - 1
            elif armes:
                numero_arme = 0
            else:
                numero_arme = -1

            degats_arme: int = 0
            if numero_arme >= 0:
                degats_arme = armes[numero_arme][2]
                arme_distance_utilisee = armes[numero_arme][1] == "distance"

            degats_base: int = gameState["force"] + degats_arme
            degats: int = degats_base * (100 + gameState["bonus_degats"]) // 100
            vie_ennemie = max(0, vie_ennemie - degats)
            print(f"Vous infligez {degats} dégâts.")
        elif action == action_potion and action_potion != 0:
            numero_potion: int = choix(gameState, potions_disponibles) - 1
            potion_choisie: str = potions_disponibles[numero_potion]
            if potion_choisie in POTIONS_SOIN:
                soigner(gameState, potion_choisie)
            else:
                booster(gameState, potion_choisie)
        elif action == action_fuite and action_fuite != 0:
            combat_actif = False
        elif action == action_epargner and action_epargner != 0:
            resultat = True
            epargne = True
            combat_actif = False

        if combat_actif and vie_ennemie > 0:
            reduction_degats: int = 0
            bouclier = inventaire.get("bouclier")
            if bouclier is not None:
                reduction_degats += BOUCLIERS[bouclier]
            if arme_distance_utilisee:
                reduction_degats += ARMES_DISTANCE[inventaire["distance"]][1]

            degats_recus: int = max(
                0, ennemie["force"] - reduction_degats
            )
            gameState["vie"] = max(0, gameState["vie"] - degats_recus)
            print(f"{ennemie['nom']} vous inflige {degats_recus} dégâts.")

            if gameState["vie"] <= 0:
                resultat = False
                combat_actif = False
        elif combat_actif and vie_ennemie <= 0:
            resultat = True
            combat_actif = False

    gameState["bonus_degats"] = 0
    if epargne:
        print(f"Vous épargnez {ennemie['nom']}.")
    elif resultat is True:
        print(f"Vous avez vaincu {ennemie['nom']} !")
    elif resultat is False:
        print(f"Vous avez été vaincu par {ennemie['nom']}...")
    else:
        print("Vous fuyez le combat.")

    return resultat

from OUTILS.donnees import (
    ARMES_CORPS_A_CORPS,
    ARMES_DISTANCE,
    BOUCLIERS,
    POTIONS_BOOST,
    POTIONS_SOIN,
)
from interface import *
from OUTILS.potions import booster, soigner


def combat(gameState: dict, ennemie: dict,fuite:bool=True,Epartgner:bool=False):
    """
    Affiche un ennemi et lance le combat si le joueur accepte avec +.
    Retourne True en cas de victoire, False en cas de defaite, None en cas de refus.
    """

    dialogue(gameState,"Attention, "+red("ennemie en approche"),choix)
    print(red("┌")+red("─")*79+red("┐"),"\n"+
            red("│")+red(ennemie['nom']) +" "*(80-len_visible(str(ennemie["nom"])))+red("│"),
            red("│")+"Vie :"+yellow(ennemie['vie'])+"          "+"Force :"+yellow(ennemie["force"]) +" "*(80-len_visible(str(ennemie["vie"])+str(ennemie["force"]))-22)+red("│"),
            "\n"+red("└")+red("═")*79+red("┘"),)
    
    if ennemie["nature"]=="humain":
        reponse:int=choix(gameState,["Attaquer","Utiliser une potion","Fuire","Epargner"])

    elif ennemie["nature"]=="monstre":
        reponse:int=choix(gameState,["Attaquer","Utiliser une potion","Fuire"])

    resultat: bool = None

    inventaire: dict = gameState["inventaire"]
    vie_ennemie: int = ennemie["vie"]
    en_combat: bool = gameState["vie"] > 0

    while en_combat:
        potions_disponibles: list[str] = []
        for potion in inventaire["soin"]:
            if potion in POTIONS_SOIN and gameState["vie"] < gameState["vie_max"]:
                potions_disponibles.append(potion)
        for potion in inventaire["objets"]:
            if potion in POTIONS_BOOST:
                potions_disponibles.append(potion)

        print(f"\nVotre vie : {gameState['vie']}/{gameState['vie_max']}")
        print(f"Vie de {ennemie['nom']} : {vie_ennemie}")
        print("1. Attaquer")
        if potions_disponibles:
            print("2. Utiliser une potion")

        action: str = input("Votre action : ").strip()
        while action != "1" and (action != "2" or not potions_disponibles):
            print("Choix invalide.")
            action = input("Votre action : ").strip()

        arme_distance_utilisee: bool = False
        if action == "1":
            arme_corps_a_corps: str = inventaire["corps_a_corps"]
            arme_distance: str = inventaire["distance"]
            degats_arme: int = 0

            if arme_corps_a_corps is not None and arme_distance is not None:
                print(f"1. {arme_corps_a_corps}")
                print(f"2. {arme_distance}")
                choix_arme: str = input("Choisissez votre arme : ").strip()
                while choix_arme != "1" and choix_arme != "2":
                    print("Choix invalide.")
                    choix_arme = input("Choisissez votre arme : ").strip()
                if choix_arme == "1":
                    degats_arme = ARMES_CORPS_A_CORPS[arme_corps_a_corps]
                else:
                    degats_arme = ARMES_DISTANCE[arme_distance][0]
                    arme_distance_utilisee = True
            elif arme_corps_a_corps is not None:
                degats_arme = ARMES_CORPS_A_CORPS[arme_corps_a_corps]
            elif arme_distance is not None:
                degats_arme = ARMES_DISTANCE[arme_distance][0]
                arme_distance_utilisee = True

            degats: int = gameState["force"] + degats_arme + gameState["bonus_degats"]
            vie_ennemie = max(0, vie_ennemie - degats)
            print(f"Vous infligez {degats} dégâts.")
        else:
            print("Choisissez une potion :")
            numero_potion: int = 1
            for potion in potions_disponibles:
                print(f"{numero_potion}. {potion}")
                numero_potion += 1
            choix_potion: str = input("Votre choix : ").strip()
            while (
                not choix_potion.isdigit()
                or int(choix_potion) < 1
                or int(choix_potion) > len(potions_disponibles)
            ):
                print("Choix invalide.")
                choix_potion = input("Votre choix : ").strip()
            potion_choisie: str = potions_disponibles[int(choix_potion) - 1]
            if potion_choisie in POTIONS_SOIN:
                soigner(gameState, potion_choisie)
            else:
                booster(gameState, potion_choisie)

        if vie_ennemie > 0:
            reduction_bouclier: int = 0
            if inventaire["bouclier"] is not None:
                reduction_bouclier = BOUCLIERS[inventaire["bouclier"]]
            reduction_distance: int = 0
            if arme_distance_utilisee:
                reduction_distance = ARMES_DISTANCE[inventaire["distance"]][1]
            degats_recus: int = max(
                0, ennemie["force"] - reduction_bouclier - reduction_distance
            )
            gameState["vie"] = max(0, gameState["vie"] - degats_recus)
            print(f"{ennemie['nom']} vous inflige {degats_recus} dégâts.")
            en_combat = gameState["vie"] > 0
        else:
            en_combat = False

        if vie_ennemie <= 0:
            print(f"Vous avez vaincu {ennemie['nom']} !")
            resultat = True
        else:
            print(f"Vous avez été vaincu par {ennemie['nom']}...")
            resultat = False
        gameState["bonus_degats"] = 0
        
        print("Vous refusez le combat.")

    return resultat
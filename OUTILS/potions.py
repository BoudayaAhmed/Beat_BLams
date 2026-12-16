from OUTILS.donnees import POTIONS_SOIN, POTIONS_BOOST
from OUTILS.interface import gray

def soigner(gameState: dict, potion: str) -> None:

    #Boit une potion de soin : rend des points de vie (sans depasser vie_max)
    gameState["inventaire"]["soin"].remove(potion)

    gameState["vie"] = min(gameState["vie"] + POTIONS_SOIN[potion], gameState["vie_max"])

    print(gray(f"Vous buvez {potion}. Vie : {gameState['vie']}/{gameState['vie_max']}."))


def booster(gameState: dict, potion: str) -> None:
    
    #Boit une potion de boost : + de degats pour UN combat (le combat remet bonus_degats à 0).
    gameState["inventaire"]["objets"].remove(potion)
    gameState["bonus_degats"] += POTIONS_BOOST[potion]
    print(gray(f"Vous buvez {potion}. Bonus de dégâts: +{POTIONS_BOOST[potion]}% = {gameState['bonus_degats']}"))
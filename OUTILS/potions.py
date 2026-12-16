from OUTILS.donnees import POTIONS_SOIN, POTIONS_BOOST
from interface import gray

def potion_soin(gameState: dict, potion: str) -> None:

    #Boit une potion de soin : rend des points de vie (sans depasser vie_max)
    gameState["Potion"]=gameState["Potion"].remove(potion)

    gameState["Vie"] = min(gameState["Vie"] + POTIONS_SOIN[potion], gameState["Vie max"])

    print(gray(f"Vous buvez {potion}. Vie : {gameState['vie']}/{gameState['Vie max']}."))


def potion_boost(gameState: dict, potion: str) -> None:
    
    #Boit une potion de boost : + de degats pour UN combat (le combat remet bonus_degats à 0).
    gameState["Potion"]=gameState["Potion"].remove(potion)
    gameState["Bonus de dégâts"] += POTIONS_BOOST[potion]
    print(gray(f"Vous buvez {potion}. Bonus de dégâts: +{POTIONS_BOOST[potion]}% = {gameState["Bonus de dégâts"]}"))
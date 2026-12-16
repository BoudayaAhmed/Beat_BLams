from OUTILS.interface import *
from OUTILS.donnees import *
from OUTILS.carte import affichage_carte


def page14(gameState: dict) -> int:
    res: int = -2

    lieu=affichage_carte(gameState,Lymoris)
    if lieu == 5:
        res=17 #forge
    if lieu == 6:
        res=16 #taverne
    if lieu == 9:
        res=15 #plage
    if lieu == 10:
        res=18 #Port
    if lieu == 4:
        res=14 #Etales, pas encore de scene
    if lieu==3:
        res=19 #apothicaire
    return res
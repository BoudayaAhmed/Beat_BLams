
from OUTILS.interface import *
from OUTILS.donnees import *
from OUTILS.carte import affichage_carte


def page20(gameState: dict) -> int:
    res: int = -2
    lieu=affichage_carte(gameState,Artéris)
    if lieu == 5:
        res=21 #forge
    if lieu == 6:
        res=16 #taverne
    if lieu == 9:
        res=15 #plage
    if lieu == 10:
        res=18 #Port
    if lieu==3:
        res=19 #apothicaire
    return res
    
    res=20
    return res
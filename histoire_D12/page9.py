from OUTILS.interface import *
from OUTILS.donnees import *
from OUTILS.carte import affichage_carte

def page9(gameState: dict) -> int:
    res: int = -2
    dialogue(gameState,"Vous vous trouvez devant les imposantes portes du grand château, gardées par des soldats en armure. Pour le moment, il n'y a rien à faire ici.",narrateur)
    res = 4
    return res
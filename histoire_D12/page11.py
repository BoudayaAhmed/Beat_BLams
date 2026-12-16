from OUTILS.interface import *
from OUTILS.donnees import *
from OUTILS.carte import affichage_carte

def page11(gameState: dict) -> int:
    res: int = -2
    dialogue(gameState,"Dès que vous franchissez la porte de la taverne, le brouhaha s'éteint brusquement sous les regards méfiants. Vous prenez place au comptoir, mais le barman vous interpelle sèchement, intrigué par votre visage inconnu. À peine avez-vous décliné votre identité que des ricanements fusent : pour les habitués, vous n'êtes qu'un énième « Héros » destiné à mourir comme tous ceux de la décennie précédente. Face à l'hostilité grandissante de la salle qui vous fait comprendre que vous n'êtes pas le bienvenu, vous préférez tourner les talons et quitter les lieux.",narrateur)   
    res = 4
    return res
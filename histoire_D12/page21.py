from OUTILS.interface import *
from OUTILS.donnees import *
from OUTILS.carte import affichage_carte


def page21(gameState: dict) -> int:
    dialogue(gameState,"En entrant dans l'atelier de forge du village, vous retrouvez Brok et Sindri qui inspectent d'un air perplexe les outils alchimiques et les appareils de mesure laissés par les savants.",narrateur)
    reponse:int=0
    while reponse!=4:
        reponse=choix()


    
    
    res=20
    return res
from OUTILS.interface import *
from OUTILS.donnees import *
from OUTILS.carte import affichage_carte

def page4(gameState: dict) -> int:
    res: int = -2
    if gameState["Tuto déplacement"] == False:
        gameState["Position"]=valeur_Velmois["Chateau"]
        gameState["Lieu"]="Chateau"
        dialogue(gameState,"Remarque : : Vous vous trouvez dans votre première ville. En l'explorant, vous pourrez découvrir des quêtes qui amélioreront votre équipement et étendront votre renommée de héros à travers tout le pays. N'oubliez pas que vous avez une mission à accomplir au plus vite : ainsi, dès que vous quittez une ville, "+red("tout ")+red("retour en arrière devient impossible."),remarque)
        dialogue(gameState,"Après ce texte, la carte de la ville s'affichera pour la première fois. Pour vous déplacer, il vous suffit d'inscrire les coordonnées du lieu où vous souhaitez vous rendre : tapez d'abord la ligne, puis la colonne correspondant à votre destination.",remarque)
        gameState["Tuto déplacement"] =True
    lieu=affichage_carte(gameState,Velmoris)
    if lieu == 1:
        res=9
    if lieu == 2:
        res=10
    if lieu == 3:
        res=7
    if lieu == 4:
        res=5
    if lieu == 5:
        res=6
    if lieu == 6:
        res=11
    if lieu == 7:
        res=8
    if lieu == 8:
        res=12
            
    return res

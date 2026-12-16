from OUTILS.interface import *
from OUTILS.donnees import *
from OUTILS.carte import affichage_carte

def page8(gameState: dict) -> int:
    res: int = -2
    if gameState["Tuto receleur"] == True:
        dialogue(gameState,"En retournant à ces coordonnées pour tenter de retrouver le receleur, vous découvrez une nouvelle fois une ruelle déserte et silencieuse.",narrateur,)
        
    if gameState["Tuto receleur"] == False:
        dialogue(gameState,"Vous vous engagez prudemment dans la ruelle sombre et étroite, l'endroit exact où, d'après les rumeurs qui circulent en ville, un receleur tiendrait ses affaires à l'abri des regards.",narrateur,)
        dialogue(gameState,"Mais une fois sur place, vous ne trouvez que le silence. La ruelle est complètement déserte, pas l'ombre d'un marchand clandestin.",narrateur,)       
        dialogue(gameState,"Vous réalisez alors que le bouche-à-oreille des places publiques n'est pas toujours fiable.",narrateur,)
        gameState["Tuto receleur"] = True

    res = 4
    return res
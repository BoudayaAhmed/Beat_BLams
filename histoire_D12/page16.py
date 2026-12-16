from OUTILS.interface import *
from OUTILS.donnees import *
from OUTILS.carte import affichage_carte


def page16(gameState: dict) -> int:
    res: int = 14
    if gameState["Taverne Lymoris"]==False:    
        dialogue(gameState,"La taverne est calme, presque silencieuse. Vous vous approchez du comptoir pour commander un verre et interrogez le barman sur la situation de la ville.", narrateur)
        dialogue(gameState,"C'est une catastrophe, surtout pour les cités situées de l'autre côté du lac. Depuis que ce monstre bloque les traversées, plus aucun ravitaillement ne passe : ils sont complètement coupés du monde. Et ne comptez pas sur l'armée pour nous en débarrasser… Tous nos gardes ont été envoyés surveiller les frontières, personne ne viendra tuer cette bête.",normal,magenta("Barman"))
        dialogue(gameState,"Dire que chaque année, à cette période, "+orange("on assiste depuis la rive au plus beau lever de soleil de toute la région")+". Mais cette année, la plage est défigurée par toutes ces épaves échouées. Il faudrait nettoyer ce cimetière de bois avant l'aube fatidique, mais il n'y a plus que des anciens en ville, personne n'a la force de déblayer tout ça ",normal)

        reponse:int=choix(gameState,["Merci pour l’information. Tenez ça en plus pour vous aider à finir le mois","Merci pour ces renseignements, le verre était excellent"],gray("Reponse :"))
        if reponse==1:
            if gameState["Or"] >= 500:
                dialogue(gameState,"Par tous les dieux… Vous avez un cœur en or, voyageur ! Avec ça, j'ai de quoi tenir jusqu'au mois prochain sans craindre le pire",normal,magenta("Barman"))
                gameState["Renommée"]+=10
                gameState["Or"]-=500
            else:
                dialogue(gameState,"Vous n'avez pas assez de pièces pour lui faire ce don.",normal)
        else:
            dialogue(gameState,"Le barman esquisse un léger sourire fatigué en rangeant votre chope vide sous le comptoir.", narrateur)           
            dialogue(gameState,"Ça fait chaud au cœur d'entendre ça par les temps qui courent… C'est l'une des dernières bonnes cuvées de ma cave. Restez sur vos gardes si vous approchez des quais, voyageur.",normal,magenta("Barman"))
   
        gameState["Plage"]=True
        gameState["Taverne Lymoris"]=True
        res=14
    return res
from OUTILS.interface import *
from OUTILS.donnees import *
from OUTILS.carte import affichage_carte


def page15(gameState: dict) -> int:
    res: int = -2
    if gameState["Plage"]==False:
        dialogue(gameState,"En vous approchant de la plage, vous découvrez un sinistre cimetière de bateaux : des dizaines d'épaves éventrées et de planches brisées jonchent le rivage. Nul doute que ce carnage est l'œuvre de la créature dont vous a parlé le vieil homme.",narrateur)
    elif gameState["Plage"]==True:
        reponse:int=choix(gameState,["Oui","Non"],"Voulez vous nettoyer la plage ?")
        if reponse==2:
            gameState["Plage nettoyé"]=False
        else:
            dialogue(gameState,"Vous retroussez vos manches et vous mettez aussitôt à l'ouvrage sous la lumière pâle de la fin de nuit. Pendant de longues heures, vous soulevez les lourdes poutres gorgées d'eau, dégagez les coques éventrées enfoncées dans le sable et rassemblez les débris de bois flotté à l'écart du rivage. L'effort est harassant et vos muscles tirent, mais peu à peu, le cimetière d'épaves laisse place à une étendue de sable vierge et lisse, prête à accueillir les premières lueurs de l'aube",narrateur)
            dialogue(gameState,"Alors que vous achevez d'évacuer les derniers débris, les habitants de Lymoris sortent peu à peu de leurs maisons et descendent en silence vers le rivage. Leurs visages fatigués s'illuminent en découvrant la plage de nouveau vierge.",narrateur)
            dialogue(gameState,"Une vieille femme au dos légèrement voûté s'approche de vous en s'appuyant sur sa canne, les yeux brillants d'émotion face aux reflets dorés du lac, et pose une main douce sur votre bras :",narrateur)
            dialogue(gameState,"Ça fait des mois que nous n'avions pas vu notre rivage aussi beau, mon enfant. Vous nous avez rendu bien plus qu'une simple plage ce matin : vous nous avez redonné un peu d'espoir. Que les dieux vous protègent sur votre route, et merci du fond du cœur.",normal,magenta("Vieille femme"))

            gameState["renommée"]+=20
            gameState["Plage"]=None
    else:
        dialogue(gameState,"En retournant sur la plage de Lymoris, un spectacle magnifique s'offre à vous : vous revoyez l'étendue de sable totalement nettoyée et débarrassée des épaves, dévoilant un paysage à couper le souffle où l'horizon se reflète paisiblement sur les eaux du lac, mais une évidence s'impose pourtant à vous : il faut désormais abattre ce maudit Léviathan tapis dans les profondeurs pour libérer définitivement ces flots et rendre à l'eau toute sa pureté et sa beauté.",narrateur)


    res=14
    return res
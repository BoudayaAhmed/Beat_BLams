from OUTILS.interface import *
from OUTILS.donnees import *
from OUTILS.carte import affichage_carte


def page108(gameState: dict) -> int:
    res: int = -2
    if  gameState["Port"]==False:
        dialogue(gameState,"Tu n'es toujours pas prêt ? Retourne donc en ville pour t'équiper. On va pas aller bien loin avec ton épée",normal,magenta("Vieil homme"))
        res=14
    if  gameState["Port"]==True:
        dialogue(gameState,"Vous rejoignez le vieux marin sur la jetée de Lymoris, là où son bateau de pêche renforcé tangue doucement contre les pilotis. En voyant l'éclat neuf de la Lame du Serment à votre ceinture, le vieil homme écarquille les yeux.",narrateur)
        dialogue(gameState,"Par les flots… Regarde-moi cette lame. On dirait bien que tu n'as pas chômé pendant ton absence, gamin. Cette fois, tu as de quoi entailler sa carapace.",normal,magenta("Vieux passeur"))
        dialogue(gameState,"J'ai préparé les appâts et vérifié la coque. Dès qu'on atteindra le milieu du lac, la bête sentira notre présence et remontera des profondeurs. Tâche de garder ton équilibre sur le pont… Une fois au large, il n'y aura plus de retour en arrière. En route ! »",normal)
        
        dialogue(gameState,"La barque quitte l'abri du port et s'enfonce dans la brume épaisse qui recouvre le lac de Lymoris. Autour de vous, le silence devient pesant, seulement troublé par le clapotis régulier de l'eau contre la coque.",narrateur)
        dialogue(gameState,"Soudain, le bateau subit une violente secousse. L'eau sombre se met à bouillonner tout autour de l'embarcation, et une ombre colossale glisse juste sous la surface avant de jaillir sur le pont.",narrateur)
        dialogue(gameState,red("Le Léviathan des Brumes")+" se dresse devant vous, poussant un rugissement guttural qui fait vibrer le bois sous vos pieds. Vous dégainez la Lame du Serment : "+red("l'affrontement commence."),narrateur)
        #combat

        dial
        res=20
    return res
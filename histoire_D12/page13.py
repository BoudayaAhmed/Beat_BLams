from OUTILS.interface import *
from OUTILS.donnees import *
from OUTILS.carte import affichage_carte


def page13(gameState: dict) -> int:
    res: int = -2
    gameState["Ville"]="Lymoris"
    dialogue(gameState,"Vous atteignez Lymoris, une cité bâtie sur pilotis et entourée de pontons de bois, bordant un immense lac aux eaux profondes et brumeuses. Pour poursuivre votre route vers le cœur des Terres Désolées sans perdre plusieurs jours à contourner les marécages, la traversée du lac est de loin le chemin le plus rapide. Vous vous rendez ainsi au port de la ville",narrateur)
    dialogue(gameState,"En approchant du port, vous constatez que les quais sont déserts : pas la moindre barque ni le moindre navire à l'horizon.",narrateur)
    dialogue(gameState,"Au bout de la jetée principale, un vieux marin scrute l'horizon d'un air abattu. En voyant votre équipement, il soupire .",narrateur)

    dialogue(gameState,"Si vous cherchez une traversée, passez votre chemin. Aucun bateau ne prend le large en ce moment. ",normal,magenta("Vieil homme"))
    dialogue(gameState,"Une créature tapie dans les profondeurs arrive à monter dans chaques embarcations qui s'éloigne de la rive pour dévorer ses passagers. Tant qu'elle rôdera dans le lac, personne n'osera mettre une barque à l'eau. ",normal)
    reponse:int=choix(gameState,["Je peux essayer de la battre ?","Y’a pas d’autre solution ?"])
    if reponse==1:
        dialogue(gameState,"La battre ? T'as pas froid aux yeux, gamin… Cette bête a déjà envoyé par le fond nos meilleurs gaillards. Mais si t'as vraiment l'intention de l'attirer hors de l'eau pour lui régler son compte, je veux bien te servir d'appât avec mon propre bateau. Par contre, pas question de partir les mains vides : va d'abord t'équiper en ville, et reviens me voir quand tu seras prêt à risquer ta peau.",normal,magenta("Vieil homme"))
    
    elif reponse==2:
        dialogue(gameState,"La seule autre route consiste à contourner tout le lac par les marais, mais ça te prendra des jours entiers au milieu des bêtes sauvages et des sables mouvants. Non, la voie la plus rapide reste l'eau… mais tant que ce monstre rôdera au large, personne n'osera larguer les amarres. À moins que quelqu'un d'assez fou ose lui tendre un piège sur le pont.",normal,magenta("Vieil homme"))
        dialogue(gameState,"C'est quoi comme créature ? Car si je peux l'attirer jusqu'ici, y a moyen que je la batte.",heros)
        dialogue(gameState,red("Un Léviathan des Brumes")+", une monstruosité couverte d'écailles aussi dures que l'acier, avec des griffes capables de broyer une coque. Mais oublie l'idée de le ramener jusqu'au port, il ne quitte jamais les eaux profondes du centre du lac. Le seul moyen de l'avoir, c'est d'y aller avec mon bateau pour servir d'appât, le laisser monter sur le pont et lui tendre un piège. Mais je ne largue pas les amarres tant que tu n'es pas prêt, va t'équiper en ville et reviens me voir quand tu seras armé pour un combat à mort.",normal,magenta("Vieil homme"))
    dialogue(gameState,"Vous allez ainsi découvrir la ville en quête de l'amélioration de votre équipement.")
    res=14
    return res
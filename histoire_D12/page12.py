from OUTILS.interface import *
from OUTILS.donnees import *
from OUTILS.carte import affichage_carte

def page12(gameState: dict) -> int:
    res: int = -2
    if gameState["Tuto apothicaire"]==False or gameState["Tuto forgeron"]==False:
        dialogue(gameState,"Alors que vous approchez des imposantes portes de la cité, deux gardes vous barrent le passage. L'un d'eux vous adresse un salut bref mais ferme",narrateur)
        dialogue(gameState,"Désolé, vous ne pouvez pas encore sortir. Les ordres de la Reine ont été très clairs : vous devez impérativement achever vos préparatifs en ville avant d'entamer votre voyage.",normal,magenta("Un garde"))

        res=4   
    else:
        dialogue(gameState,"Vous approchez des imposantes portes de la cité, où deux gardes en armure montent la garde devant l'accès menant aux Terres Désolées.",narrateur)
        dialogue(gameState,"Je remarque que vous portez le bracelet des frères Huldra, et Madame Kamao nous a également fait savoir que vous étiez passé chez elle. Conformément aux ordres de la Reine, vous êtes désormais prêt : nous pouvons vous laisser entamer votre voyage. Bonne chance, Héros, et nous vous souhaitons un bon périple ainsi qu'un retour triomphant !",normal,magenta("Un garde"))
        dialogue(gameState,"Vous franchissez ainsi les grandes portes de la capitale et entamez votre marche vers l'horizon, laissant derrière vous les remparts de la cité et tout l'espoir que ses habitants placent en vous.",narrateur)
        res=13
    return res
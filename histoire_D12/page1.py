from OUTILS.interface import *
from OUTILS.donnees import *

def page1(gameState: dict) -> int:
    res: int = -2
    admin=input()
    if admin=="2":
        gameState["Or"]=500
        gameState["Potion"]={}
        gameState["Tuto déplacement"] =True
        gameState["Quête caserne"] = True
        gameState["animation"] = False
        gameState["Tuto apothicaire"] = True
        gameState["Tuto forgeron"] = True

        res=14
    else:
        dialogue (gameState,"Il y a 50 ans",narrateur)
        dialogue(gameState, "Ça y'est Gaster, on y est enfin. Après tout ce voyage on peut enfin découvrir les richesses de la "+green("cité d'or"),royal)
        reponse = choix(gameState, ["Oui, on pourra enfin se reposer juste après","Soyons prudent, c'est là que la mission commence"],gray("Réponse :"))
        if reponse == 1:
                dialogue(gameState, "Aller, il manque plus que cette porte. Je sens qu'elle nous cache un grand secret",royal)
        if reponse == 2:
                dialogue(gameState, "Oui c'est vrai. Il nous reste plus que cette porte, ouvrons là de suite.",royal)

        dialogue(gameState, "En poussant la porte, vous découvrez une salle immense, baignée par la lueur argentée de la lune. Au centre de cette pénombre "+ red("un squelette ")+"à l'armure rouillée et incomplète se dresse, immobile, semblant vous attendre depuis des siècles. Vous resserrez votre prise sur votre arme, prêt au combat.",narrateur)
        reponse = choix(gameState, ["Laisse le moi, je vais me le faire","Je suppose que je peux te le laisser"],gray("Réponse :"))
        if reponse == 1:
                dialogue(gameState, "Non reste derrière, ça fait longtemps que je ne me suis pas battu",royal)
        if reponse == 2:
                dialogue(gameState, "Avec plaisir mon cher Gaster.",royal)

        dialogue(gameState, "L'affrontement fut aussi bref que brutal : un unique coup d'épée, précis et puissant. Le squelette s'effondra au sol, réduit à un simple tas de poussière et d'os inertes. Du coin de l'œil, vous crûtes distinguer" +magenta(" une étrange lueur s'échapper brièvement de sa dépouille")+", mais le phénomène fut si fugace que vous préférez ignorer ce détail, mettant cela sur le compte d'un simple reflet de la lune.",narrateur)
        dialogue(gameState, "Finalement la"+green(" cité d'or ")+"ne cachait pas grand chose. Tout ce chemin parcouru pour qu'à la finn eks...oi. Une PerTe de Tazmps...",royal) 
        choix(gameState, ["Euhh ça va ?","On a bien perdu notre temps"],gray("Réponse :"))
        dialogue(gameState, "Soudain, un bruit de pas traînants attire votre attention. Votre compagnon s'avance lentement vers vous, la démarche raide et le regard totalement vide, comme"+ yellow(" vidé de toute conscience. ")+"La main crispée sur la garde de son épée, il lève lentement sa lame dans votre direction, prêt à vous attaquer. L'espace d'un simple battement de cils, la salle baignée de lune et la menace de votre compagnon s'évanouissent dans le néant. Lorsque vos paupières se rouvrent, le froid de la pierre a laissé place à l'odeur humide de l'humus : vous vous tenez au cœur d'"+green("une forêt ")+"dense et silencieuse, sans le moindre souvenir de la façon dont vous avez pu atterrir ici.",narrateur)

        res=2
    return res
from OUTILS.interface import *
from OUTILS.donnees import *
from OUTILS.carte import affichage_carte
from OUTILS.boutique import acheter


def page17(gameState: dict) -> int:
    res: int = -2
    if gameState["Forge Lymoris"]==False:
            
            dialogue(gameState,"En poussant la porte de la forge de Lymoris, vous restez figé : Brok et Sindri sont déjà là, tranquillement installés derrière l'enclume et le foyer allumé, alors que vous les aviez laissés derrière vous à Velmoris. ", narrateur)
            dialogue(gameState,"Mais c’est quoi cette tête ?  Vous êtes surpris qu’on soit ici ? C'est grâce à ce bracelet. Il nous permet de nous déplacer instantanément d'une forge à l'autre pour vous suivre et vous prêter main-forte durant votre quête. Pratique, non ?",marchand,green("Sindri"))
            dialogue(gameState,"C'est de la magie naine, cherche pas à comprendre. Tant qu'il y a une enclume dans le coin et du boulot pour nous, on débarque.",marchand,green("Brok"))
            dialogue(gameState,"En passant par le port tout à l'heure, on a discuté avec le vieux passeur. Il nous a tout raconté au sujet de ce Léviathan qui bloque les traversées. Si vous comptez l'affronter sur son propre terrain, votre épée actuelle ne suffira pas à percer ses écailles… Il nous faudrait un alliage d'une pureté exceptionnelle pour renforcer le tranchant.",marchand,green("Sindri"))
            dialogue(gameState,"Justement, d'après les registres de la ville, un navire transportant une cargaison d'"+yellow("Acier Abyssal")+" a fait naufrage il y a plusieurs années dans une grotte côtière, pas très loin d'ici. Personne n'a jamais osé aller vérifier dans quel état se trouve le chargement, mais si le métal est intact, ce sera parfait. ",marchand)
            dialogue(gameState,"Ouais, à ce qu'il paraît, c'est exactement à ces coordonnées: . Bouge-toi d'aller fouiller le coin, qu'on puisse retravailler ta lame comme il faut.",marchand,green("Brok"))

            affichage_carte(gameState,Lymoris,False)
            print(green("╔")+green("═")*79+green("╗"),"\n"+
                    green("║")+ " Où voulez vous aller ?"+" "*56+green("║"),
                    "\n"+green("╚")+green("═")*79+green("╝"),)
            lieu: str = ""
            while lieu != "EB":
                lieu: str = input("Coordonnées de votre destination : ")
                if lieu!= "EB":
                    print(gray("Vos coordonnées sont invalides dans le context de la mission, saisissez les bonnes"))
            
            dialogue(gameState,"En pénétrant dans la grotte côtière, vous comprenez aussitôt pourquoi personne n'a jamais récupéré la cargaison : l'endroit grouille d'une nuée de petits monstres marins, "+red("des Écailleurs")+" qui ont fait de l'épave leur nid. Ils ne sont pas très puissants individuellement, mais leur nombre vous oblige à rester mobile et à enchaîner vos coups pour nettoyer la zone.", narrateur)
            
            #genre 3 combat
            
            dialogue(gameState,"Une fois le calme revenu dans la caverne, vous inspectez les restes pourris du navire. Au fond de la grotte, le sable humide a presque entièrement englouti la cale, mais vous apercevez le sommet d'une lourde caisse renforcée qui dépasse encore du sol. Vous vous mettez à creuser à pleines mains et à l'aide de votre lame pour dégager le sable, finissant par extraire intacte la cargaison.", narrateur)
            dialogue(gameState,"Et voilà le travail ! Là, t'as un tranchant capable de fendre la carapace de n'importe quelle bestiole de ce lac.",marchand,green("Brok"))
            dialogue(gameState," Elle est parfaitement équilibrée désormais. Faites-en bon usage… et essayez de la garder propre, par pitié ! ",marchand)
            print(gray("Vous obtenez La Lame du Serment améliorée "))
            gameState["Armes corps à corps"]="Lame du Serment améliorée"
            gameState["Port"]=True
            gameState["Forge Lymoris"]=True
    else:
        acheter(gameState, "forgeron")
    res=14
    return res
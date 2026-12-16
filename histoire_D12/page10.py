from OUTILS.interface import *
from OUTILS.donnees import *
from OUTILS.carte import affichage_carte

def page10(gameState: dict) -> int:
    res: int = -2
    if gameState["Quête caserne"] == True:
        if "Dorin" in gameState["Recrue"]:
            dialogue(gameState,"En retournant à la caserne pour saluer une dernière fois le commandant, Dorin en profite pour serrer la main de ses frères d'armes et faire ses adieux à la garnison, prêt à quitter la cité à vos côtés. Il est temps de partir.", narrateur)
        elif "Kaelen" in gameState["Recrue"]:
            dialogue(gameState,"En retournant à la caserne pour saluer une dernière fois le commandant, Kaelen en profite pour serrer la main de ses frères d'armes et faire ses adieux à la garnison, prêt à quitter la cité à vos côtés. Il est temps de partir.", narrateur)
        else:
            dialogue(gameState,"En retournant à la caserne, Dorin et Kaelen vous barrent le passage, le regard déterminé, et vous supplient une dernière fois de les laisser vous accompagner dans votre quête pour venger leurs camarades tombés à la tour Sud.", narrateur)
            reponse = choix(gameState,["Dorin","Kaelen","Personne"],gray("Qui choisissez vous pour vous accompagner ?"))
            if reponse ==1:
                gameState["Recrue"].append("Dorin")
                dialogue(gameState,"Remarque : Nouvel allié recruté ! Vous avez désormais votre premier compagnon d'armes à vos côtés pour affronter les dangers à venir.",remarque)
                dialogue(gameState,"Grâce à votre statut de Héros, vous pouvez désormais rallier presque n'importe qui à votre cause au fil de votre voyage, selon "+yellow('votre Renommée')+", afin de former une équipe capable d'accomplir votre quête.",remarque)

            elif reponse ==2:
                gameState["Recrue"].append("Kaelen")
                dialogue(gameState,"Remarque : Nouvel allié recruté ! Vous avez désormais votre premier compagnon d'armes à vos côtés pour affronter les dangers à venir.",remarque)
                dialogue(gameState,"Grâce à votre statut de Héros, vous pouvez désormais rallier presque n'importe qui à votre cause au fil de votre voyage, selon "+yellow('votre Renommée')+", afin de former une équipe capable d'accomplir votre quête.",remarque)
            else:
                dialogue(gameState,"Remarque : Grâce à votre statut de Héros, vous pouvez désormais rallier presque n'importe qui à votre cause au fil de votre voyage, selon "+yellow('votre Renommée')+", afin de former une équipe capable d'accomplir votre quête. La prochaine fois, essayez d'être accompagné pour augmenter votre puissance.",remarque)
            
    if gameState["Quête caserne"] == False:
        dialogue(gameState,"En approchant du poste de commandement, vous surprenez le commandant en train de pester devant une table couverte de cartes militaires", narrateur)
        dialogue(gameState,"Toujours aucune nouvelle de la tour Sud ! J'ai un besoin urgent de cet équipement d'entraînement pour mes hommes, et pas un seul messager n'est revenu ! ",normal,magenta("Commandant"))
        dialogue(gameState,"En vous apercevant, il se reprend et vous interpelle",narrateur)
        dialogue(gameState,"Héros, tu tombes à point nommé. Mes effectifs sont mobilisés aux remparts. Peut-tu d'aller vérifier ce qui se passe à la tour Sud avec l'une de mes recrues ? Tu peux prendre soit "+cyan("Kaelen")+", un archer ou "+cyan("Dorin")+", un chevalier-bouclier.",normal,magenta("Commandant"))
        dialogue(gameState,"La tour sur ce situe dans la murail à côté "+yellow("des coordonnées : EB"),normal)
        reponse:int=choix(gameState,["Kaelen","Dorin"],gray("Qui choisissez vous ?"))
        if reponse ==1:
            nom:str="Kaelen"
        if reponse ==2:
            nom:str="Dorin"
        affichage_carte(gameState,Velmoris,False)
        print(green("╔")+green("═")*79+green("╗"),"\n"+
                green("║")+ " Où voulez vous aller ?"+" "*56+green("║"),
                "\n"+green("╚")+green("═")*79+green("╝"),)
        lieu:str="jsp"
       
        while lieu!= "EB":
            lieu: str = input("Coordonnées de votre destination : ")
            if lieu!= "EB":
                print(gray("Vos coordonnées sont invalides dans le context de la mission, saisissez les bonnes"))
        dialogue(gameState,"Accompagné, vous traversez la capitale jusqu'à la tour Sud. Arrivés devant la lourde porte d'entrée, vous frappez à plusieurs reprises, mais seul un silence pesant vous répond. Échangeant un regard entendu avec votre compagnon, vous décidez de forcer le passage et grimpez l'escalier.", narrateur)
        dialogue(gameState,"À l'étage supérieur, vous tombez sur une scène glaçante :"+red(" un homme en noir")+" est en train d'engouffrer des caisses entières d'armes et d'armures dans un sac sans fond aux reflets magiques. En vous entendant surgir, il se fige, puis esquisse un sourire amusé.", narrateur)
        dialogue(gameState,"Tiens donc... le fameux Héros en personne. Quel honneur. Nous faisons partie de ceux qui comptent libérer ce pays d'un lourd fardeau, mais ce n'est pas encore l'heure de notre affrontement. Nous nous reverrons très bient",ennemi,red("L'homme en noir"))
        dialogue(gameState,"Avant même que vous puissiez dégainer, sa silhouette se dissout dans une volute de fumée sombre, révélant derrière lui"+red(" les corps sans vie de cinq gardes-frontières."), narrateur)
        dialogue(gameState,"Alerté par le vacarme, le commandant arrive peu après avec une escouade pour sécuriser les lieux et ouvrir une enquête. Le visage grave, il vous confie la vérité :", narrateur)
        dialogue(gameState,"C'est l'œuvre d'une organisation criminelle tapie dans "+green("les bas-fonds")+". Ce n'est pas la première fois qu'ils pillent nos réserves : ces fous cherchent un moyen de contrôler le démon plutôt que de l'abattre.",normal,magenta("Commandant"))
        dialogue(gameState,"À vos côtés, la recrue serre les poings devant les dépouilles de ses camarades, le regard brûlant de détermination :", narrateur)
        dialogue(gameState,"Je ne peux pas rester les bras croisés après ce qu'ils ont fait. Laisse-moi t'accompagner dans ton voyage, Héros ! Je veux venger mes compagnons et réduire leurs plans à néant. ",normal,magenta(nom))

        reponse:int=choix(gameState,["Vous acceptez","Vous refusez"])
        if reponse==1:
            gameState["Recrue"].append(nom)
            dialogue(gameState,"Merci infiniment, Héros, pour votre confiance. Je ne vous décevrai pas !",normal,magenta(nom))
            dialogue(gameState,"Remarque : Nouvel allié recruté ! Vous avez désormais votre premier compagnon d'armes à vos côtés pour affronter les dangers à venir.",remarque)
            dialogue(gameState,"Grâce à votre statut de Héros, vous pouvez désormais rallier presque n'importe qui à votre cause au fil de votre voyage, selon "+yellow('votre Renommée')+", afin de former une équipe capable d'accomplir votre quête.",remarque)

        if reponse==2:
               dialogue(gameState,"Merci quand même, il est vrai que je dois toujours m'entrainer pour arriver à votre niveau. Que la fortune vous accompagne, Héros",normal,magenta(nom))
         
    gameState["Quête caserne"] = True
    # quête avec le forgeron
   
    res = 4
    return res




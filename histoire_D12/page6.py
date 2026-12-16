from OUTILS.interface import *
from OUTILS.donnees import *
from OUTILS.carte import affichage_carte

def page6(gameState: dict) -> int:
    res: int = -2
    if gameState["Tuto forgeron"] == True:
        dialogue(gameState,"Vous revenez sur vos pas chez les frères Huldra. À peine vous franchissez le seuil de la forge que les deux nains interrompent leur travail pour vous foudroyer du regard.", narrateur)
        dialogue(gameState,"Vous reculez aussitôt vers la rue, refermant la porte derrière vous pour les laisser dans leur ouvrage.", narrateur)


    if gameState["Tuto forgeron"] == False:
        dialogue(gameState,"À mesure que vous approchez de la forge, un vacarme grandissant couvre peu à peu les bruits de la rue. Une imposante charrette de transport bloque complètement l'allée marchande. Au milieu de la foule attroupée et sous le regard impuissant de quelques gardes qui n'osent pas s'interposer de peur de froisser les guildes," + orange("deux jumeaux nains se hurlent dessus en se disputant une lourde caisse scellée d'acier-brun"), narrateur)
        
        dialogue(gameState,"Lâche cette caisse, "+cyan("Sindri")+ " ! Cette cargaison du nord est réquisitionnée pour mes forges ! Les troupes massées aux frontières attendent leurs lames pour la fin de la semaine. La guerre approche, ce n'est pas le moment de jouer avec du métal précieux !",marchand,green("?"))
        dialogue(gameState,'''"Jouer" ? Tu m'insultes,'''+ cyan("Brok") +''' ! Cet acier-brun est le seul alliage assez léger et résistant pour mes nouvelles armures renforcées. À quoi bon forger des épées si nos soldats se font massacrer dès la première charge faute de protections.''',marchand,green("Sindri"))
        dialogue(gameState,"Tes armures demanderont des mois de travail ! Quand l'ennemi franchira la frontière, ce sont mes lames qui tiendront la ligne !",marchand,green("Brok"))
        dialogue(gameState,"Voyant la foule s'impatienter et la rue rester bloquée, vous interposez entre les deux frères en posant une main ferme sur le couvercle de la caisse.",narrateur)

        reponse:int=choix(gameState,["Vous jouez sur leur fraternité pour les calmer","Vous jouez sur l’enjeu de la guerre","Vous les aidez à avoir plus de ressource"],gray("Réponse :"))
        
        if reponse == 1:
            dialogue(gameState,"À vous entendre, on croirait que vous travaillez pour deux armées ennemies. Vous portez le même sang et vous voulez tous les deux sauver les mêmes hommes. Vous êtes les deux faces d'un même bouclier, l’une qui charge et l’autre qui protège.",heros)
            dialogue(gameState,"Pff... N'empêche que c'est toujours lui qui veut tout accaparer depuis qu'on est gosses.",marchand,green("Brok"))
            dialogue(gameState," Parce que tu casses toujours tout ce que tu touches, vieux brute. Allez, aide-moi à porter ça avant que les gardes ne retrouvent leur courage. On fera moitié-moitié. D’ailleurs suis-nous Héros,, "+yellow("la reine") +"nous a demandé de t'épauler pour ta quête",marchand,green("Sindri"))
            dialogue(gameState,"Vous suivez le des deux frères dans la chaleur étouffante de la forge. Sans un mot, Brok s'approche et saisit un lourd bracelet de métal sombre finement ciselé.",narrateur)

        if reponse == 2:
            dialogue(gameState,"Assez ! À la frontière, une épée médiocre condamne le soldat au premier duel, et une mauvaise armure le condamne dès la première flèche. Avec cet acier-brun, forgez l'équipement complet d'une seule unité d'élite : des lames qui brisent les boucliers et des armures qui encaissent le choc.",heros)
            dialogue(gameState,"Eh toi, parle mieux aux frères Huldra. N'empêche il a raison, Sindri. Si mes lames ouvrent la brèche et que tes armures la tiennent, l'ennemi ne passera pas.",marchand,green("Brok"))
            dialogue(gameState," Pour une fois, nous sommes d'accord. Rentrons ça à l'atelier, nous avons du travail. Toi aussi Héros, "+yellow("la reine") +"nous a demandé de t'épauler pour ta quête",marchand,green("Sindri"))
            dialogue(gameState,"Vous suivez le des deux frères dans la chaleur étouffante de la forge. Sans un mot, Brok s'approche et saisit un lourd bracelet de métal sombre finement ciselé.",narrateur)

        if reponse == 3:
            dialogue(gameState,"Inutile de vous déchirer pour une seule caisse. Laissez celle-ci à Brok pour ses lames. "+orange("Je me charge de traverser la ville jusqu'aux entrepôts pour récupérer ")+orange("un second chargement")+" d'acier-brun pour Sindri.",heros)
            dialogue(gameState,"Un autre chargement ? Connais-tu au moins où se situent les entrepôts de la ville ? Malgré ton statut de héros, tu pourras rien prendre sans autorisation.",marchand,green("Brok"))
            dialogue(gameState,"Si tu tiens à être livreur, tiens donc ce parchemin. Il te donne l’autorisation de prendre une cargaison en mon nom. "+yellow("Les coordonnées de l’entrepôt sont: EB")+"  Ramène-moi ça avant ce soir.",marchand,green("Sindri"))
            affichage_carte(gameState,Velmoris,False)
            print(green("╔")+green("═")*79+green("╗"),"\n"+
                    green("║")+ " Où voulez vous aller ?"+" "*56+green("║"),
                    "\n"+green("╚")+green("═")*79+green("╝"),)
            lieu:str="jsp"
            while lieu!= "EB":
                lieu: str = input("Coordonnées de votre destination : ")
                if lieu!= "EB":
                    print(gray("Vos coordonnées sont invalides dans le context de la mission, saisissez les bonnes"))
            dialogue(gameState,"Vous arrivez devant l'entrepôt de la porte Nord, gardé par les gardes. Le parchemin de Sindri suffit à vous ouvrir le passage. À l'intérieur, entre les piles de marchandises, vous repérez rapidement la caisse des deux frères. Vous chargez le lourd coffret d'acier-brun sur votre épaule et reprenez aussitôt le chemin de la forge.",narrateur)
            dialogue(gameState,"Par la barbe de nos ancêtres, tu as réussi ! L'acier est pur, de première qualité !",marchand,green("Sindri"))
            dialogue(gameState,"Bien joué, gamin. D'ailleurs, la reine nous a demandé de t'aider pour ta quête. Alors approche-toi un peu.",marchand,green("Brok"))
            dialogue(gameState,"Lorsque vous vous approchez de Brok, il se saisit d'un lourd bracelet de métal sombre finement ciselé.",narrateur)

       
        dialogue(gameState,"Garde ça au poignet.On ne peut pas t'accompagner, mais ce bracelet nous permettra de t'épauler, le moment venu.",marchand,green("Brok"))
        dialogue(gameState,"Ne pose pas trop de questions et file.",marchand,green("Sindri"))
        dialogue(gameState,"Hé, attends deux secondes, gamin ! J'allais presque oublier le principal. On n'a pas sué sang et eau sur cette enclume pour que t'ailles affronter le démon avec une lame ordinaire. Tiens, prends"+yellow_m( " la Lame du Serment")+", c'est l'épée forgée pour le Héros.",marchand,green("Brok"))
        dialogue(gameState," Elle a été trempée spécialement pour entailler les chairs démoniaques. Essayez juste de ne pas l'ébrécher dès le premier coup, s'il vous plaît. Maintenant tu peux partir...",marchand,green("Sindri"))
        
        gameState["Armes corps à corps"]="la Lame du Serment"
        
        dialogue(gameState,"Vous quittez précipitamment l'atelier sous la reconduite des deux frères Vous reprenez donc votre route à travers les rues animées.",narrateur)
        gameState["Tuto forgeron"] = True

    res = 4
    return res
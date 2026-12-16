from OUTILS.interface import *
from OUTILS.donnees import *
from OUTILS.carte import affichage_carte

def page2(gameState: dict) -> int:
    res: int = -2   
    gameState["Nom"]=""
    gameState["Nom de classe"]=""
    gameState["Bénediction"]=""
    gameState["Force"]=0
    gameState["Vie"]=0
    
    gameState["Armes corps à corps"]=""
    gameState["Armes à distance"]=""
    gameState["Boucliers"]=""
    gameState["Bonus de dégâts"]=0
    gameState["Potion"]={}
    gameState["Or"]=500
    gameState["Inventaire"]={}
    gameState["Recrue"]=[]
    gameState["Lieu"]="Chateau"
    gameState["Ville"]="Velmoris"
    
    dialogue(gameState, "Aujourd'hui")
    dialogue(gameState, """Peuple d'Arthéris, aspirants de tout le royaume. Bienvenue à l'Examen de Classe annuel du château de Velmoris. Vous venez des quatre coins du royaume pour passer cet examen. Comme chacun le sait, un démon d'une puissance abyssale sommeille au cœur de la Cité d'Or. Depuis des siècles, une barrière magique le maintient prisonnier. Mais nos mages sont formels : le sceau s'affaiblit. Dans quelques années, la barrière cédera, et la créature se déversera sur nos terres. C'est pourquoi, les territoires entourant la Cité sont désormais sous contrôle strict : toutes les entrées et les sorties sont surveillées, et seuls ceux qui auront réussis aujourd’hui seront autorisés à y pénétrer.""",royal,yellow("Reine"))
    dialogue(gameState, """L'épreuve se déroulera en deux temps : vous répondrez d'abord à une série de questions pour déterminer vos affinités, puis vous poserez la main sur l'Orbe d'Éveil afin d'évaluer votre niveau et de vous attribuer votre classe selon vos résultats. Approchez, et que l'examen commence.""",royal,yellow("Reine"))
    dialogue(gameState, gray("""Après l’annonce de la reine, vous vous dirigez vers les salles d'examen, l'esprit étonnamment serein malgré l'enjeu. Au bout du couloir silencieux, une examinatrice au regard attentif se tient près de l'entrée d’une salle, prête à vous accueillir."""),narrateur)
    dialogue(gameState, """Bonjour monsieur, puis-je connaître votre nom ?""",normal, magenta("Examinatrice"))
    
    nom_joueur:str=input ("Nom : ")
    while nom_joueur == "" or set(nom_joueur).issubset("abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZçéèàêëûüîïùÇÉÈÀÊËÛÜÎÏÙ")==False:
        print(gray("Attention, seul les lettres sont valide."))
        nom_joueur = input("Nom : ")

    dialogue(gameState, """Ohh, alors tenez le sujet de cette année et allez y répondre sur cette chaise monsieur """+nom_joueur+""". N’oubliez pas que vos réponses pourront avoir un grand impact sur votre vie. Répondez bien.""",normal, magenta("Examenatrice"))
    dialogue(gameState, """Vous vous asseyez et lisez attentivement le sujet qu’on vous a remis""",narrateur)
    #question 1
    choix(gameState,["Celui qui ouvre la marche et encaisse les coups en première ligne",
                     " Celui qui analyse la situation et couvre l'équipe à distance",
                     "Celui qui se charge de soigner les blessés",
                     "Celui qui joue le rôle de chef en prenant les décisions"],
                     "Quel rôle aimerais-tu prendre dans un groupe d'aventuriers ?")

    choix(gameState,["Les missions de chasse aux monstres forts et dangereux",
                     "Les missions d’exploration de ruines et de donjons anciens",
                     "Les missions de livraison de marchandise",
                     "Les missions de sauvetage"],
                     "Quel type de contrat affiché sur la place de la ville acceptes-tu en priorité ?")
 
    choix(gameState,["Une arme lourde et robuste","Un bâton runique","Des dagues courtes","Une épée polyvalente"],
          "Quelle arme ou quel équipement ne te quitte jamais des mains ?")

    choix(gameState,["De devenir plus fort et d’affronter de puissants adversaires",
                     "De faire fortune","De protéger et aider les plus faibles",
                     "D’inscrire mon nom dans les annales grâce à mes futurs accomplissements",
                     ],"Qu'est-ce qui te pousse à passer ce test ?")

    dialogue(gameState, "Je vois que vous avez fini. Laissez-moi donc vous emmenez "+yellow("à Orbe d'Éveil"),normal, magenta("Examinatrice"))
    dialogue(gameState, "Je vous préviens que la chose la plus importante selon l'orbe est le "+yellow("potentiel")+ ", ainsi ne soyez pas étonné si son choix est contraire aux réponses du test",normal, magenta("Examinatrice"))

    res=3
    return res

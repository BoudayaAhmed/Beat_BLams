from OUTILS.interface import *
from OUTILS.donnees import *
from OUTILS.carte import affichage_carte


def page22(gameState: dict) -> int:
    dialogue(gameState,"En quête d'informations sur le danger qui pèse autour de la Cité d'Or et sur la suite de votre route, vous vous rendez directement chez le dernier grand scientifique réputé d'Artéris, le seul érudit encore sur place susceptible d'avoir des réponses.",narrateur)
    dialogue(gameState,"Mais à peine arrivez-vous devant sa demeure , un grand bâtiment aux vitres teintées dans le quartier Est. Devant l'entrée, trois individus portant leurs manteaux sombres malmènent un homme en blouse qui enlace une petite fille, sûrement la sienne pour la protéger des coups. ",narrateur)
    if gameState["Quête caserne"]==True:
        dialogue(gameState,"On dirait des membres du groupe dont le commandant m’a parlé à la capitale.",pensee)

    dialogue(gameState,"Ne joue pas les innocents, vieil homme ! Tout le monde sait que tes travaux sur la transmutation des corps et des animaux sont ce qui t'a valu ton titre de grand savant. Mais cette science ne sert pas qu'à modifier des bêtes. appliquée autrement, elle permet aussi de soumettre et de contrôler n'importe quelle créature. Donne-nous les fondamentaux de tes recherches, tout de suite !",ennemi,red("Malfaiteur"))
    dialogue(gameState,"Jamais ! Vous ne savez pas de quoi vous parlez ! Si vous utilisez mes travaux pour manipuler une entité pareille, vous allez provoquer un désastre !",normal,magenta("Homme en blouse"))
    dialogue(gameState,"Un désastre ? Non, la libération de ce monde ! Une fois que nous aurons plié ce pouvoir à notre volonté, plus personne ne nous dictera notre loi. C'est notre dernière sommation, remets-nous tes notes, ou on te passe sur le corps, et la gamine avec. ",ennemi,red("Malfaiteur"))
    
    dialogue(gameState,"Le malfaiteur lève son arme, prêt à frapper le vieil homme. Vous n'avez pas une seconde à perdre, vous dégainez votre arme et vous interposez entre les trois agresseurs et le père et sa fille.",narrateur)
    dialogue(gameState,"Toi encore… Un chien du royaume qui vient se mêler de ce qui ne le regarde pas ! Les gars, on l'élimine maintenant !",ennemi,red("Malfaiteur"))
    dialogue(gameState,red("Un combat se prépare."),narrateur)
    #interface combat

    dialogue(gameState,"Par les cieux. Merci beaucoup, sans vous, ces fanatiques auraient mis la main sur mes travaux, et je n'ose même pas imaginer ce qu'ils nous auraient fait. Mon nom est "+cyan("Tucker")+", aussi surnommé le “biologiste Tisseur de Vie”, un scientifique d’Artéris spécialisé en création de chimère. Vous devez être le nouveau héro.",normal,magenta("Homme en blouse"))
    dialogue(gameState,"Écoutez je dois encore finaliser une avancée capitale dans mon laboratoire, mais repassez me voir d'ici quelques heures ou demain. J'aurai une récompense à la hauteur de ce que vous venez de faire pour nous.",normal,magenta("Tucker"))
    dialogue(gameState,"Si vous avez des questions sur la ville n'hésiter pas à me les poser maintenant.",normal)
    reponse:int=0
    if gameState["Problème physique"]==False:
        while reponse!=6:
            reponse=choix(gameState,[''"Savez-vous quelque chose sur la cité d'Or ?"'','"Pourquoi êtes-vous resté ? Sur quoi travaillez-vous ?"',''"Pourquoi tenez-vous tant à me donner une récompense ?"'','''''Que s'est-il passé ici ?'''',''"Vous pourrez régler ce problème ? C'est une question que je me pose"'',"Rien (partir)"],gray("Que voulez-vous lui demander ?"))
            if reponse==1:
                dialogue(gameState,"Non. Je ne sais rien là-dessus, et je vous conseille vivement d'oublier cet endroit.",normal,magenta("Tucker"))
                dialogue(gameState,"Pendant plus de cinquante ans, la Cité d'Or a obsédé les plus brillants esprits d'Artéris. Des dizaines d'expéditions scientifiques sont parties là-bas pour percer ses secrets. Mais aucune n'est jamais revenue, pas un seul survivant. Depuis, c'est devenu un sujet tabou.",normal)
            elif reponse==2:
                dialogue(gameState,"Moi, je n'ai pas encore achevé l'œuvre de ma vie ! Je suis sur le point de réussir ce que personne n'a jamais osé accomplir,"+yellow(" la transmutation d'un animal capable de comprendre le langage humain et de parler")+". Imaginez la révolution scientifique ! Des créatures capables de communiquer avec nous dans l'armée, dans la médecine, dans l'exploration etc. Leur sens et leur instinct sont des outils tellement exploitables. Le monde entier tournera à nouveau les yeux vers Artéris !",normal,magenta("Tucker"))
                dialogue(gameState,"Oui ! Papa va réussir, c'est le plus grand savant de toute la ville ! Il n'abandonne jamais ",normal,magenta("Fille de Tucker"))
                dialogue(gameState,"Haha, merci ma puce",normal,magenta("Tucker"))
            elif reponse==3:
                dialogue(gameState,"Ne voyez pas cela comme un simple cadeau, Héros. C'est un échange gagnant-gagnant ! Vous allez voyager à travers des territoires dangereux jusqu'à la Cité d'Or. Si les résultats de ma prochaine expérience s'avèrent concluants, je pourrai vous confier un spécimen pour que vous le testiez directement sur le terrain, en conditions réelles de combat.",normal,magenta("Tucker"))
                dialogue(gameState,"De votre côté, vous aurez un atout précieux pour survivre. Et du mien, vos exploits feront parler de mon travail et cela pour rendre la cité aussi populaire qu’elle ne l’était autrefois. Imaginez le titre, “la chimère de Tucker a permis de sauver le pays du Démon”.",normal)
            elif reponse==4:
                dialogue(gameState,"Dans les grandes lignes, les scientifiques ont tous fui lorsqu'ils ont appris que la barrière du Démon pourrait bientôt se rompre. Et comme de par hasard, un peu avant que la reine isole la région.",marchand,green("Brok"))
                dialogue(gameState,"Par conséquent, on retrouve énormément de laboratoires et de maisons laissés à l'abandon. Et pour honorer leur désinvolture, ils ont laissé leur expérience prendre de grande proportion après leur fuite. En m'aventurant dans les labos, j’ai failli y laisser ma vie après avoir été en face à face avec une chimère.",marchand,green("Sindri"))
            elif reponse==5:
                dialogue(gameState,"Dans les grandes lignes, les scientifiques ont tous fui lorsqu'ils ont appris que la barrière du Démon pourrait bientôt se rompre. Et comme de par hasard, un peu avant que la reine isole la région.",marchand,green("Brok"))


                    
    else:  
        while reponse!=5:
            reponse=choix(gameState,[''"Savez-vous quelque chose sur la cité d'Or ?"'','"Pourquoi êtes-vous resté ? Sur quoi travaillez-vous ?"','"Pourquoi tenez-vous tant à me donner une récompense ?"',"Rien (partir)"],gray("Que voulez-vous lui demander ?"))
            if reponse==1:
                dialogue(gameState,"Non. Je ne sais rien là-dessus, et je vous conseille vivement d'oublier cet endroit.",normal,magenta("Tucker"))
                dialogue(gameState,"Pendant plus de cinquante ans, la Cité d'Or a obsédé les plus brillants esprits d'Artéris. Des dizaines d'expéditions scientifiques sont parties là-bas pour percer ses secrets. Mais aucune n'est jamais revenue, pas un seul survivant. Depuis, c'est devenu un sujet tabou.",normal)
            elif reponse==2:
                dialogue(gameState,"Moi, je n'ai pas encore achevé l'œuvre de ma vie ! Je suis sur le point de réussir ce que personne n'a jamais osé accomplir,"+yellow(" la transmutation d'un animal capable de comprendre le langage humain et de parler")+". Imaginez la révolution scientifique ! Des créatures capables de communiquer avec nous dans l'armée, dans la médecine, dans l'exploration etc. Leur sens et leur instinct sont des outils tellement exploitables. Le monde entier tournera à nouveau les yeux vers Artéris !",normal,magenta("Tucker"))
                dialogue(gameState,"Oui ! Papa va réussir, c'est le plus grand savant de toute la ville ! Il n'abandonne jamais ",normal,magenta("Fille de Tucker"))
                dialogue(gameState,"Haha, merci ma puce",normal,magenta("Tucker"))
            elif reponse==3:
                dialogue(gameState,"Ne voyez pas cela comme un simple cadeau, Héros. C'est un échange gagnant-gagnant ! Vous allez voyager à travers des territoires dangereux jusqu'à la Cité d'Or. Si les résultats de ma prochaine expérience s'avèrent concluants, je pourrai vous confier un spécimen pour que vous le testiez directement sur le terrain, en conditions réelles de combat.",normal,magenta("Tucker"))
                dialogue(gameState,"De votre côté, vous aurez un atout précieux pour survivre. Et du mien, vos exploits feront parler de mon travail et cela pour rendre la cité aussi populaire qu’elle ne l’était autrefois. Imaginez le titre, “la chimère de Tucker a permis de sauver le pays du Démon”.",normal)
            elif reponse==4:
                    dialogue(gameState,"Dans les grandes lignes, les scientifiques ont tous fui lorsqu'ils ont appris que la barrière du Démon pourrait bientôt se rompre. Et comme de par hasard, un peu avant que la reine isole la région.",marchand,green("Brok"))
                    dialogue(gameState,"Par conséquent, on retrouve énormément de laboratoires et de maisons laissés à l'abandon. Et pour honorer leur désinvolture, ils ont laissé leur expérience prendre de grande proportion après leur fuite. En m'aventurant dans les labos, j’ai failli y laisser ma vie après avoir été en face à face avec une chimère.",marchand,green("Sindri"))
        
     
    res=20
    return res
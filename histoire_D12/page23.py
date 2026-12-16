from OUTILS.interface import *
from OUTILS.donnees import *
from OUTILS.carte import affichage_carte


def page23(gameState: dict) -> int:
    res :int =-2
    if gameState["Quête docteur"]==True and gameState["Docteur tué"]==True:
        if gameState["Problème physique"]==False:
            while reponse!=6:
                reponse=choix(gameState,[''"Savez-vous quelque chose sur la cité d'Or ?"'','"Pourquoi êtes-vous resté ? Sur quoi travaillez-vous ?"',''"Pourquoi tenez-vous tant à me donner cette chimère en récompense ?"'','''''"Que s'est-il passé ici ?"''''',''"Vous pourrez régler ce problème de physique ? Ça me tracasse"'',"Rien (Partir)"],gray("Que voulez-vous lui demander ?"))
                if reponse==1:
                    dialogue(gameState,"Non. Je ne sais rien là-dessus, et je vous conseille vivement d'oublier cet endroit.",normal,magenta("Tucker"))
                    dialogue(gameState,"Pendant plus de cinquante ans, la Cité d'Or a obsédé les plus brillants esprits d'Artéris. Des dizaines d'expéditions scientifiques sont parties là-bas pour percer ses secrets. Mais aucune n'est jamais revenue, pas un seul survivant. Depuis, c'est devenu un sujet tabou.",normal)
                elif reponse==2:
                    dialogue(gameState,"Moi, je n'ai pas encore achevé l'œuvre de ma vie ! Je suis sur le point de réussir ce que personne n'a jamais osé accomplir,"+yellow(" la transmutation d'un animal capable de comprendre le langage humain et de parler")+". Imaginez la révolution scientifique ! Des créatures capables de communiquer avec nous dans l'armée, dans la médecine, dans l'exploration etc. Leur sens et leur instinct sont des outils tellement exploitables. Le monde entier tournera à nouveau les yeux vers Artéris !",normal,magenta("Tucker"))
                elif reponse==3:
                    dialogue(gameState,"Parce que c'est le seul moyen de prouver sa valeur au monde entier ! Imaginez-la, elle comprend vos ordres et peut communiquer, mais surtout, grâce à son nouveau corps, elle est dotée d'une agilité hors norme et hérite d'une force naturelle brute qui vous permettra d'écraser n'importe quel monstre sur votre route.",normal,magenta("Tucker"))
                    dialogue(gameState,"En l'emmenant au combat vers la Cité d'Or, vous allez démontrer sur le champ de bataille ce dont ma science est capable. Quand les gens verront sa puissance, ils comprendront enfin mon génie et reviendront s'installer à Artéris",normal)
                elif reponse==4:
                    dialogue(gameState,"La peur autour de la Cité d'Or et l'enclavement du territoire ont fait fuir tous les autres savants vers la capitale. Mais ce n'étaient que des lâches et des égoïstes ! Ils avaient déjà bouclé leurs petits projets personnels et se moquaient bien du sort d'Artéris. Un jour, ils regretteront amèrement d'avoir abandonné cette cité.",normal,green("Tucker"))
                elif reponse==5:
                    dialogue(gameState,"Ohh de la géométrie optique, oui je peux résoudre ça si vous voulez.",normal,green("Tucker"))
                    dialogue(gameState,"Hmmm, d'arpès mon raisonnement la réponse est:"+yellow(" -27cm"),normal)
        else:
            while reponse!=5:
                reponse=choix(gameState,[''"Savez-vous quelque chose sur la cité d'Or ?"'','"Pourquoi êtes-vous resté ? Sur quoi travaillez-vous ?"',''"Pourquoi tenez-vous tant à me donner cette chimère en récompense ?"'','''''"Que s'est-il passé ici ?"''''',"Rien (Partir)"],gray("Que voulez-vous lui demander ?"))
                if reponse==1:
                    dialogue(gameState,"Non. Je ne sais rien là-dessus, et je vous conseille vivement d'oublier cet endroit.",normal,magenta("Tucker"))
                    dialogue(gameState,"Pendant plus de cinquante ans, la Cité d'Or a obsédé les plus brillants esprits d'Artéris. Des dizaines d'expéditions scientifiques sont parties là-bas pour percer ses secrets. Mais aucune n'est jamais revenue, pas un seul survivant. Depuis, c'est devenu un sujet tabou.",normal)
                elif reponse==2:
                    dialogue(gameState,"Moi, je n'ai pas encore achevé l'œuvre de ma vie ! Je suis sur le point de réussir ce que personne n'a jamais osé accomplir,"+yellow(" la transmutation d'un animal capable de comprendre le langage humain et de parler")+". Imaginez la révolution scientifique ! Des créatures capables de communiquer avec nous dans l'armée, dans la médecine, dans l'exploration etc. Leur sens et leur instinct sont des outils tellement exploitables. Le monde entier tournera à nouveau les yeux vers Artéris !",normal,magenta("Tucker"))
                elif reponse==3:
                    dialogue(gameState,"Parce que c'est le seul moyen de prouver sa valeur au monde entier ! Imaginez-la, elle comprend vos ordres et peut communiquer, mais surtout, grâce à son nouveau corps, elle est dotée d'une agilité hors norme et hérite d'une force naturelle brute qui vous permettra d'écraser n'importe quel monstre sur votre route.",normal,magenta("Tucker"))
                    dialogue(gameState,"En l'emmenant au combat vers la Cité d'Or, vous allez démontrer sur le champ de bataille ce dont ma science est capable. Quand les gens verront sa puissance, ils comprendront enfin mon génie et reviendront s'installer à Artéris",normal)
                elif reponse==4:
                    dialogue(gameState,"La peur autour de la Cité d'Or et l'enclavement du territoire ont fait fuir tous les autres savants vers la capitale. Mais ce n'étaient que des lâches et des égoïstes ! Ils avaient déjà bouclé leurs petits projets personnels et se moquaient bien du sort d'Artéris. Un jour, ils regretteront amèrement d'avoir abandonné cette cité.",normal,green("Tucker"))

    elif gameState["Quête docteur"]==False:
        dialogue(gameState,"Après quelques jours d’attente, vous revenez frapper chez le Docteur. La porte s'ouvre sur un laboratoire étrangement silencieux.",narrateur)
        dialogue(gameState,"Vous voilà enfin ! Vous tombez à pic, j'ai réussi. L'expérience est un succès total. Pour vous remercier de m'avoir sauvé la vie, je veux vous confier mon tout premier spécimen achevé, une chimère capable de parler, qui vous accompagnera et vous aidera dans votre périple vers la Cité d'Or !",normal,magenta("Tucker"))

        dialogue(gameState,"Si vous voulez toujours me poser des questions, je vous écoute. Après vous pourrez découvrir celui qui pourra bientôt vous accompagner jusqu’à la cité.",normal,magenta("Tucker"))
        if gameState["Problème physique"]==False:
            while reponse!=7:
                        reponse=choix(gameState,[''"Savez-vous quelque chose sur la cité d'Or ?"'','"Pourquoi êtes-vous resté ? Sur quoi travaillez-vous ?"',''"Pourquoi tenez-vous tant à me donner cette chimère en récompense ?"'','''''"Que s'est-il passé ici ?"''''',''"Vous pourrez régler ce problème de physique ? Ça me tracasse"'',''"Au fait… où est votre fille ? J’aimerai lui dire au revoir après"'',"Rien (voir la chimère)"],gray("Que voulez-vous lui demander ?"))
                        if reponse==1:
                            dialogue(gameState,"Non. Je ne sais rien là-dessus, et je vous conseille vivement d'oublier cet endroit.",normal,magenta("Tucker"))
                            dialogue(gameState,"Pendant plus de cinquante ans, la Cité d'Or a obsédé les plus brillants esprits d'Artéris. Des dizaines d'expéditions scientifiques sont parties là-bas pour percer ses secrets. Mais aucune n'est jamais revenue, pas un seul survivant. Depuis, c'est devenu un sujet tabou.",normal)
                        elif reponse==2:
                            dialogue(gameState,"Moi, je n'ai pas encore achevé l'œuvre de ma vie ! Je suis sur le point de réussir ce que personne n'a jamais osé accomplir,"+yellow(" la transmutation d'un animal capable de comprendre le langage humain et de parler")+". Imaginez la révolution scientifique ! Des créatures capables de communiquer avec nous dans l'armée, dans la médecine, dans l'exploration etc. Leur sens et leur instinct sont des outils tellement exploitables. Le monde entier tournera à nouveau les yeux vers Artéris !",normal,magenta("Tucker"))
                        elif reponse==3:
                            dialogue(gameState,"Parce que c'est le seul moyen de prouver sa valeur au monde entier ! Imaginez-la, elle comprend vos ordres et peut communiquer, mais surtout, grâce à son nouveau corps, elle est dotée d'une agilité hors norme et hérite d'une force naturelle brute qui vous permettra d'écraser n'importe quel monstre sur votre route.",normal,magenta("Tucker"))
                            dialogue(gameState,"En l'emmenant au combat vers la Cité d'Or, vous allez démontrer sur le champ de bataille ce dont ma science est capable. Quand les gens verront sa puissance, ils comprendront enfin mon génie et reviendront s'installer à Artéris",normal)
                        elif reponse==4:
                            dialogue(gameState,"La peur autour de la Cité d'Or et l'enclavement du territoire ont fait fuir tous les autres savants vers la capitale. Mais ce n'étaient que des lâches et des égoïstes ! Ils avaient déjà bouclé leurs petits projets personnels et se moquaient bien du sort d'Artéris. Un jour, ils regretteront amèrement d'avoir abandonné cette cité.",normal,green("Tucker"))
                        elif reponse==5:
                            dialogue(gameState,"Ohh de la géométrie optique, oui je peux résoudre ça si vous voulez.",normal,green("Tucker"))
                            dialogue(gameState,"Hmmm, d'arpès mon raisonnement la réponse est:"+yellow(" -27cm"),normal)
                        elif reponse==6:
                            dialogue(gameState,"Marquant une micro-hésitation avant de détourner le regard, le docteur dit calmement:",narrateur)
                            dialogue(gameState,"Oh, elle… elle est partie chez de la famille loin d'ici. C'était plus sûr pour elle après l'attaque de l'autre jour. Ne vous inquiétez pas pour elle.",normal,green("Tucker"))
                            dialogue(gameState,"Vous entendez quelqu'un parler d’un voic saccadé dans la salle d’à coté.",narrateur)
                            dialogue(gameState,"Pa… pa… Pa-pa… On a… un… in-vi-té… ? ",normal,green("?"))
                            dialogue(gameState,"........",heros,yellow_m("Vous"))

        else:
            while reponse!=7:
                        reponse=choix(gameState,[''"Savez-vous quelque chose sur la cité d'Or ?"'','"Pourquoi êtes-vous resté ? Sur quoi travaillez-vous ?"',''"Pourquoi tenez-vous tant à me donner cette chimère en récompense ?"'','''''"Que s'est-il passé ici ?"''''',''"Au fait… où est votre fille ? J’aimerai lui dire au revoir après"'',"Rien (voir la chimère)"],gray("Que voulez-vous lui demander ?"))
                        if reponse==1:
                            dialogue(gameState,"Non. Je ne sais rien là-dessus, et je vous conseille vivement d'oublier cet endroit.",normal,magenta("Tucker"))
                            dialogue(gameState,"Pendant plus de cinquante ans, la Cité d'Or a obsédé les plus brillants esprits d'Artéris. Des dizaines d'expéditions scientifiques sont parties là-bas pour percer ses secrets. Mais aucune n'est jamais revenue, pas un seul survivant. Depuis, c'est devenu un sujet tabou.",normal)
                        elif reponse==2:
                            dialogue(gameState,"Moi, je n'ai pas encore achevé l'œuvre de ma vie ! Je suis sur le point de réussir ce que personne n'a jamais osé accomplir,"+yellow(" la transmutation d'un animal capable de comprendre le langage humain et de parler")+". Imaginez la révolution scientifique ! Des créatures capables de communiquer avec nous dans l'armée, dans la médecine, dans l'exploration etc. Leur sens et leur instinct sont des outils tellement exploitables. Le monde entier tournera à nouveau les yeux vers Artéris !",normal,magenta("Tucker"))
                        elif reponse==3:
                            dialogue(gameState,"Parce que c'est le seul moyen de prouver sa valeur au monde entier ! Imaginez-la, elle comprend vos ordres et peut communiquer, mais surtout, grâce à son nouveau corps, elle est dotée d'une agilité hors norme et hérite d'une force naturelle brute qui vous permettra d'écraser n'importe quel monstre sur votre route.",normal,magenta("Tucker"))
                            dialogue(gameState,"En l'emmenant au combat vers la Cité d'Or, vous allez démontrer sur le champ de bataille ce dont ma science est capable. Quand les gens verront sa puissance, ils comprendront enfin mon génie et reviendront s'installer à Artéris",normal)
                        elif reponse==4:
                            dialogue(gameState,"La peur autour de la Cité d'Or et l'enclavement du territoire ont fait fuir tous les autres savants vers la capitale. Mais ce n'étaient que des lâches et des égoïstes ! Ils avaient déjà bouclé leurs petits projets personnels et se moquaient bien du sort d'Artéris. Un jour, ils regretteront amèrement d'avoir abandonné cette cité.",normal,green("Tucker"))
                        elif reponse==5:
                            dialogue(gameState,"Marquant une micro-hésitation avant de détourner le regard, le docteur dit calmement:",narrateur)
                            dialogue(gameState,"Oh, elle… elle est partie chez de la famille loin d'ici. C'était plus sûr pour elle après l'attaque de l'autre jour. Ne vous inquiétez pas pour elle.",normal,green("Tucker"))
                            dialogue(gameState,"Vous entendez quelqu'un parler d’un voic saccadé dans la salle d’à coté.",narrateur)
                            dialogue(gameState,"Pa… pa… Pa-pa… On a… un… in-vi-té… ? ",normal,green("?"))
                            dialogue(gameState,"........",heros,yellow_m("Vous"))                

        dialogue(gameState,"Le Docteur pousse la lourde porte de la pièce adjacente et vous fait signe d'entrer.",narrateur)
        dialogue(gameState,"Au centre de la pièce se tient une créature imposante, un hybride né de la transmutation d'un grand tigre, au corps musclé et félin, mais dont la tête est recouvertes d'une longue chevelure soyeuse et tombante. Elle vous fixe de ses grands yeux expressifs, presque humains, avant de baisser la tête.",narrateur)
        dialogue(gameState,"Alors… n'êtes-vous pas fasciné par ce résultat ?",normal,green("Tucker"))

        reponse:int=choix(gameState,['"Oui c’est vraiment incroyable"','.... (silence)'],gray("Votre réponse :"))
        if reponse==1:
            dialogue(gameState,"N'est-ce pas ?! Vous avez vu cette prestance, cette intelligence dans le regard ! C'est le début d'une ère nouvelle pour Artéris ! Bref… si vous voulez la prendre avec vous, vous pouvez l'emmener dès maintenant.",normal,green("Tucker"))
        
        if repolifse==2:
            dialogue(gameState,"Vous restez parfaitement immobile, le regard fixé sur la créature sans prononcer un mot. Le scientifique perd peu à peu son sourire. Gêné par ce silence pesant, il dit",narrateur) 
            dialogue(gameState,"Euh… oui, enfin… je comprends que cela puisse impressionner au premier abord. Bref… si vous voulez la prendre avec vous, vous pouvez l'emmener tout de suite.",normal,green("Tucker"))

        reponse:int=choix(gameState,[''"J'accepte"'','"Je… refuse"'],gray("Acceptez vous son offre ?"))
        if reponse==1:
            gameState["Recru"]+="Chimère de Tucker"
            dialogue(gameState,"Merveilleux ! Vous ne le regretterez pas, je vous le garantis ! Allez, suis-le maintenant… montre au monde entier de quoi tu es capable.",normal,green("Tucker"))
            dialogue(gameState,"En quittant le laboratoire avec la créature marchant silencieusement dans votre ombre, l'air frais d'Artéris vous paraît soudain glacial. Vous avez gagné un allié redoutable pour affronter les dangers de la Cité d'Or, mais à quel prix ? À chaque pas que fait la chimère derrière vous, le bruissement de sa chevelure et le poids de votre propre silence vous rappellent que, pour servir votre quête, vous venez de fermer les yeux sur l'impardonnable.",narrateur) 
        
        elif reponse==2:
            dialogue(gameState,"Au lieu d'accepter son offre, vous faites un pas brusque en avant et empoignez fermement le Docteur par le col de sa blouse, le plaquant contre l'un des établis du laboratoire. Vous parlez avec une voix tremblante:",narrateur) 
            dialogue(gameState,"Arrêtez ce cinéma tout de suite ! Avouez-le… cette créature… c'est votre fille ! Ça se voit à vue d'œil ! Elle a exactement la même chevelure… Et bizarrement, votre fille n’est pas la au moment exact où vous réussissez à créer une chimère capable de parler ?! C'est complètement insensé… dites la vérité…",heros,yellow_m("Vous"))
            dialogue(gameState,"C'est vrai… C'est vrai, d'accord ?! Mais vous ne comprenez pas ! J'avais essayé avec des dizaines d'animaux avant, et aucun n'était assez compatible… C'était le seul moyen d'obtenir de vrais résultats ! Le seul moyen de sauver Artéris et de prouver au monde entier que j'avais raison !",normal,green("Tucker"))
            dialogue(gameState,"Pa… pa… Ne… lui… fais… pas… mal…",normal,green("Chimère"))
            
            reponse=choix(gameState,["Frapper le scientifique","Eliminer le scentifique","Partir"],"Que faites vous ?")
            if reponse==1:
                dialogue(gameState,"Dans un excès de rage, vous le rouer de coup et le projetez violemment au sol, le laissant à moitié inconscient au milieu de ses éprouvettes brisées. Puis, incapable de laisser l'enfant condamnée à vivre piégée dans ce corps monstrueux, vous vous approchez d'elle et essayez de mettre fin à ses souffrances par miséricorde.",narrateur)
                #combat
            elif reponse ==2:
                dialogue(gameState,"Vous refusez de laisser un monstre capable de sacrifier son propre enfant continuer ses expériences sur d'autres innocents. Vous essayez d'abattre le scientifique sur place, puis, pris d'une immense pitié devant la créature qui pleure doucement à côté de lui, vous abrégez également ses souffrances.",narrateur) 
                #combat
            elif reponse ==3:
                dialogue(gameState,"Pris de dégoût, vous le repoussez violemment contre son bureau sans aller plus loin. Incapable de lever la main sur lui ni sur sa fille, vous tournez les talons et quittez le laboratoire en les laissant seuls face à l'horreur de ce qu'il a commis.",narrateur) 
            
            
            dialogue(gameState,"En refermant la porte du laboratoire derrière vous, l'air frais d'Artéris vous semble soudain lourd et étouffant. Cette quête ne vous laisse ni gloire ni soulagement, seulement une profonde tristesse et un goût amer dans la bouche, après avoir vu jusqu'où le désespoir et l'orgueil peuvent pousser un homme prêt à tout pour ne pas être oublié.",narrateur) 

    res=20
    return res
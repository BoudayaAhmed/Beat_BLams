from OUTILS.interface import *
from OUTILS.donnees import *
from OUTILS.carte import affichage_carte

def page5(gameState: dict) -> int:
    res: int = -2
    if gameState["Tuto etale"] == True:
        dialogue(gameState,"En vous baladant entre les étals, vous surprenez des passants en train de commenter votre récente course-poursuite dans les ruelles. Au milieu des murmures, l'un d'eux glisse discrètement à son voisin l'existence d'un receleur discret, réputé dans le quartier pour racheter n'importe quel objet à très bon prix sans poser de questions. D’après leur dit,"+yellow(" il se trouverait sur les coordonnées : EF "),narrateur)
    if gameState["Tuto etale"] == False:
        dialogue(gameState,"Vous débouchez sur la grande place marchande où s'alignent à perte de vue une multitude d'étals colorés. "+orange("Soudain, survient un cri dans le brouhaha."), narrateur)
        dialogue(gameState,"Au voleur ! Au voleur ! Un homme en noir m’a pris tout ce qu’il restait. Aidez moi !",normal,magenta("Vieil homme"))
        dialogue(gameState,"En répondant à votre devoir de Héros, vous vous élancez à la poursuite du voleur sans perdre une seconde.", narrateur)
        dialogue(gameState,"Vous slalomez entre les passants et les caisses de marchandises, talonnant l’homme en noir jusqu’à dans une ruelle sombre et étroite à l'écart de l'agitation.", narrateur)
        dialogue(gameState,"À peine y mettez-vous les pieds que deux autres malfrats surgissent de derrière des tonneaux pour vous barrer la route."+red(" Un combat arrive :"), narrateur)
       
        #fonction combat

        dialogue(gameState,"Après votre victoire, vous partez rendre les biens au vieil homme et l'accompagner jusqu’à chez lui", narrateur)
        dialogue(gameState,"Vous avez le cœur bien placé, Héros, mais gardez les yeux ouverts par les temps qui courent. La tension monte autour de la Cité d'Or : les routes commerciales sont de moins en moins sûres et les patrouilles peinent à contenir les brigands qui profitent des préparatifs de guerre aux frontières. On parle même de " + yellow("la présence de révolutionnaires dans les terres désolées."),normal,magenta("Vieil homme"))
        dialogue(gameState,"Si vous comptez battre le démon, sachez que chaque quartier marchand est une mine d’information. Ils m’étaient bien utiles lorsque j’étais aventurier à l’époque, hahaha !",normal,magenta("Vieil homme"))

        dialogue(gameState,"Vous saluez le vieil homme et partez vous balader dans les rues de la ville. Les paroles de cet ancien aventurier vous donnent de la détermination,"+ yellow_m("les gens ont besoins de vous"), narrateur)
        gameState["Lieu"]="Dans les ruelles du Nord de la ville"
        gameState["Position"]="AJ"
        gameState["Tuto etale"] = True
    res = 4
    return res
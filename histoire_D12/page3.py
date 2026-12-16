from OUTILS.interface import *
from OUTILS.donnees import *
from OUTILS.carte import affichage_carte

def page3(gameState: dict) -> int:
      res: int = -2
      dialogue(gameState,"D'un pas résolu, vous vous avancez jusqu'à l'orbe d'éveil et posez votre main sur sa surface glacée. Aussitôt, un léger picotement parcourt vos doigts. Pourtant, la sphère demeure totalement inerte et sombre. Un doute glacé vous envahit alors : " +red("auriez-vous échoué au test ?"),narrateur)
      dialogue(gameState,gray("*sans voix*")+" Par les anciens... Aucune réaction ? Le cristal ne réagit pas !???",normal,magenta("Examinatrice"))
      dialogue(gameState,"Que veut-elle dire ? Ça doit être rare que quelqu’un ait un niveau aussi bas. Ce n'est pas grave, je retenterai ma chance l’année prochaine",pensee)
      dialogue(gameState,"Suivez-moi maintenant sans discuter. On va voir notre majesté.",normal,magenta("Examinatrice"))
      dialogue(gameState,"Confus, vous suivez l'examinatrice à travers les longs couloirs du château. Après avoir gravi plusieurs volés de marches, elle s'arrête devant d'imposantes portes dorées et vous introduit directement dans la salle du trône, face à la reine",narrateur)
      dialogue(gameState,"Bonjour "+gameState["Nom"]+". On vient de me rapporter ce qu'il s'est passé dans la salle de l'Orbe. J'avoue être très surprise qu'un tel événement se produise cette année. Si tu ne l'as pas encore saisi, l'Orbe est restée muette parce que tu possèdes "+yellow("la Voix du Héros)"+"."+yellow(" Un don d'une rareté absolue")),royal,yellow("Reine"))
      dialogue(gameState,"Les personnes comme toi sont très spéciales, et sont toujours chargées d'une grande mission. En tant que Reine d'Arthéris, je t'accorde"+yellow(" le devoir de protéger") + "nos terres en traversant les territoires enclavés pour" + red(" tuer le démon")+" qui se cache dans "+yellow("la Cité d'Or."),royal)
      dialogue(gameState,"Prends cette bourse pour préparer ton départ. Tu as ma bénédiction : les gardes te laisseront franchir la frontière " + yellow("après avoir découvert la ville")+". Bonne chance et le royaume compte sur toi, " + gameState["Nom"] +" le Héros.",royal)

      res=4
      return res
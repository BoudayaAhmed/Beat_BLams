from OUTILS.interface import *
from OUTILS.donnees import *
from OUTILS.carte import affichage_carte

def page7(gameState: dict) -> int:
    res: int = -2
    if gameState["Tuto apothicaire"] == False:
        dialogue(gameState,"En entrant dans la boutique, vous trouvez, une jeune apothicaire penchée au chevet d'"+orange("une vieille dame fiévreuse allongée dans l'arrière-salle")+". En vous voyant entrer, elle relève la tête, les traits tirés par l'inquiétude. ",narrateur)
        dialogue(gameState,"Tu tombes à pic, Héros ! Cette pauvre dame est prise d'une forte fièvre et il me manque des herbes rares pour préparer son remède. Peux-tu courir jusqu'"+yellow("aux étals")+
        " de la place marchande et trouver mon ami Kajin ? Il tient un stand, dis-lui que tu viens de ma part, il te remettra le nécessaire.",marchand,green("?"))
        
        affichage_carte(gameState,Velmoris,False)
        print(green("╔")+green("═")*79+green("╗"),"\n"+
                green("║")+ " Où voulez vous aller ?"+" "*56+green("║"),
                "\n"+green("╚")+green("═")*79+green("╝"),)
        lieu:str="jsp"
        while lieu!= "DH":
            lieu: str = input("Coordonnées de votre destination : ")
            if lieu!= "DH":
                print(gray("Vos coordonnées sont invalides dans le context de la mission, saisissez les bonnes"))
            
        dialogue(gameState,"Vous repérez rapidement l'étal coloré de Kajin au milieu des fioles parfumées. À la simple mention de Kamao, le marchand hoche la tête d'un air entendu et vous confie un petit sachet d'herbes séchées, que vous rapportez aussitôt à l'apothicaire.",narrateur)
        dialogue(gameState,"Soulagée, l’apothicaire se met immédiatement à l'ouvrage pour administrer le remède à la malade avant de se tourner vers vous avec un sourire reconnaissant.",narrateur)
        dialogue(gameState,"Merci infiniment, sans toi elle n'aurait pas passé la nuit. Je me suis pas encore présenté, je m’appelle"+cyan(" Kamao"),marchand,green("?"))
        dialogue(gameState,"La reine m’a parlé de toi et de ta quête. Pour t’aider j’ai envoyé une lettre à des connaissances qui se trouvent dans ton chemin. Et prends ceci pour te remercier de ton aide.",marchand,green("Kamao"))

        gameState["Tuto apothicaire"] = True

    # affiche l'apothicaire
    
    res = 4
    return res
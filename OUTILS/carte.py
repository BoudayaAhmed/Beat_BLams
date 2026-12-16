from .donnees import *

def green(text):
    colored_text:str="\033[38;5;28m" + text + "\033[0m"
    return colored_text

def affichage_carte(gameState:dict,Carte:list,Choix:bool=True):
    if gameState["Ville"]=="Velmoris": #--> permet à la fonction afficher_menu dans interface d'automatiser l'affichage des cartes en fonction de la position du joueur 
        Carte=Velmoris
    elif gameState["Ville"]=="Lymoris":
        Carte=Lymoris
    elif Carte==[]:
        print(gray("Pas de carte disponible"))
        
    if Carte!=[]:
        print("Légende:")
        for i in range (len(Carte[17])):
            print("- "+Carte[17][i])
    # affichage de la carte en fonction de la ville où on est
        print(green("╔═══════╦═══╦╦═══╦╦═══╦╦═══╦╦═══╦╦═══╦╦═══╦╦═══╦╦═══╦╦═══╦╦═══╦══╗"))
        print(green("║       ┊ A ┊┊ B ┊┊ C ┊┊ D ┊┊ E ┊┊ F ┊┊ G ┊┊ H ┊┊ I ┊┊ J ┊┊ K ┊  ║"))
        print(green("║"+"   ""┌───┴───┴┴───┴┴───┴┴───┴┴───┴┴───┴┴───┴┴───┴┴───┴┴───┴┴───┴──╣"))
        print(green("║"+"   ""│ ") + Carte[0][0] + green("║"))
        print(green("╠╌╌╌│ ") + Carte[1][0] + Carte[1][1]+Carte[1][2]+Carte[1][3]+Carte[1][4]+Carte[1][5]+Carte[1][6]+Carte[1][7]+Carte[1][8]+Carte[1][9]+Carte[1][10]+Carte[1][11] + Carte[1][12] + green("║"))
        print(green("║ A │ ") + Carte[2][0] + Carte[2][1]+Carte[2][2]+Carte[2][3]+Carte[2][4]+Carte[2][5]+Carte[2][6]+Carte[2][7]+Carte[2][8]+Carte[2][9]+Carte[2][10]+Carte[2][11] + Carte[2][12] + green("║"))
        print(green("╠╌╌╌┤ ") + Carte[3][0] + Carte[3][1]+Carte[3][2]+Carte[3][3]+Carte[3][4]+Carte[3][5]+Carte[3][6]+Carte[3][7]+Carte[3][8]+Carte[3][9]+Carte[3][10]+Carte[3][11] + Carte[3][12] + green("║"))
        print(green("╠╌╌╌┤ ") + Carte[4][0] + Carte[4][1]+Carte[4][2]+Carte[4][3]+Carte[4][4]+Carte[4][5]+Carte[4][6]+Carte[4][7]+Carte[4][8]+Carte[4][9]+Carte[4][10]+Carte[4][11] + Carte[4][12] + green("║"))
        print(green("║ B │ ") + Carte[5][0] + Carte[5][1]+Carte[5][2]+Carte[5][3]+Carte[5][4]+Carte[5][5]+Carte[5][6]+Carte[5][7]+Carte[5][8]+Carte[5][9]+Carte[5][10]+Carte[5][11] + Carte[5][12] + green("║"))
        print(green("╠╌╌╌┤ ") + Carte[6][0] + Carte[6][1]+Carte[6][2]+Carte[6][3]+Carte[6][4]+Carte[6][5]+Carte[6][6]+Carte[6][7]+Carte[6][8]+Carte[6][9]+Carte[6][10]+Carte[6][11] + Carte[6][12] + green("║"))
        print(green("╠╌╌╌┤ ") + Carte[7][0] + Carte[7][1]+Carte[7][2]+Carte[7][3]+Carte[7][4]+Carte[7][5]+Carte[7][6]+Carte[7][7]+Carte[7][8]+Carte[7][9]+Carte[7][10]+Carte[7][11] + Carte[7][12] + green("║"))
        print(green("║ D │ ") + Carte[8][0] + Carte[8][1]+Carte[8][2]+Carte[8][3]+Carte[8][4]+Carte[8][5]+Carte[8][6]+Carte[8][7]+Carte[8][8]+Carte[8][9]+Carte[8][10]+Carte[8][11] + Carte[8][12] + green("║"))
        print(green("╠╌╌╌┤ ") + Carte[9][0] + Carte[9][1]+Carte[9][2]+Carte[9][3]+Carte[9][4]+Carte[9][5]+Carte[9][6]+Carte[9][7]+Carte[9][8]+Carte[9][9]+Carte[9][10]+Carte[9][11] + Carte[9][12] + green("║"))
        print(green("╠╌╌╌┤ ") + Carte[10][0] + Carte[10][1]+Carte[10][2]+Carte[10][3]+Carte[10][4]+Carte[10][5]+Carte[10][6]+Carte[10][7]+Carte[10][8]+Carte[10][9]+Carte[10][10]+Carte[10][11] + Carte[10][12] + green("║"))
        print(green("║ C │ ") + Carte[11][0] + Carte[11][1]+Carte[11][2]+Carte[11][3]+Carte[11][4]+Carte[11][5]+Carte[11][6]+Carte[11][7]+Carte[11][8]+Carte[11][9]+Carte[11][10]+Carte[11][11] + Carte[11][12] + green("║"))
        print(green("╠╌╌╌┤ ") + Carte[12][0] + Carte[12][1]+Carte[12][2]+Carte[12][3]+Carte[12][4]+Carte[12][5]+Carte[12][6]+Carte[12][7]+Carte[12][8]+Carte[12][9]+Carte[12][10]+Carte[12][11] + Carte[12][12] + green("║"))
        print(green("╠╌╌╌┤ ") + Carte[13][0] + Carte[13][1]+Carte[13][2]+Carte[13][3]+Carte[13][4]+Carte[13][5]+Carte[13][6]+Carte[13][7]+Carte[13][8]+Carte[13][9]+Carte[13][10]+Carte[13][11] + Carte[13][12] + green("║"))
        print(green("║ E │ ") + Carte[14][0] + Carte[14][1]+Carte[14][2]+Carte[14][3]+Carte[14][4]+Carte[14][5]+Carte[14][6]+Carte[14][7]+Carte[14][8]+Carte[14][9]+Carte[14][10]+Carte[14][11] + Carte[14][12] + green("║"))
        print(green("╠╌╌╌│ ") + Carte[15][0] + Carte[15][1]+Carte[15][2]+Carte[15][3]+Carte[15][4]+Carte[15][5]+Carte[15][6]+Carte[15][7]+Carte[15][8]+Carte[15][9]+Carte[15][10]+Carte[15][11] + Carte[15][12] + green("║"))
        print(green("║"+"   ""│ ") + Carte[16][0] + green("║"))
        print(green("╚═══╩"+"═"*(13*5-5)+"╝"))
        
        
        if Choix==True:      #permet d'afficher seulement la carte (pour menu), ou se déplacer à travers de celle-ci (comme dans les pages de déplacement ex: page 4)
            print(green("╔")+green("═")*79+green("╗"),"\n"+
                green("║")+ " Où voulez vous aller ?"+" "*56+green("║"),
                "\n"+green("╚")+green("═")*79+green("╝"),)
            valeur:int =0
            valeur_Carte:dict
            if Carte==Velmoris:
                valeur_Carte=valeur_Velmois
            if Carte==Lymoris:
                valeur_Carte=valeur_Lymoris

            #valeur renvoyé dépendemment des coordonnées écrits par le joueur
            while valeur==0:
                lieu: str = input("Coordonnées de votre destination : ")
                while lieu in gameState["Position"]:
                    print(gray("Impossible, vous êtes déja sur ces coordonnées"))
                    lieu: str = input("Coordonnées de votre destination : ")
                if lieu in valeur_Carte.get("Chateau",""):
                    valeur=1
                    gameState["Position"]=lieu
                    gameState["Position"]=""
                elif lieu in valeur_Carte.get("Caserne",""):
                    valeur=2
                    gameState["Position"]=lieu
                    gameState["Lieu"]="Caserne de la Garde Royal"
                elif lieu in valeur_Carte.get("Apothicaire",""):
                    valeur=3
                    gameState["Position"]=lieu
                    gameState["Lieu"]="Apothicaire"
                elif lieu in valeur_Carte.get("Etales",""):
                    valeur=4
                    gameState["Position"]=lieu
                    gameState["Lieu"]="Etales"
                elif lieu in valeur_Carte.get("Forge",""):
                    valeur=5
                    gameState["Position"]=lieu
                    gameState["Lieu"]="Forge"
                elif lieu in valeur_Carte.get("Taverne",""):
                    valeur=6
                    gameState["Position"]=lieu
                    gameState["Lieu"]="Taverne"
                elif lieu in valeur_Carte.get("Receleur",""):
                    valeur=7
                    gameState["Position"]=lieu
                    gameState["Lieu"]="Receleur"
                elif lieu in valeur_Carte.get("Porte",""):
                    valeur=8
                    gameState["Position"]=lieu
                    gameState["Lieu"]="Porte"
                elif lieu in valeur_Carte.get("Plage",""):
                    valeur=9
                    gameState["Position"]=lieu
                    gameState["Lieu"]="Plage"
                elif lieu in valeur_Carte.get("Port",""):
                    valeur=9
                    gameState["Position"]=lieu
                    gameState["Port"]="Plage"        
                
                elif set(lieu).issubset("FGHIJK"):  #vérifie si la réponse du joueur dépasse le nombre de ligne, ex: JK (sachant que les lignes s'arrêtent à E)
                    print(gray("Destination inaccessible, changez"))
                elif set(lieu).issubset("ABCDEFGHIJK"): #vérifie si la réponse du joueur est dans la carte p
                    print(gray("Il n'y a aucune interaction avec votre destination, changez"))
                else:
                    print(gray("Choix invalide"))

            return valeur

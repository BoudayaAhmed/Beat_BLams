from OUTILS.interface import *
#Donnees du jeu : armes, boucliers, potions.
#Ce fichier ne contient que des dictionnaires (aucune fonction).
#Le menu, le combat et les potions vont tous chercher leurs valeurs ici.

# ========================================================================================================================   
#CLASSE: Héros run 1 - Returner run 2
classes: dict = {
        "1": {
            "nom de classe": "Héros",
            "force": 16,
            "vie": 14,
            "vie_max": 14,
            "bonus_degats": 0,
            "Rennomée":12,
            "PM":75,
            "Bénédiction": "Voie du héros",
            "inventaire": {
                "corps_a_corps": "hache de bataille",
                "distance": None,
                "bouclier": "bouclier en cuir",
                "soin": [],
                "objets": []
            }
        },
        "2": {
            "nom de classe": "Returner",
            "force": 14,
            "vie": 15,
            "vie_max": 15,
            "bonus_degats": 0,
            "Renomée":0,
            "PM":100,
            "Bénediction":"Retour à la mort",
            "inventaire": {
                "corps_a_corps": "epee longue",
                "distance": None,
                "bouclier": "ecu",
                "soin": [],
                "objets": []
            }
        }
    }

# ========================================================================================================================   
#OUITILS DE COMBAT
# Corps à corps --> nombre de degat
ARMES_CORPS_A_CORPS: dict = {
    "hache de bataille": 12,
    "epee longue": 7,
    "sabre": 9,
    "katana": 11,
    "dague": 3,
    "epee courte": 5,
    "hachette": 8,
    "marteau de guerre": 6,
    "la Lame du Serment":16,
    "Lame du Serment améliorée":20
}

# Armes a distance --> [degats, degats subis en moins]
ARMES_DISTANCE: dict = {
    "arc court": [5, 2],
    "arc long": [4, 3],
    "arbalete": [6, 1],
    "arbalete lourde": [8, 0]
}

# Boucliers --> degats subis en moins
BOUCLIERS: dict = {
    "bouclier en cuir": 3,
    "bouclier en bois": 5,
    "bouclier en fer": 9,
    "grand bouclier": 7,
    "ecu": 4
}
# ========================================================================================================================   
#ENNEMIE
# Ennemis --> caracteristiques
ENNEMIS: dict = {
    "Gobelin": {
        "nom": "Gobelin",
        "vie": 15,
        "force": 4,
    },
    "Ogre": {
        "nom": "Ogre",
        "vie": 30,
        "force": 7,
    },
    "BLams": {
        "nom": "BLams",
        "vie": 60,
        "force": 12,
       }
}

# ========================================================================================================================   
#POTION
# Potions de soin --> points de vie rendus
POTIONS_SOIN: dict = {
    "petite potion de soin": 3,
    "potion de soin": 6,
    "grande potion de soin": 10
}

# Potions de boost de degats --> % de degats en plus
POTIONS_BOOST: dict = {
    "potion de force": 10,
    "elixir de rage": 20
}

# ========================================================================================================================   
#CARTE

Velmoris: list=[["╔╔┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅╗╗"],
                ["┋┋",blue("░░░░░"),blue("░░░░░"),blue("░░░░░"),blue("░░░░░"),yellow_m("╭┈┈┈╮"),"  ⌂ ⌂"," ⌂ ⌂ ","⌂ ⌂ ⌂"," ⌂ ⌂ ","⌂ ⌂ ⌂"," ⌂ ⌂ ","┋┋"],
                ["┋┋",blue("░░░░░"),blue("░░░░░"),blue("░░░░░"),blue("░░░░░"),yellow_m("┊ C ┊"),brown("═════"),brown("══╦══"),brown("═════"),brown("══╦══"),brown("═════"),brown("══╦══"),"┋┋"],
                ["┋┋",blue("░░░░░"),blue("░░░░░"),blue("░░░░░"),blue("░░░░░"),yellow_m("╰┈┈┈╯"),"  ⌂ ⌂"," ⌂"+brown("║")+"⌂ ","⌂ ⌂ ⌂"," ⌂"+brown("║")+"⌂ ","⌂ ⌂ ⌂"," ⌂"+brown("║")+"⌂ ","┋┋"],
                ["┋┋",blue("░░░░░"),yellow_m("╭┈┈┈┈"),yellow_m("┈┈┈┈╮"),blue("░░░░░"),blue("░")+brown(" ╠══"),brown("═════"),brown("══╬══"),brown("═════"),brown("══╬══"),brown("═════"),brown("══╬══"),"┋┋"],
                ["┋┋",blue("░░░░░"),yellow_m("┊Chat"),yellow_m("eau ┊"),brown("═════"),brown("══╣")+"⌂ ","⌂ ⌂ ⌂"," ⌂"+brown("║")+"⌂ ","⌂ ⌂ ⌂"," ⌂"+brown("║")+"⌂ ","⌂ ⌂ ⌂"," ⌂"+brown("║")+"⌂ ","┋┋"],
                ["┋┋",blue("░░░░░"),yellow_m("╰┈┈┈┈"),yellow_m("┈┈┈┈╯"),blue("░░░░░"),blue("░░")+brown("╚╦═"),brown("═════"),brown("══╩═╦"),brown("═════"),brown("╦═╩══"),brown("═════"),brown("╦═╩══"),"┋┋"],
                ["┋┋",blue("░░░░░"),blue("░░░░░"),blue("░░░░░"),blue("░░░░░"),blue("░░░")+brown("║")+"⌂",yellow_m("╭┈┈┈╮"),"⌂ ⌂ "+brown("║"),yellow_m("╭┈┈┈╮"),brown("║")+"⌂ ⌂ ",yellow_m("╭┈┈┈╮"),brown("║")+" ⌂ ⌂","┋┋"],
                ["┋┋","    ⌂"," ⌂ ⌂ ",blue("░░░░░"),blue("░░░░░"),blue("░")+" ⌂"+brown("║")+"⌂",yellow_m("┊ A ┊"),"⌂ ⌂ "+brown("║"),yellow_m("┊ E ┊"),brown("║")+"⌂ ⌂ ",yellow_m("┊ F ┊"),brown("║")+" ⌂ ⌂","┋┋"],
                ["┋┋","     ","  ⌂"+brown("║")+"⌂"," "+blue("░░░░"),blue("░░░░")+" ","  ⌂"+brown("║")+"⌂",yellow_m("╰┈┈┈╯"),"⌂ ⌂ "+brown("║"),yellow_m("╰┈┈┈╯"),brown("║")+"⌂ ⌂ ",yellow_m("╰┈┈┈╯"),brown("║")+" ⌂ ⌂","┋┋"],
                ["┋┋",magenta("┌───┐"),"  ⌂"+brown("║")+"⌂","  "+blue("░░░"),blue("░░░░")+" ","⌂ ⌂"+brown("╠═"),brown("═════"),brown("════╬"),brown("═════"),brown("╬════"),brown("═════"),brown("╩════"),"┋┋"],
                ["┋┋",magenta("│ P │"),"  ⌂"+brown("║")+"⌂"," ⌂ "+blue("░░"),blue("░░░")+"  ","⌂ "+brown("╔╝")+"⌂"," ⌂ ⌂ ","⌂ ⌂ "+brown("║"),"⌂ ⌂ ⌂",brown("║")+"⌂ ⌂ ","⌂ ⌂ ⌂"," ⌂ ⌂ ","┋┋"],
                ["┋┋",magenta("│ P │"),brown("═══╬═"),brown("═════"),brown("═════"),brown("══╩══"),brown("═════"),brown("════╣"),"⌂ ⌂ ⌂",brown("║")+"⌂ ⌂ ","⌂ ⌂ ⌂"," ⌂ ⌂ ","┋┋"],
                ["┋┋",magenta("│ P │"),"   "+brown("║")+"⌂"," ⌂ ⌂ ",blue("░░░░░"),"  ⌂ ⌂"," ⌂ ⌂ ","⌂ ⌂ "+brown("║"),"⌂ ⌂ ⌂",brown("║")+"⌂ ⌂ ","⌂ ⌂ ⌂",yellow_m("╭┈┈┈╮"),"┋┋"],
                ["┋┋",magenta("│ P │"),"   "+brown("║")+"⌂"," ⌂ ⌂ ",blue("░░░░░"),"     ","   ⌂ ",brown("════╩"),brown("═════"),brown("╩════"),brown("═════"),yellow_m("┊ T ┊"),"┋┋"],
                ["┋┋",magenta("└───┘"),"  ⌂ ⌂"," ⌂ ⌂ "," "+blue("░░░░"),blue("░")+"     ","   ⌂"," ⌂ ⌂ ","⌂ ⌂ ⌂"," ⌂ ⌂ ","⌂ ⌂ ⌂",yellow_m("╰┈┈┈╯"),"┋┋"],
                ["╚╚┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅"+blue("░░░░░")+"┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅╝╝"],
                [gray("C : Caserne de la garde royale"),
                 gray("A : Apothicaire"),
                 gray("E : Étales"),
                 gray("F : Forge"),
                 gray("T : Taverne"),
                 gray("P : Porte de la ville")]]
valeur_Velmois: dict = {"Chateau":["BB","BC"],
                        "Caserne":["AE"],
                        "Apothicaire":["DF"],
                        "Etales":["DH"],
                        "Forge":["DJ"],
                        "Receleur":["EF"],
                        "Taverne":["EK"],
                        "Porte":["CA","EA"]}

  #┊ A ┊┊ B ┊┊ C ┊┊ D ┊┊ E ┊┊ F ┊┊ G ┊┊ H ┊┊ I ┊┊ J ┊┊ K ┊  
#╔╔┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅╗╗
#┋┋░░░░░░░░░░░░░░░░░░░░╭┈┈┈╮  ⌂ ⌂ ⌂ ⌂ ⌂ ⌂ ⌂ ⌂ ⌂ ⌂ ⌂ ⌂ ⌂ ⌂ ┋┋A
#┋┋░░░░░░░░░░░░░░░░░░░░┊ C ┊═══════╦═════════╦═════════╦══┋┋A
#┋┋░░░░░░░░░░░░░░░░░░░░╰┈┈┈╯  ⌂ ⌂ ⌂║⌂ ⌂ ⌂ ⌂ ⌂║⌂ ⌂ ⌂ ⌂ ⌂║⌂ ┋┋A
#┋┋░░░░░╭┈┈┈┈┈┈┈┈╮░░░░░░ ╠═════════╬═════════╬═════════╬══┋┋B
#┋┋░░░░░┊Chateau ┊═══════╣⌂ ⌂ ⌂ ⌂ ⌂║⌂ ⌂ ⌂ ⌂ ⌂║⌂ ⌂ ⌂ ⌂ ⌂║⌂ ┋┋B
#┋┋░░░░░╰┈┈┈┈┈┈┈┈╯░░░░░░░╚╦════════╩═╦═════╦═╩═══════╦═╩══┋┋B
#┋┋░░░░░░░░░░░░░░░░░░░░░░░║⌂╭┈┈┈╮⌂ ⌂ ║╭┈┈┈╮║⌂ ⌂ ╭┈┈┈╮║ ⌂ ⌂┋┋C
#┋┋    ⌂ ⌂ ⌂ ░░░░░░░░░░░ ⌂║⌂┊ A ┊⌂ ⌂ ║┊ E ┊║⌂ ⌂ ┊ F ┊║ ⌂ ⌂┋┋C
#┋┋       ⌂║⌂ ░░░░░░░░   ⌂║⌂╰┈┈┈╯⌂ ⌂ ║╰┈┈┈╯║⌂ ⌂ ╰┈┈┈╯║ ⌂ ⌂┋┋C
#┋┋┌───┐  ⌂║⌂  ░░░░░░░ ⌂ ⌂╠══════════╬═════╬═════════╩════┋┋D
#┋┋│ P │  ⌂║⌂ ⌂ ░░░░░  ⌂ ╔╝⌂ ⌂ ⌂ ⌂ ⌂ ║⌂ ⌂ ⌂║⌂ ⌂ ⌂ ⌂ ⌂ ⌂ ⌂ ┋┋D
#┋┋│ P │═══╬═════════════╩═══════════╣⌂ ⌂ ⌂║⌂ ⌂ ⌂ ⌂ ⌂ ⌂ ⌂ ┋┋D
#┋┋│ P │   ║⌂ ⌂ ⌂ ░░░░░  ⌂ ⌂ ⌂ ⌂ ⌂ ⌂ ║⌂ ⌂ ⌂║⌂ ⌂ ⌂ ⌂ ⌂╭┈┈┈╮┋┋E
#┋┋│ P │   ║⌂ ⌂ ⌂ ░░░░░        ⌂ ════╩═════╩═════════┊ T ┊┋┋E
#┋┋└───┘  ⌂ ⌂ ⌂ ⌂  ░░░░░       ⌂ ⌂ ⌂ ⌂ ⌂ ⌂ ⌂ ⌂ ⌂ ⌂ ⌂ ╰┈┈┈╯┋┋E
#╚╚┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅░░░░░┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅╝╝


Lymoris: list=[[blue("░░")+"                                                         "],
                [blue("░░"),blue("░░░░░"),blue("░░")+"   ","     ","     ","     ","     ","     ","     ","     ","     ","     ","  "],
                [blue("░░"),blue("░░░░░"),blue("░░░░░"),blue("░░")+"   ","     ","     ","     ","     ","     ","     ","     ","     ","  "],
                [blue("░░"),blue("░░░░░"),blue("░░░░░"),blue("░░░░")+" ","     ","     ","    "+brown("╔"),brown("═════"),brown("╗")+"    ","     ","     ","     ","  "],
                [blue("░░"),blue("░░░░░"),blue("░░░░░"),blue("░░░░")+" ","     ","     ","    "+brown("║"),yellow_m("╭┈┈┈╮"),brown("║")+"    ","     ","     ","     ","  "],
                [blue("░░"),blue("░░░░░"),blue("░░░░░"),blue("░░░░░"),blue("░")+"    ","     ",brown("╔══"),brown("═╣")+yellow_m("┊ F"),yellow_m(" ┊")+brown("╠══"),brown("═════"),brown("══╗")+"    ","     ","  "],
                [blue("░░"),blue("░░░░░"),blue("░░░░░"),blue("░░░░░"),blue("░░░")+"  ","     ",brown("║")+"⌂ ","⌂"+brown("║")+yellow_m("╰┈┈"),yellow_m("┈╯")+brown("║")+"⌂ ","⌂ ⌂ ⌂"," ⌂"+brown("║")+"    ","     ","  "],
                [blue("░░"),blue("░░░░░"),blue("░░░░░"),blue("░░░░░"),blue("░░░░░"),magenta("╭┈┈┈╮"),brown("║")+"⌂ ⌂"+brown("║")," ⌂ ⌂ ",brown("║")+"⌂ ⌂ ",yellow_m("╭┈┈┈╮"),brown("║")+"    ","     ","  "],
                [blue("░░"),blue("░░░░░"),blue("░░░░░"),blue("░░░░░"),blue("░░░░░"),magenta("┊ P ┊"),brown("║")+"⌂ ⌂"+brown("║")," ⌂ ⌂ ",brown("║")+"⌂ ⌂ ",yellow_m("┊ E ┊"),brown("║")+"    ","     ","  "],
                [blue("░░"),blue("░░░░░"),blue("░░░░░"),blue("░░░░░"),blue("░░░░░"),magenta("┊ P ┊"),brown("║")+"⌂ ⌂"+brown("║")," ⌂ ⌂ ",brown("║")+"⌂ ⌂ ",yellow_m("╰┈┈┈╯"),brown("║")+"    ","     ","  "],
                [blue("░░"),blue("░░░░░"),blue("░░░░░"),blue("░░░░░"),blue("░░░░░"),magenta("┊ P ┊"),brown("║")+"⌂ ⌂"+brown("║"),yellow_m("╭┈┈"),yellow_m("┈╮")+brown("║")+"⌂ ","⌂ ⌂ ⌂"," ⌂"+brown("║")+"    ","     ","  "],
                [blue("░░"),blue("░░░░░"),blue("░░░░░"),blue("░░░░░"),blue("░░░░░"),magenta("┊ P ┊"),brown("║")+"⌂ ⌂"+brown("║"),yellow_m("┊ A"),yellow_m(" ┊")+brown("╚══"),brown("═════"),brown("══╝")+"    ","     ","  "],
                [blue("░░"),blue("░░░░░"),blue("░░░░░"),blue("░░░░░"),blue("░░░░░"),magenta("╰┈┈┈╯"),brown("╚═╦═╝"),yellow_m("╰┈┈┈╯"),"     ","     ","     ","     ","  "],
                [blue("░░"),blue("░░░░░"),blue("░░░░░"),blue("░░░░░"),blue("░░░")+"  ",yellow_m("╭┈┈┈╮"),yellow_m("╭┈┈┈╮"),"     ","     ","     ","     ","     ","  "],
                [blue("░░"),blue("░░░░░"),blue("░░░░░"),blue("░░░░░"),blue("░░")+"   ",yellow_m("┊Plg┊"),yellow_m("┊ T ┊"),"     ","     ","     ","     ","     ","  "],
                [blue("░░"),blue("░░░░░"),blue("░░░░░"),blue("░░░░░"),blue("░░")+"   ",yellow_m("╰┈┈┈╯"),yellow_m("╰┈┈┈╯"),"     ","     ","     ","     ","     ","  "],
                [blue("░░░░░░░░░░░░░░░░░")+"                                          "],
                [gray("Plg : Plage"),
                 gray("A : Apothicaire"),
                 gray("E : Étales"),
                 gray("F : Forge"),
                 gray("T : Taverne"),
                 gray("P : Port de Lymoris")]]
valeur_Lymoris: dict = {"Apothicaire":["CG"],
                        "Etales":["DI"],
                        "Forge":["BG"],
                        "Taverne":["EF"],
                        "Port":["CE","DE"],
                        "Plage":["EE"] }

#    ┊ A ┊┊ B ┊┊ C ┊┊ D ┊┊ E ┊┊ F ┊┊ G ┊┊ H ┊┊ I ┊┊ J ┊┊ K ┊  
# #░░                                                         
#A#░░░░░░░                                                    
#A#░░░░░░░░░░                                                 
#A#░░░░░░░░░░░░░░                 ╔═════╗                     
#B#░░░░░░░░░░░░░░░░               ║╭┈┈┈╮║                     
#B#░░░░░░░░░░░░░░░░░░         ╔═══╣┊ F ┊╠═════════╗           
#B#░░░░░░░░░░░░░░░░░░░░       ║⌂ ⌂║╰┈┈┈╯║⌂ ⌂ ⌂ ⌂ ⌂║           
#C#░░░░░░░░░░░░░░░░░░░░░░╭┈┈┈╮║⌂ ⌂║ ⌂ ⌂ ║⌂ ⌂ ╭┈┈┈╮║           
#C#░░░░░░░░░░░░░░░░░░░░░░┊ P ┊║⌂ ⌂║ ⌂ ⌂ ║⌂ ⌂ ┊ E ┊║           
#C#░░░░░░░░░░░░░░░░░░░░░░┊ P ┊║⌂ ⌂║ ⌂ ⌂ ║⌂ ⌂ ╰┈┈┈╯║           
#D#░░░░░░░░░░░░░░░░░░░░░░┊ P ┊║⌂ ⌂║╭┈┈┈╮║⌂ ⌂ ⌂ ⌂ ⌂║           
#D#░░░░░░░░░░░░░░░░░░░░░░┊ P ┊║⌂ ⌂║┊ A ┊╚═════════╝           
#D#░░░░░░░░░░░░░░░░░░░░░░╰┈┈┈╯╚═╦═╝╰┈┈┈╯                    
#E#░░░░░░░░░░░░░░░░░░░░  ╭┈┈┈╮╭┈┈┈╮                         
#E#░░░░░░░░░░░░░░░░░░░   ┊Plg┊┊ T ┊                            
#E#░░░░░░░░░░░░░░░░░░░   ╰┈┈┈╯╰┈┈┈╯                         
# #░░░░░░░░░░░░░░░░░                                           


#╔╔┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅┅╗╗

#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#
#





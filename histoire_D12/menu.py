from OUTILS.interface import*
from OUTILS.donnees import*
#python moteur.py histoire_A12

def menu() -> dict:
    print(gray("Avant chaque dialogue:"+
               "\n"+gray("Pour afficher le dialogue, appuyez sur:"+blue(" entrée"))+
               "\n"+gray("Pour afficher le menu, écrivez sur:"+blue(" M/m ou ? ou menu")+gray(" (Choix valide avec les choix)"))))
    gameState = {
        "Nom":"Gaster", 
        "Nom de classe":"?",
        "Bénediction":"?",
        "Force": "?",
        "Vie":"?",
        "Vie max":0,    #pas affiché
        "Renommée":0,
        "PM":0,     
        "Armes corps à corps": "?",
        "Armes à distance":"?",
        "Boucliers": "?",
        "Bonus de dégâts":"?",
        "Potion":["?"],
        "Or":"?",
        "Inventaire": {"?"},
        "Recrue":["?"],
        "Lieu":"Cité D'or",
        "Ville":"",
        "Position":[],
        "Tuto déplacement":False,   #pas affiché
        "Tuto forgeron":False,      #pas affiché
        "Tuto apothicaire":False,   #pas affiché
        "Tuto receleur": False,     #pas affiché
        "Tuto etale":False,         #pas affiché
        "Quête caserne":False,      #pas affiché
        "animation":True,           #pas affiché
        "Port":False,               #pas affiché
        "Plage":False,              #pas affiché
        "Plage nettoyé":False,      #pas affiché
        "Forge Lymoris":False,      #pas affiché
        "Taverne Lymoris":False,    #pas affiché
    }
    return gameState
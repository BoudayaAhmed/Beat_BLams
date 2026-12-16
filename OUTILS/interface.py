import time
#========================================================================================================================
# ensemble des fonctions pour colorer les textes (red, green, yellow, blue, magenta, cyan)
def red(text):
    colored_text:str="\033[38;5;196m" + text + "\033[0m"
    return colored_text
def green(text):
    colored_text:str="\033[38;5;28m" + text + "\033[0m"
    return colored_text
def yellow(text):
    colored_text:str="\033[38;5;226m" + text + "\033[0m"
    return colored_text
def yellow_m(text):
    colored_text: str = "\033[38;5;229m" + text + "\033[0m"
    return colored_text
def blue(text):
    colored_text:str="\033[38;5;21m" + text + "\033[0m"
    return colored_text
def magenta(text):
    colored_text:str="\033[38;5;201m" + text + "\033[0m"
    return colored_text
def cyan(text):
    colored_text:str="\033[38;5;51m" + text + "\033[0m"
    return colored_text
def gray(text):
    colored_text:str="\033[38;5;245m" + text + "\033[0m"
    return colored_text
def brown(text):
    colored_text:str="\033[38;5;94m" + text + "\033[0m"
    return colored_text
def orange(text):
    colored_text:str="\033[38;5;208m" + text + "\033[0m"
    return colored_text
def gold(text):
    colored_text: str = "\033[38;5;220m" + text + "\033[0m"
    
    return colored_text
from .carte import affichage_carte

# ========================================================================================================================
#list avec les couleurs pour les utiliser dans les autres fonctions
colors: list = ["\033[38;5;196m", "\033[38;5;28m", "\033[38;5;226m", "\033[38;5;21m", "\033[38;5;201m", "\033[38;5;51m", "\033[38;5;245m", "\033[38;5;94m", "\033[38;5;208m", "\033[38;5;220m","\033[38;5;229m" ,"\033[0m"]

# ========================================================================================================================
# ensemble des listes de cadre
normal: tuple = ("┌", "─", "┐", "│", "┘", "└")
border_2: tuple = ("╔", "═", "╗", "║", "╝", "╚")
border_3: tuple = ("╔", "─", "╗", "│", "╝", "╚")
choix: tuple = (red("╔"), red("═"), red("╗"), red("║"),red("╝"),red("╚"))
ennemi: tuple = (red("┌"), red("─"), red("┐"), red("│"),red("┘"),red("└"))
narrateur: tuple = (gray("."),gray("-"),gray("."),gray("|"),gray("'"),gray("'"))
royal: tuple = (yellow("⚜"),yellow("─"),yellow("⚜"),yellow("│"),yellow("┘"),yellow("└"))
pensee: tuple = (blue("┌"),blue("─"),blue("┐"),blue("│"),blue("┘"),blue("└"))
remarque: tuple= (yellow("╔"),yellow("═"),yellow("╗"),yellow("║"),yellow("╝"),yellow("╚"))
marchand: tuple= (green("╔"), green("═"), green("╗"), green("║"), green("╝"), green("╚"))
heros: tuple= (gold("╔"), gold("═"), gold("╗"), gold("║"), gold("╝"), gold("╚"))
stat: tuple = (blue("╔"),blue("═"),blue("╗"),blue("║"),blue("╝"),blue("╚"))


# ========================================================================================================================
# fonction qui enlève des textes d'un len (pour les autres fonctions utilisant des textes colorés pour compter que le nbr de caractères visibles)
def len_visible(text: str, expression_to_remove: list=None):
    if expression_to_remove is None:
        expression_to_remove = []
    for word in expression_to_remove:
        text = text.replace(word, "")
    return len(text)

# ========================================================================================================================
# fonction qui affiche les statistiques que le joueur peut voir
def state (gameState:dict):
    max_character:int=80
    print(stat[0]+stat[1]*max_character+stat[2])
    print(stat[3] + blue(" Statistique") + " "*(max_character-12) + stat[3])
    print(stat[3] + stat[1]*max_character + stat[3])

#=========================== Nom
    print(stat[3]+blue("Nom")+" : "+ yellow(gameState["Nom"])+" "*(max_character-len("Nom")-len(gameState["Nom"])-3)+stat[3]) 

#=========================== Nom de classe
    if gameState["Nom de classe"] !="":
        print(stat[3]+blue("Nom de classe")+" : "+ yellow(gameState["Nom de classe"])+" "*(max_character-len("Nom de classe")-len(gameState["Nom de classe"])-3)+stat[3]) 
#=========================== Bénediction
    if gameState["Bénediction"] !="":
        print(stat[3]+blue("Bénediction")+" : "+ yellow(gameState["Bénediction"])+" "*(max_character-len("Bénediction")-len(gameState["Bénediction"])-3)+stat[3]) 

#=========================== Force
    print(stat[3]+blue("Force")+" : "+ yellow(str(gameState["Force"]))+" "*(max_character-len("Force")-len(str(gameState["Force"]))-3)+stat[3]) 

#=========================== Vie    
    print(stat[3]+blue("Vie")+" : "+ yellow(str(gameState["Vie"])+" / "+ str(gameState["Vie max"]))+" "*(max_character-len("Vie")-len(str(gameState["Vie"])+" / "+ str(gameState["Vie max"]))-3)+stat[3]) 

#=========================== Renommée    
    if gameState["Renommée"] !=0:
        print(stat[3]+blue("Renommée")+" : "+ yellow(str(gameState["Renommée"]))+" "*(max_character-len("Renommée")-len(str(gameState["Renommée"]))-3)+stat[3]) 

#=========================== POINTS MENTAUX
    if gameState["PM"] !=0:
        print(stat[3]+blue("PM")+" : "+ yellow(str(gameState["PM"]))+" "*(max_character-len("PM")-len(str(gameState["PM"]))-3)+stat[3])       

#=========================== Arme corps à corps    
    if gameState["Armes corps à corps"] !="":
        print(stat[3]+blue("Armes corps à corps")+" : "+ yellow(gameState["Armes corps à corps"])+" "*(max_character-len("Armes corps à corps")-len(gameState["Armes corps à corps"])-3)+stat[3]) 

#=========================== Arme à distance    
    if gameState["Armes à distance"] !="":
        print(stat[3]+blue("Armes à distance")+" : "+ yellow(gameState["Armes à distance"])+" "*(max_character-len("Armes à distance")-len(gameState["Armes à distance"])-3)+stat[3]) 

#=========================== Bouclier    
    if gameState["Boucliers"] !="":
        print(stat[3]+blue("Boucliers")+" : "+ yellow(gameState["Boucliers"])+" "*(max_character-len("Boucliers")-len(gameState["Boucliers"])-3)+stat[3]) 

#=========================== Bonus de dégâts
    if gameState["Bonus de dégâts"] !=0:
        print(stat[3]+blue("Bonus de dégâts")+" : "+ yellow(str(gameState["Bonus de dégâts"])+"%")+" "*(max_character-len("Bonus de dégâts")-len(str(gameState["Bonus de dégâts"]))-4)+stat[3]) 

#=========================== Potion   
    if gameState["Potion"] !={}:
        max_character: int = 80
        changed_text: str = ""
        current_line: str = "Potion :"
        #permet de couper le text en ligne faisant moins de 80 caractère
        for word in gameState["Potion"]:
            if current_line and len_visible(current_line,colors) + len_visible(word,colors) + 1 > max_character:
                changed_text += current_line + "\n"
                current_line = word
            else:
                if current_line:
                    current_line = current_line + " " + word
                else:
                    current_line = word
        changed_text += current_line
        # mettre "recrue" en bleu et le reste en jaune
        changed_text=changed_text+"\033[0m"
        changed_text=changed_text.replace("Potion",blue("Potion"))
        changed_text=changed_text.replace(":",":\033[38;5;226m")

        for line in changed_text.splitlines():
        
            print(stat[3]+line +" "*(max_character-len_visible(line,colors))+stat[3])
#=========================== Recrue
    if gameState["Recrue"] !=[]:
        max_character: int = 80
        changed_text: str = ""
        current_line: str = "Recrue :"
        #permet de couper le text en ligne faisant moins de 80 caractère
        for word in gameState["Recrue"]:
            if current_line and len_visible(current_line,colors) + len_visible(word,colors) + 1 > max_character:
                changed_text += current_line + "\n"
                current_line = word
            else:
                if current_line:
                    current_line = current_line + " " + word
                else:
                    current_line = word
        changed_text += current_line
        # mettre "recrue" en bleu et le reste en jaune
        changed_text=changed_text+"\033[0m"
        changed_text=changed_text.replace("Recrue",blue("Recrue"))
        changed_text=changed_text.replace(":",":\033[38;5;226m")

        for line in changed_text.splitlines():
        
            print(stat[3]+line +" "*(max_character-len_visible(line,colors))+stat[3]) 
    

    print(stat[5] + stat[1] * max_character + stat[4])

# ========================================================================================================================   
# fonction pour créer un cadre autour d'un texte qu'on anime selon un temps par caractère qu'on peut définir
def dialogue(gameState: dict, text: str = "\033[91m aucun text écrit \033[0m", border: tuple = normal, type_dialogue:str="",delay: float = 0.015,):

    max_character: int = 80
    #coupe le texte en ligne avec un nbr de caractère choisi et coupe que sur les espaces 
    changed_text: str = ""
    current_line: str = ""
    for word in text.split():
        if current_line and len_visible(current_line,colors) + len_visible(word,colors) + 1 > max_character:
            changed_text += current_line + "\n"
            current_line = word
        else:
            if current_line:
                current_line = current_line + " " + word
            else:
                current_line = word
    changed_text += current_line

    #Donne la possibilité de skip l'animation
    skip: str= input()
    if skip =="?" or skip =="M" or skip=="m" or skip=="menu":
        affichage_menu(gameState)

    if gameState["animation"]==True:
        if type_dialogue!="":
            print(border[0] + border[1]*(int(max_character/len_visible(border[1],colors)))+ border[2])
            print(border[3] + " "+type_dialogue + " "*(max_character-len_visible(type_dialogue,colors)-1) + border[3])
            print(border[3] + border[1]*(int(max_character/len_visible(border[1],colors))) + border[3])
        else:
            print(border[0] + border[1] *(int(max_character/len_visible(border[1],colors))) + border[2])
        #IA-----------------------------------------------------------------------------------------------
        for line in changed_text.splitlines():
            print(border[3], end="", flush=True)
            for char in line:
                print(char, end="", flush=True)
                time.sleep(delay)
            print(" " * (max_character - len_visible(line,colors)) + border[3], flush=True)
        #-------------------------------------------------------------------------------------------------
        print(border[5] + border[1] * (int(max_character/len_visible(border[1],colors))) + border[4])
    else:
        print(border[0] + border[1]*(int(max_character/len_visible(border[1],colors)))+ border[2])
        if type_dialogue != "":
            print(border[3] + " "+type_dialogue + " "*(max_character-len_visible(type_dialogue,colors)-1) + border[3])
            print(border[3] + border[1]*(int(max_character/len_visible(border[1],colors))) + border[3])
        for line in changed_text.splitlines():
            print(border[3]+line +" "*(max_character-len_visible(line,colors))+border[3])
        print(border[5] + border[1] * (int(max_character/len_visible(border[1],colors))) + border[4])

# ========================================================================================================================   
# interface du choix
def choix(gameState: dict, choix_donnes=None, message: str = "", delay: float = 0.025, border: tuple = choix):
    if choix_donnes is None:
        choix_donnes = [red("AUCUNE CHOIX")]
    max_character: int = 80
    # Deux colonnes de 40 caractères; les choix longs utilisent toute la largeur.
    lines: list = []
    if message.strip():
        message_line = ""
        for word in message.split():
            candidate = f"{message_line} {word}" if message_line else word
            if message_line and len_visible(candidate, colors) > max_character:
                lines.append(message_line)
                message_line = word
            else:
                message_line = candidate
        if message_line:
            lines.append(message_line)

    left_option: str = ""
    for number, choice in enumerate(choix_donnes, start=1):
        option: str = f"{number}. {choice}"
        if len_visible(choice, colors) > 40:
            if left_option:
                lines.append(left_option)
                left_option = ""
            words = option.split()
            wrapped_line = ""
            for word in words:
                candidate = f"{wrapped_line} {word}" if wrapped_line else word
                if wrapped_line and len_visible(candidate, colors) > max_character:
                    lines.append(wrapped_line)
                    wrapped_line = word
                else:
                    wrapped_line = candidate
            if wrapped_line:
                lines.append(wrapped_line)
        elif left_option:
            padding = " " * max(1, 40 - len_visible(left_option, colors))
            lines.append(left_option + padding + option)
            left_option = ""
        else:
            left_option = option
    if left_option:
        lines.append(left_option)

    # Affiche d'abord le cadre vide, puis anime les choix à l'intérieur.
       
    print(border[0] + border[1] * max_character + border[2])

    for _ in lines:
        print(border[3] + " " * max_character + border[3])
    print(border[5] + border[1] * max_character + border[4])

    # Remonte jusqu'à la première ligne intérieure pour l'afficher progressivement.
    print(f"\033[{len(lines) + 1}A\r", end="")
    for line in lines:
        print(border[3], end="", flush=True)
        for char in line:
            print(char, end="", flush=True)
            time.sleep(delay)
        for _ in range(max(0, max_character - len_visible(line, colors))):
            print(" ", end="", flush=True)
        print(border[3], flush=True)

    # Place l'invite sur la ligne suivant le cadre.
    print("\033[1B\r", end="", flush=True)

    prompt: str = "Quel est ton choix ? "
    while True:
        answer = input(prompt).strip()
        prompt = "Réessaie : "
        if answer =="?" or answer =="M" or answer=="m" or answer=="menu":
            affichage_menu(gameState)
        elif answer.lower() == "s":
            state(gameState)
        elif answer.isdigit() and 1 <= int(answer) <= len(choix_donnes):
            return int(answer)
        elif answer != "":
            print(f"Choisis un nombre entre 1 et {len(choix_donnes)}.")

# ========================================================================================================================
# fonction qui affiche le menu
def affichage_menu(gameState:dict):
    demande:str="jsp"
    print(red("╔")+red("═")*79+red("╗"),
                    "\n"+red("║")+ gray("Pour changer l'animation du text, appuyez sur:"+blue(" a/A"))+" "*29+red("║"),
                    "\n"+red("║")+ gray("Pour afficher vos statistiques, appuyez sur:"+blue(" s/S"))+" "*31+red("║"),
                    "\n"+red("║")+ gray("Pour afficher la carte, appuyez sur:"+blue(" c/C"))+" "*39+red("║"),
                    "\n"+red("║")+ gray("Pour reprendre, appuyez sur:"+blue(" entrée"))+" "*44+red("║"),
                    "\n"+red("╚")+red("═")*79+red("╝"),)
    while demande!="":
        demande: str= input("Votre commande :")
        #pour afficher les states
        if demande=="s" or demande=="S":
            state(gameState)
        #pour afficher la carte
        elif demande=="c" or demande=="C":
            affichage_carte(gameState,[],False)
        #pour enlever ou mettre l'animation des textes        
        elif demande=="a" or demande=="A":
            if gameState["animation"]==True:
                gameState["animation"]=False
            elif gameState["animation"]==False:
                gameState["animation"]=True
        elif demande !="":
            print(gray("Demande invalide, saisissez une autre"))



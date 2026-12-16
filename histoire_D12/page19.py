from OUTILS.boutique import acheter


def page19(gameState: dict) -> int:
    acheter(gameState, "apothicaire")
    res: int = 14
    return res

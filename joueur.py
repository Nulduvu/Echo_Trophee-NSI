# -- IMPORTER LES BIBLIOTHEQUE NECESSAIRE --
import pygame
import json

# -- IMPORTER NOS FONCTIONS EST VARIABLES DE NOS AUTRES FICHIER --
import constantes
import etats


# -- VARIABLES DU JOUEUR --
position_joueur: list[int] = etats.point_apparition.copy() # La position du joueur dans le labyrinthe
peut_bouger: bool = True # Vérifie si le joueur peut bouger

raison_mort: str = "suffocate" # La cause de la mort du joueur, permet d'afficher le bon message de mort
timer_reapparition: float = constantes.TEMP_DE_REAPPARITION # Le temps restant avant la réapparition du joueur
message_mort_police: pygame.Font = pygame.font.Font("assets/polices/PixelifySans-Regular.ttf", 90)
message_mort: pygame.Surface = message_mort_police.render("None", True, pygame.Color("#FFFFFF"))
message_mort_dest: tuple[float, float] = (constantes.TAILLE_FENETRE.x / 2 - message_mort.get_width() / 2, constantes.TAILLE_FENETRE.y / 2 - message_mort.get_height() / 2)
compteur_mort_texte_police: pygame.Font = pygame.font.Font("assets/polices/PixelifySans-Regular.ttf", 40)
compteur_mort_texte: pygame.Surface = compteur_mort_texte_police.render("nombre de mort : " + str(etats.compteur_morts), True, pygame.Color("#FFFFFF"))
compteur_mort_texte_dest: tuple[float, float] = (constantes.FENETRE.get_width() - compteur_mort_texte.get_width() - 10, constantes.FENETRE.get_height() - compteur_mort_texte.get_height())


# -- FONCTIONS DU JOUEUR --
# Sert à déplacer le joueur dans la direction donnée
def deplacer(direction: tuple[int, int]) -> None:
    global position_joueur

    if not _peut_y_aller(direction) or not peut_bouger:
        return

    position_joueur[0] += direction[0]
    position_joueur[1] += direction[1]

    return

# Sert à vérifier si le joueur peu aller dans la direction donnée
def _peut_y_aller(direction: tuple[int, int]) -> bool:
    if etats.labyrinthe[position_joueur[1] + direction[1]][position_joueur[0] + direction[0]] == constantes.CASE_MUR:
        return False

    return True

# Sert à vérifier la case sur laquelle se trouve le joueur et réagir en fonction
def verifier_la_case() -> None:
    if etats.labyrinthe[position_joueur[1]][position_joueur[0]] == constantes.CASE_MUR:
        tuer("asphyxie")
    elif etats.labyrinthe[position_joueur[1]][position_joueur[0]] == constantes.CASE_PIQUE:
        tuer("empalement")

    return

# Sert à tuer le joueur... explicite, je pense
def tuer(cause: str) -> None:
    global raison_mort, position_joueur, timer_reapparition, compteur_mort_texte, compteur_mort_texte_dest, message_mort, message_mort_dest

    raison_mort = cause
    position_joueur = etats.point_apparition.copy()
    timer_reapparition = 0
    etats.compteur_morts += 1

    compteur_mort_texte = compteur_mort_texte_police.render("nombre de mort : " + str(etats.compteur_morts), True, pygame.Color("#FFFFFF"))
    compteur_mort_texte_dest = (constantes.FENETRE.get_width() - compteur_mort_texte.get_width() - 10,
                                constantes.FENETRE.get_height() - compteur_mort_texte.get_height())

    with open("assets/langues/fr.json") as file:
        messages: dict = json.load(file)
        message_mort = message_mort_police.render(messages["mort." + raison_mort], True, pygame.Color("#FFFFFF"))
        message_mort_dest = (constantes.TAILLE_FENETRE.x / 2 - message_mort.get_width() / 2, constantes.TAILLE_FENETRE.y / 2 - message_mort.get_height() / 2)

    return

# Sert à faire réapparaitre le joueur
def reapparaitre(delta: float):
    global timer_reapparition, peut_bouger

    peut_bouger = True

    if timer_reapparition < constantes.TEMP_DE_REAPPARITION:
        timer_reapparition += delta
        peut_bouger = False

    return

# Sert à dessiner le joueur pour le debug
def _afficher_avatar() -> None:
    pygame.draw.rect(constantes.FENETRE, pygame.Color("#00FF00"), (position_joueur[0] * constantes.TAILLE_CASE, position_joueur[1] * constantes.TAILLE_CASE, constantes.TAILLE_CASE, constantes.TAILLE_CASE))

    return

# Sert à déssiner les murs autour du joueur
def _afficher_murs_proche() -> None:
    if peut_bouger:
        if etats.labyrinthe[position_joueur[1] - 1][position_joueur[0]] == constantes.CASE_MUR:
            pygame.draw.rect(constantes.FENETRE, pygame.Color("#FFFFFF"), (position_joueur[0] * constantes.TAILLE_CASE, position_joueur[1] * constantes.TAILLE_CASE - constantes.TAILLE_CASE / 4, constantes.TAILLE_CASE, constantes.TAILLE_CASE / 4))

        if etats.labyrinthe[position_joueur[1] + 1][position_joueur[0]] == constantes.CASE_MUR:
            pygame.draw.rect(constantes.FENETRE, pygame.Color("#FFFFFF"), (position_joueur[0] * constantes.TAILLE_CASE, position_joueur[1] * constantes.TAILLE_CASE + constantes.TAILLE_CASE, constantes.TAILLE_CASE, constantes.TAILLE_CASE / 4))

        if etats.labyrinthe[position_joueur[1]][position_joueur[0] - 1] == constantes.CASE_MUR:
            pygame.draw.rect(constantes.FENETRE, pygame.Color("#FFFFFF"), (position_joueur[0] * constantes.TAILLE_CASE - constantes.TAILLE_CASE / 4, position_joueur[1] * constantes.TAILLE_CASE, constantes.TAILLE_CASE / 4, constantes.TAILLE_CASE))

        if etats.labyrinthe[position_joueur[1]][position_joueur[0] + 1] == constantes.CASE_MUR:
            pygame.draw.rect(constantes.FENETRE, pygame.Color("#FFFFFF"), (position_joueur[0] * constantes.TAILLE_CASE + constantes.TAILLE_CASE, position_joueur[1] * constantes.TAILLE_CASE, constantes.TAILLE_CASE / 4, constantes.TAILLE_CASE))

    return

# Sert à déssiner le GUI
def _afficher_gui() -> None:
    if timer_reapparition < constantes.TEMP_DE_REAPPARITION:
        constantes.FENETRE.blit(message_mort, message_mort_dest)

    constantes.FENETRE.blit(compteur_mort_texte, compteur_mort_texte_dest)

    return

# Appelle toutes les fonctions de dessin du joueur
def afficher() -> None:
    #_afficher_avatar()
    _afficher_murs_proche()
    _afficher_gui()

    return

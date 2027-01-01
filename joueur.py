# -- IMPORTER LES BIBLIOTHEQUE NECESSAIRE --
import pygame
import json

# -- IMPORTER NOS FONCTIONS EST VARIABLES DE NOS AUTRES FICHIER --
import constantes
import etats


# -- VARIABLES DU JOUEUR --
position_joueur: list[int] = etats.point_apparition.copy() # La position du joueur dans le labyrinthe
peut_bouger: bool = True # Vérifie si le joueur peut bouger
timer_reapparition: float = constantes.TEMP_DE_REAPPARITION # Le temps restant avant la réapparition du joueur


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
    global position_joueur, timer_reapparition

    etats.raison_mort = cause
    position_joueur = etats.point_apparition.copy()
    timer_reapparition = 0
    etats.compteur_morts += 1

    with open("assets/langues/" + etats.langue + ".json") as file:
        textes: dict = json.load(file)

        etats.compteur_mort_texte = constantes.COMPTEUR_MORT_TEXTE_POLICE.render(textes["ui.compteur_mort"] + str(etats.compteur_morts), True, pygame.Color("#FFFFFF"))
        etats.compteur_mort_texte_dest = (constantes.FENETRE.get_width() - etats.compteur_mort_texte.get_width() - 10,
                                          constantes.FENETRE.get_height() - etats.compteur_mort_texte.get_height())

        etats.message_mort = constantes.MESSAGE_MORT_POLICE.render(textes["mort." + etats.raison_mort], True, pygame.Color("#FFFFFF"))
        etats.message_mort_dest = (constantes.TAILLE_FENETRE.x / 2 - etats.message_mort.get_width() / 2,
                                   constantes.TAILLE_FENETRE.y / 2 - etats.message_mort.get_height() / 2)

    return

# Sert à faire réapparaitre le joueur
def reapparaitre(delta: float):
    global timer_reapparition, peut_bouger

    if timer_reapparition < constantes.TEMP_DE_REAPPARITION:
        timer_reapparition += delta
        peut_bouger = False
        etats.joueur_mort = True
    else:
        peut_bouger = True
        etats.joueur_mort = False

    return

# Sert à dessiner le joueur pour le debug
def _afficher_avatar() -> None:
    pygame.draw.rect(constantes.FENETRE, pygame.Color("#00FF00"),
                     ((constantes.TAILLE_FENETRE.x / 2 - (constantes.TAILLE_CASE * 11) / 2) + position_joueur[0] * constantes.TAILLE_CASE,
                           (constantes.TAILLE_FENETRE.y / 2 - (constantes.TAILLE_CASE * 11) / 2) + position_joueur[1] * constantes.TAILLE_CASE,
                           constantes.TAILLE_CASE, constantes.TAILLE_CASE))

    return

# Sert à déssiner les murs autour du joueur
def _afficher_murs_proche() -> None:
    if peut_bouger:
        if etats.labyrinthe[position_joueur[1] - 1][position_joueur[0]] == constantes.CASE_MUR:
            pygame.draw.rect(constantes.FENETRE, pygame.Color("#FFFFFF"),
                             ((constantes.TAILLE_FENETRE.x / 2 - (constantes.TAILLE_CASE * 11) / 2) + (position_joueur[0] * constantes.TAILLE_CASE) - etats.camera.x,
                                   (constantes.TAILLE_FENETRE.y / 2 - (constantes.TAILLE_CASE * 11) / 2) + (position_joueur[1] * constantes.TAILLE_CASE - constantes.TAILLE_CASE / 4) - etats.camera.y,
                                   constantes.TAILLE_CASE, constantes.TAILLE_CASE / 4))

        if etats.labyrinthe[position_joueur[1] + 1][position_joueur[0]] == constantes.CASE_MUR:
            pygame.draw.rect(constantes.FENETRE, pygame.Color("#FFFFFF"),
                             ((constantes.TAILLE_FENETRE.x / 2 - (constantes.TAILLE_CASE * 11) / 2) + (position_joueur[0] * constantes.TAILLE_CASE) - etats.camera.x,
                                   (constantes.TAILLE_FENETRE.y / 2 - (constantes.TAILLE_CASE * 11) / 2) + (position_joueur[1] * constantes.TAILLE_CASE + constantes.TAILLE_CASE) - etats.camera.y,
                                   constantes.TAILLE_CASE, constantes.TAILLE_CASE / 4))

        if etats.labyrinthe[position_joueur[1]][position_joueur[0] - 1] == constantes.CASE_MUR:
            pygame.draw.rect(constantes.FENETRE, pygame.Color("#FFFFFF"),
                             ((constantes.TAILLE_FENETRE.x / 2 - (constantes.TAILLE_CASE * 11) / 2) + (position_joueur[0] * constantes.TAILLE_CASE - constantes.TAILLE_CASE / 4) - etats.camera.x,
                                   (constantes.TAILLE_FENETRE.y / 2 - (constantes.TAILLE_CASE * 11) / 2) + (position_joueur[1] * constantes.TAILLE_CASE) - etats.camera.y,
                                   constantes.TAILLE_CASE / 4, constantes.TAILLE_CASE))

        if etats.labyrinthe[position_joueur[1]][position_joueur[0] + 1] == constantes.CASE_MUR:
            pygame.draw.rect(constantes.FENETRE, pygame.Color("#FFFFFF"),
                             ((constantes.TAILLE_FENETRE.x / 2 - (constantes.TAILLE_CASE * 11) / 2) + (position_joueur[0] * constantes.TAILLE_CASE + constantes.TAILLE_CASE) - etats.camera.x,
                                   (constantes.TAILLE_FENETRE.y / 2 - (constantes.TAILLE_CASE * 11) / 2) + (position_joueur[1] * constantes.TAILLE_CASE) - etats.camera.y,
                                   constantes.TAILLE_CASE / 4, constantes.TAILLE_CASE))

    return

def deplacer_camera() -> None:
    etats.camera.x = (position_joueur[0] // 11) * (constantes.TAILLE_CASE * 11)
    etats.camera.y = (position_joueur[1] // 11) * (constantes.TAILLE_CASE * 11)

    return

# Appelle toutes les fonctions de dessin du joueur
def afficher() -> None:
    #_afficher_avatar()
    _afficher_murs_proche()

    return

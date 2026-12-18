# -- IMPORTER LES BIBLIOTHEQUE NECESSAIRE --
import pygame

# -- IMPORTER NOS FONCTIONS EST VARIABLES DE NOS AUTRES FICHIER --
import constantes
import etats


# -- FONCTIONS DU LABYRINTHE --
# Sert a déssiner le labyrinthe pour le debug
def afficher() -> None:
    for indice_ligne in range(len(etats.labyrinthe)):
        for indice_case in range(len(etats.labyrinthe[indice_ligne])):
            case = etats.labyrinthe[indice_ligne][indice_case]

            if case == constantes.CASE_MUR:
                pygame.draw.rect(constantes.FENETRE, pygame.Color("#000000"), (constantes.TAILLE_CASE * indice_case, constantes.TAILLE_CASE * indice_ligne, constantes.TAILLE_CASE, constantes.TAILLE_CASE))
            elif case == constantes.CASE_PIQUE:
                pygame.draw.rect(constantes.FENETRE, pygame.Color("#FF0000"), (constantes.TAILLE_CASE * indice_case, constantes.TAILLE_CASE * indice_ligne, constantes.TAILLE_CASE, constantes.TAILLE_CASE))

    return

# -- IMPORTER LES BIBLIOTHEQUE NECESSAIRE --
import pygame

# -- IMPORTER NOS FONCTIONS EST VARIABLES DE NOS AUTRES FICHIER --
import constants
import state


# -- FONCTIONS DU LABYRINTHE --
# Sert a déssiner le labyrinthe pour le debug
def draw() -> None:
    for line_index in range(len(state.maze)):
        for case_index in range(len(state.maze[line_index])):
            case = state.maze[line_index][case_index]

            if case == constants.WALL_CASE:
                pygame.draw.rect(constants.SCREEN, pygame.Color("#000000"), (state.case_size * case_index, state.case_size * line_index, state.case_size, state.case_size))
            elif case == constants.HOLE_CASE:
                pygame.draw.rect(constants.SCREEN, pygame.Color("#FF0000"), (state.case_size * case_index, state.case_size * line_index, state.case_size, state.case_size))

    return

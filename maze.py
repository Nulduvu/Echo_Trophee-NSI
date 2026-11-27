import pygame
from state import maze, SCREEN, CASE_SIZE
from state import WALL_CASE, HOLE_CASE, PRESURE_PLATE_CASE, BIG_PRESURE_PLATE_CASE


def maze_draw() -> None:
    line_nb: int = -1

    for line in maze:
        line_nb += 1
        case_nb: int = -1

        for case in line:
            case_nb += 1

            if case == WALL_CASE:
                pygame.draw.rect(SCREEN, pygame.Color("#000000"), (CASE_SIZE * case_nb, CASE_SIZE * line_nb, CASE_SIZE, CASE_SIZE))
            elif case == HOLE_CASE:
                pygame.draw.rect(SCREEN, pygame.Color("#FF0000"), (CASE_SIZE * case_nb, CASE_SIZE * line_nb, CASE_SIZE, CASE_SIZE))

    return


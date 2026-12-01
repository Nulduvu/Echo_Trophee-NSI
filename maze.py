import pygame
from state import maze, SCREEN, case_size
from state import WALL_CASE, HOLE_CASE, PRESURE_PLATE_CASE, BIG_PRESURE_PLATE_CASE


def maze_draw() -> None:
    line_nb: int = -1

    for line in maze:
        line_nb += 1
        case_nb: int = -1

        for case in line:
            case_nb += 1

            if case == WALL_CASE:
                pygame.draw.rect(SCREEN, pygame.Color("#000000"), (case_size * case_nb, case_size * line_nb, case_size, case_size))
            elif case == HOLE_CASE:
                pygame.draw.rect(SCREEN, pygame.Color("#FF0000"), (case_size * case_nb, case_size * line_nb, case_size, case_size))

    return


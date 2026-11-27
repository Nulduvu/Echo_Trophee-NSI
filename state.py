import pygame
import json


SCREEN_SIZE: pygame.Vector2 = pygame.Vector2(640, 360)
SCREEN: pygame.Surface = pygame.display.set_mode(SCREEN_SIZE, pygame.FULLSCREEN | pygame.SCALED)
BACKGROUND_COLOR: pygame.Color = pygame.Color("#000000")
CLOCK: pygame.time.Clock = pygame.time.Clock()

level: dict = json.load(open("assets/level1.json", "r+"))
maze: list[list[int]] = level["maze"]

CASE_SIZE: int = 32

# nos constantes de nos différents types de case dans notre labyrinthine
EMPTY_CASE: int = 0
WALL_CASE: int = 1
HOLE_CASE: int = 2
PRESURE_PLATE_CASE: int = 3
BIG_PRESURE_PLATE_CASE: int = 4

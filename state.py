import pygame
import json


SCREEN_SIZE: pygame.Vector2 = pygame.Vector2(1920, 1080)
SCREEN: pygame.Surface = pygame.display.set_mode(SCREEN_SIZE, pygame.FULLSCREEN | pygame.SCALED)
BACKGROUND_COLOR: pygame.Color = pygame.Color("#000000")
CLOCK: pygame.time.Clock = pygame.time.Clock()

DEATH_DURATION: float = 1.0

level: dict = json.load(open("assets/level1.json", "r+"))
level_name: str = level["name"]
maze: list[list[int]] = level["maze"]
spawn_point: list[int] = level["spawn_point"]
end_point: list[int] = level["end_point"]
case_size: int = level["case_size"]

death_counter: int = 0

# nos constantes de nos différents types de case dans notre labyrinthine
EMPTY_CASE: int = 0
WALL_CASE: int = 1
HOLE_CASE: int = 2
PRESURE_PLATE_CASE: int = 3
BIG_PRESURE_PLATE_CASE: int = 4

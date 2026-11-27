import pygame
import json
from state import SCREEN, maze, CASE_SIZE, HOLE_CASE
from state import WALL_CASE


player_pos: list[int] = [0, 1]

def player_move(direction: tuple[int, int]) -> None:
    if not _can_go_there(direction):
        return

    player_pos[0] += direction[0]
    player_pos[1] += direction[1]

    return

# on vérifie si le joueur peu aller par là, si oui, on renvoie True
def _can_go_there(direction: tuple[int, int]) -> bool:
    if maze[player_pos[1] + direction[1]][player_pos[0] + direction[0]] == WALL_CASE:
        return False

    return True

def player_touch_wall() -> None:
    if maze[player_pos[1] - 1][player_pos[0]] == WALL_CASE:
        pygame.draw.rect(SCREEN, pygame.Color("#FFFFFF"), (player_pos[0] * CASE_SIZE, player_pos[1] * CASE_SIZE - CASE_SIZE / 4, CASE_SIZE, CASE_SIZE / 4))

    if maze[player_pos[1] + 1][player_pos[0]] == WALL_CASE:
        pygame.draw.rect(SCREEN, pygame.Color("#FFFFFF"), (player_pos[0] * CASE_SIZE, player_pos[1] * CASE_SIZE + CASE_SIZE, CASE_SIZE, CASE_SIZE / 4))

    if maze[player_pos[1]][player_pos[0] - 1] == WALL_CASE:
        pygame.draw.rect(SCREEN, pygame.Color("#FFFFFF"), (player_pos[0] * CASE_SIZE - CASE_SIZE / 4, player_pos[1] * CASE_SIZE, CASE_SIZE / 4, CASE_SIZE))

    if maze[player_pos[1]][player_pos[0] + 1] == WALL_CASE:
        pygame.draw.rect(SCREEN, pygame.Color("#FFFFFF"), (player_pos[0] * CASE_SIZE + CASE_SIZE, player_pos[1] * CASE_SIZE, CASE_SIZE / 4, CASE_SIZE))

    return

def player_check_standing_case():
    death = json.load(open("assets/death_message.json"))

    if maze[player_pos[1]][player_pos[0]] == WALL_CASE:
        text = pygame.font.SysFont("Arial", 40).render(death["suffocate"], True, pygame.Color("#FFFFFF"))
        SCREEN.blit(text, (10, 10))
    elif maze[player_pos[1]][player_pos[0]] == HOLE_CASE:
        text = pygame.font.SysFont("Arial", 40).render(death["fall"], True, pygame.Color("#FFFFFF"))
        SCREEN.blit(text, (10, 10))

def player_draw() -> None:
    pygame.draw.rect(SCREEN, pygame.Color("#00FF00"), (player_pos[0] * CASE_SIZE, player_pos[1] * CASE_SIZE, CASE_SIZE, CASE_SIZE))

    return
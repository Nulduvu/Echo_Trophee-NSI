import pygame
import json
from state import SCREEN, DEATH_DURATION, maze, case_size, spawn_point, HOLE_CASE
from state import WALL_CASE


player_pos: list[int] = spawn_point.copy() # important le .copy() ducoup...
death_cause: str = "suffocate"
death_cooldown: float = 0.0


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
        pygame.draw.rect(SCREEN, pygame.Color("#FFFFFF"), (player_pos[0] * case_size, player_pos[1] * case_size - case_size / 4, case_size, case_size / 4))

    if maze[player_pos[1] + 1][player_pos[0]] == WALL_CASE:
        pygame.draw.rect(SCREEN, pygame.Color("#FFFFFF"), (player_pos[0] * case_size, player_pos[1] * case_size + case_size, case_size, case_size / 4))

    if maze[player_pos[1]][player_pos[0] - 1] == WALL_CASE:
        pygame.draw.rect(SCREEN, pygame.Color("#FFFFFF"), (player_pos[0] * case_size - case_size / 4, player_pos[1] * case_size, case_size / 4, case_size))

    if maze[player_pos[1]][player_pos[0] + 1] == WALL_CASE:
        pygame.draw.rect(SCREEN, pygame.Color("#FFFFFF"), (player_pos[0] * case_size + case_size, player_pos[1] * case_size, case_size / 4, case_size))

    return

def player_check_standing_case():
    global death_cause

    if maze[player_pos[1]][player_pos[0]] == WALL_CASE:
        death_cause = "suffocate"
        player_kill()
    elif maze[player_pos[1]][player_pos[0]] == HOLE_CASE:
        death_cause = "suffocate"
        player_kill()

    return

def player_kill():
    global player_pos, death_cooldown

    player_pos = spawn_point.copy()
    death_cooldown = 0

    return

def player_respawn(delta: float):
    global death_cooldown
    death_message = json.load(open("assets/death_message.json"))

    if death_cooldown < DEATH_DURATION:
        death_cooldown += delta

        text = pygame.font.SysFont("Arial", 40).render(death_message[death_cause], True, pygame.Color("#FFFFFF"))
        SCREEN.blit(text, (10, 10))

    return

def player_draw() -> None:
    pygame.draw.rect(SCREEN, pygame.Color("#00FF00"), (player_pos[0] * case_size, player_pos[1] * case_size, case_size, case_size))

    return
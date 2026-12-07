import pygame
import json
import state


player_pos: list[int] = state.spawn_point.copy() # important le .copy() ducoup...
can_move: bool = True
death_cause: str = "suffocate"
death_cooldown: float = 1.0


def player_move(direction: tuple[int, int]) -> None:
    if not _can_go_there(direction) or not can_move:
        return

    player_pos[0] += direction[0]
    player_pos[1] += direction[1]

    return

# on vérifie si le joueur peu aller par là, si oui, on renvoie True
def _can_go_there(direction: tuple[int, int]) -> bool:
    if state.maze[player_pos[1] + direction[1]][player_pos[0] + direction[0]] == state.WALL_CASE:
        return False

    return True

def player_touch_wall() -> None:
    if can_move:
        if state.maze[player_pos[1] - 1][player_pos[0]] == state.WALL_CASE:
            pygame.draw.rect(state.SCREEN, pygame.Color("#FFFFFF"), (player_pos[0] * state.case_size, player_pos[1] * state.case_size - state.case_size / 4, state.case_size, state.case_size / 4))

        if state.maze[player_pos[1] + 1][player_pos[0]] == state.WALL_CASE:
            pygame.draw.rect(state.SCREEN, pygame.Color("#FFFFFF"), (player_pos[0] * state.case_size, player_pos[1] * state.case_size + state.case_size, state.case_size, state.case_size / 4))

        if state.maze[player_pos[1]][player_pos[0] - 1] == state.WALL_CASE:
            pygame.draw.rect(state.SCREEN, pygame.Color("#FFFFFF"), (player_pos[0] * state.case_size - state.case_size / 4, player_pos[1] * state.case_size, state.case_size / 4, state.case_size))

        if state.maze[player_pos[1]][player_pos[0] + 1] == state.WALL_CASE:
            pygame.draw.rect(state.SCREEN, pygame.Color("#FFFFFF"), (player_pos[0] * state.case_size + state.case_size, player_pos[1] * state.case_size, state.case_size / 4, state.case_size))

    return

def player_check_standing_case():
    global death_cause

    if state.maze[player_pos[1]][player_pos[0]] == state.WALL_CASE:
        death_cause = "suffocate"
        player_kill()
    elif state.maze[player_pos[1]][player_pos[0]] == state.HOLE_CASE:
        death_cause = "fall"
        player_kill()

    return

def player_kill():
    global player_pos, death_cooldown

    player_pos = state.spawn_point.copy()
    death_cooldown = 0
    state.death_counter += 1

    return

def player_respawn(delta: float):
    global death_cooldown, can_move
    death_message = json.load(open("assets/death_message.json"))

    can_move = True

    if death_cooldown < state.DEATH_DURATION:
        death_cooldown += delta
        can_move = False

        text = pygame.font.Font("assets/fonts/PixelifySans-Regular.ttf", 90).render(death_message[death_cause], True, pygame.Color("#FFFFFF"))
        text_position: tuple[float, float] = (state.SCREEN_SIZE.x / 2 - text.get_width() / 2, state.SCREEN_SIZE.y / 2 - text.get_height() / 2)
        state.SCREEN.blit(text, text_position)

    return

def player_draw() -> None:
    pygame.draw.rect(state.SCREEN, pygame.Color("#00FF00"), (player_pos[0] * state.case_size, player_pos[1] * state.case_size, state.case_size, state.case_size))

    return
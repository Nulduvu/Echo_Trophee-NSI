# -- IMPORTER LES BIBLIOTHEQUE NECESSAIRE --
import pygame
import json

# -- IMPORTER NOS FONCTIONS EST VARIABLES DE NOS AUTRES FICHIER --
import constants
import state


# -- VARIABLES DU JOUEUR --
player_pos: list[int] = state.spawn_point.copy() # La position du joueur dans le labyrinthe
can_move: bool = True # Vérifie si le joueur peut bouger

death_cause: str = "suffocate" # La cause de la mort du joueur, permet d'afficher le bon message de mort
death_cooldown: float = 1.0 # Le temps restant avant la réapparition du joueur
death_text_font: pygame.Font = pygame.font.Font("assets/fonts/PixelifySans-Regular.ttf", 90)
death_text: pygame.Surface = death_text_font.render("None", True, pygame.Color("#FFFFFF"))
death_text_dest: tuple[float, float] = (constants.SCREEN_SIZE.x / 2 - death_text.get_width() / 2, constants.SCREEN_SIZE.y / 2 - death_text.get_height() / 2)
death_counter_text_font: pygame.Font = pygame.font.Font("assets/fonts/PixelifySans-Regular.ttf", 40)
death_counter_text: pygame.Surface = death_counter_text_font.render("nombre de mort : " + str(state.death_counter), True, pygame.Color("#FFFFFF"))
death_counter_text_dest: tuple[float, float] = (constants.SCREEN.get_width() - death_counter_text.get_width() - 10, constants.SCREEN.get_height() - death_counter_text.get_height())


# -- FONCTIONS DU JOUEUR --
# Sert à déplacer le joueur dans la direction donnée
def move(direction: tuple[int, int]) -> None:
    if not _can_go_there(direction) or not can_move:
        return

    player_pos[0] += direction[0]
    player_pos[1] += direction[1]

    return

# Sert à vérifier si le joueur peu aller dans la direction donnée
def _can_go_there(direction: tuple[int, int]) -> bool:
    if state.maze[player_pos[1] + direction[1]][player_pos[0] + direction[0]] == constants.WALL_CASE:
        return False

    return True

# Sert à vérifier la case sur laquelle se trouve le joueur et réagir en fonction
def check_standing_case() -> None:
    global death_cause

    if state.maze[player_pos[1]][player_pos[0]] == constants.WALL_CASE:
        kill("suffocate")
    elif state.maze[player_pos[1]][player_pos[0]] == constants.HOLE_CASE:
        kill("fall")

    return

# Sert à tuer le joueur... explicite, je pense
def kill(cause: str) -> None:
    global player_pos, death_cause, death_cooldown, death_text, death_text_dest, death_counter_text, death_counter_text_dest

    death_cause = cause
    player_pos = state.spawn_point.copy()
    death_cooldown = 0
    state.death_counter += 1

    death_counter_text = death_counter_text_font.render("nombre de mort : " + str(state.death_counter), True, pygame.Color("#FFFFFF"))
    death_counter_text_dest = (constants.SCREEN.get_width() - death_counter_text.get_width() - 10,
                                                    constants.SCREEN.get_height() - death_counter_text.get_height())

    with open("assets/langs/fr.json") as file:
        messages: dict = json.load(file)
        death_text = death_text_font.render(messages["death." + death_cause], True, pygame.Color("#FFFFFF"))
        death_text_dest = (constants.SCREEN_SIZE.x / 2 - death_text.get_width() / 2, constants.SCREEN_SIZE.y / 2 - death_text.get_height() / 2)

    return

# Sert à faire réapparaitre le joueur
def respawn(delta: float):
    global death_cooldown, can_move

    can_move = True

    if death_cooldown < constants.DEATH_DURATION:
        death_cooldown += delta
        can_move = False

    return

# Sert à dessiner le joueur pour le debug
def _draw_character() -> None:
    pygame.draw.rect(constants.SCREEN, pygame.Color("#00FF00"), (player_pos[0] * state.case_size, player_pos[1] * state.case_size, state.case_size, state.case_size))

    return

# Sert à déssiner les murs autour du joueur
def _draw_touched_wall() -> None:
    if can_move:
        if state.maze[player_pos[1] - 1][player_pos[0]] == constants.WALL_CASE:
            pygame.draw.rect(constants.SCREEN, pygame.Color("#FFFFFF"), (player_pos[0] * state.case_size, player_pos[1] * state.case_size - state.case_size / 4, state.case_size, state.case_size / 4))

        if state.maze[player_pos[1] + 1][player_pos[0]] == constants.WALL_CASE:
            pygame.draw.rect(constants.SCREEN, pygame.Color("#FFFFFF"), (player_pos[0] * state.case_size, player_pos[1] * state.case_size + state.case_size, state.case_size, state.case_size / 4))

        if state.maze[player_pos[1]][player_pos[0] - 1] == constants.WALL_CASE:
            pygame.draw.rect(constants.SCREEN, pygame.Color("#FFFFFF"), (player_pos[0] * state.case_size - state.case_size / 4, player_pos[1] * state.case_size, state.case_size / 4, state.case_size))

        if state.maze[player_pos[1]][player_pos[0] + 1] == constants.WALL_CASE:
            pygame.draw.rect(constants.SCREEN, pygame.Color("#FFFFFF"), (player_pos[0] * state.case_size + state.case_size, player_pos[1] * state.case_size, state.case_size / 4, state.case_size))

    return

# Sert à déssiner le GUI
def _draw_gui() -> None:
    if death_cooldown < constants.DEATH_DURATION:
        constants.SCREEN.blit(death_text, death_text_dest)

    constants.SCREEN.blit(death_counter_text, death_counter_text_dest)

    return

# Appelle toutes les fonctions de dessin du joueur
def draw() -> None:
    _draw_character()
    _draw_touched_wall()
    _draw_gui()

    return

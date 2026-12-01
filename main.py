# les deux bibliothèques qu'on a besoins, pygame pour tout et asyncio pour que ça marche sur une version web
import asyncio
import pygame

pygame.init()

# on récupère nos fonctions est variable depuis les autres fichiers du projet
from state import SCREEN, BACKGROUND_COLOR, CLOCK
from maze import maze_draw
from player import player_draw, player_move, player_touch_wall, player_check_standing_case, player_respawn


async def main():
    is_running: bool = True

    while is_running:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                is_running = False
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_ESCAPE:
                    is_running = False

        delta: float = CLOCK.tick(60) / 1000
        print(delta)
        print(CLOCK.get_fps())

        await asyncio.sleep(0)

        SCREEN.fill(BACKGROUND_COLOR)

        # pour désiner les murs, ca sert a rien ducoup...
        # maze_draw()

        key_state = pygame.key.get_just_pressed()
        direction: tuple[int, int] = (key_state[pygame.K_RIGHT] - key_state[pygame.K_LEFT], key_state[pygame.K_DOWN] - key_state[pygame.K_UP])

        player_move(direction)
        player_touch_wall()
        player_check_standing_case()
        player_respawn(delta)

        # ligne pour désiner le joueur, uniquement pour le débug
        # player_draw()

        pygame.display.flip()

    pygame.quit()

# on lance la boucle principale avec asyncio pour que ça marche sur le web
asyncio.run(main())

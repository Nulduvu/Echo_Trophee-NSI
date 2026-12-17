# -- IMPORTER LES BIBLIOTHEQUE NECESSAIRE --
import asyncio # Asyncio ne sert que pour faire fonctionner la bibliothèque Pygbag
import pygame

# Initialisé tous les modules de pygame, sinon ça crash
pygame.init()

# -- IMPORTER NOS FONCTIONS EST VARIABLES DE NOS AUTRES FICHIER --
import constants # Les constantes du projet
import state # Les variables globales au projet
import maze # Les fonctions/variables relatives au labyrinthe
import player # Les fonctions/variables relatives au joueur


# La boucle principale, on en fait une fonction asynchrone pour faire fonctionner la bibliothèque Pygbag
async def main():
    is_running: bool = True # Vérifie si le jeu doit continuer de tourner

    while is_running:
        # On récupère tous les évènements de pygame, comme les touche appuyé ou les clique de souris
        for event in pygame.event.get():
            # Si le joueur ferme la fenêtre du jeu
            if event.type == pygame.QUIT:
                is_running = False
            # Si le joueur appuie sur une touche du clavier
            if event.type == pygame.KEYDOWN:
                # Si le joueur appuie sur échap
                if event.key == pygame.K_ESCAPE:
                    is_running = False

        # Le temps en milliseconde entre chaque frame, sert à compter une durée par exemple
        delta: float = constants.CLOCK.tick(60) / 1000
        print(delta)
        print(constants.CLOCK.get_fps())

        await asyncio.sleep(0) # Ca ne fait rien, c'est juste pour la bibliothèque Pygbag

        # Début de la frame, on commence par remplir tout l'écran en noir
        constants.SCREEN.fill(constants.BACKGROUND_COLOR)

        # Pour désiner les murs et pièges, ca sert a rien ducoup... sauf pour le debug !
        # maze.draw()

        # Récupérer toute les touche du clavier tout juste appuyé
        key_state = pygame.key.get_just_pressed()
        # Calculer la direction vers laquelle se déplace le joueur
        direction: tuple[int, int] = (key_state[pygame.K_RIGHT] - key_state[pygame.K_LEFT], key_state[pygame.K_DOWN] - key_state[pygame.K_UP])

        player.move(direction) # Déplacer le joueur dans la direction choisie
        player.draw() # Afficher les murs autour du joueur et le gui
        player.check_standing_case() # Activé les pièges qui nécessitent la presence du joueur
        player.respawn(delta) # Faire réapparaitre le joueur s'il est mort

        pygame.display.flip() # Fin de la frame, on met a jour l'écran pour afficher tout ce qu'on a changé

    pygame.quit() # Fermé Pygame une fois le jeu fermé

# -- LANCEMENT DU JEU --
asyncio.run(main()) # C'est encore pour faire fonctionner Pygbag

# -- IMPORTER LES BIBLIOTHEQUE NECESSAIRE --
import pygame


# -- LES CONSTANTES DE PYGAME --
# La taille de la fenêtre de jeu, 1920 par 1080 pixels... la taille de l'écran en gros...
SCREEN_SIZE: pygame.Vector2 = pygame.Vector2(1920, 1080)

# La fenêtre elle-même, on lui donne la taille au-dessus (SCREEN_SIZE) puis on la met en plein écran.
SCREEN: pygame.Surface = pygame.display.set_mode(SCREEN_SIZE, pygame.FULLSCREEN | pygame.SCALED)

# La couleur du fond... noir puisqu'on est aveugle certes, mais ont peu la changer en blanc pour debug.
BACKGROUND_COLOR: pygame.Color = pygame.Color("#000000")

# L'horloge pygame... un peu complex à expliquer en une ligne, mais ça permet d'avoir le temps en gros.
CLOCK: pygame.time.Clock = pygame.time.Clock()


# -- LES CONSTANTES DU JOUEUR --
# c'est le temps que prend le joueur à réapparaitre... oui le nom n'est pas clair, je sais ¯\(OuO)/¯
DEATH_DURATION: float = 1.0


# -- LES CONSTANTES DU NIVEAU --
# Ouais ce sont les constantes qui représentent chaque type de case.
# Au lieu de faire case == 0 on utilise ça... j'ai vraiment besoin de dire chaque truc ?
EMPTY_CASE: int = 0 # Case vide, on peut marcher dessus.
WALL_CASE: int = 1 # Un mur... on peut pas marcher dessus... logique, je pense.
HOLE_CASE: int = 2 # Un trou... on peut pas marcher dessus non plus... mais là, on meurt en prime.
PRESURE_PLATE_CASE: int = 3 # quand on marche dessus, on a un certain temp pour bouger avant de tomber.
BIG_PRESURE_PLATE_CASE: int = 4 # comme au-dessus, mais 9 case tombent aux lieux d'une seule.

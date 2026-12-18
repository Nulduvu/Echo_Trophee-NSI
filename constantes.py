# -- IMPORTER LES BIBLIOTHEQUE NECESSAIRE --
import pygame


# -- LES CONSTANTES DE PYGAME --
# La taille de la fenêtre de jeu, 1920 par 1080 pixels... la taille de l'écran en gros...
TAILLE_FENETRE: pygame.Vector2 = pygame.Vector2(1920, 1080)

# La fenêtre elle-même, on lui donne la taille au-dessus (TAILLE_FENETRE) puis on la met en plein écran.
FENETRE: pygame.Surface = pygame.display.set_mode(TAILLE_FENETRE, pygame.FULLSCREEN | pygame.SCALED)

# La couleur du fond... noir puisqu'on est aveugle certes, mais ont peu la changer en blanc pour debug.
COULEUR_FOND: pygame.Color = pygame.Color("#000000")

# L'horloge pygame... un peu complex à expliquer en une ligne, mais ça permet d'avoir le temps en gros.
HORLOGE: pygame.time.Clock = pygame.time.Clock()


# -- LES CONSTANTES DU JOUEUR --
# c'est le temps que prend le joueur à réapparaitre... oui le nom n'est pas clair, je sais ¯\(OuO)/¯
TEMP_DE_REAPPARITION: float = 2.0
MESSAGE_MORT_POLICE: pygame.Font = pygame.font.Font("assets/polices/PixelifySans-Regular.ttf", 90)
COMPTEUR_MORT_TEXTE_POLICE: pygame.Font = pygame.font.Font("assets/polices/PixelifySans-Regular.ttf", 40)


# -- LES CONSTANTES DU NIVEAU --
# Ouais ce sont les constantes qui représentent chaque type de case.
# Au lieu de faire case == 0 on utilise ça... j'ai vraiment besoin de dire chaque truc ?
TAILLE_CASE: int = 98
CASE_VIDE: int = 0 # Case vide, on peut marcher dessus.
CASE_MUR: int = 1 # Un mur... on ne peut pas marcher dessus... logique, je pense.
CASE_PIQUE: int = 2 # Des piques, ça fait mal quand on marche dessus
CASE_PORTE: int = 3 # Une porte fermée, il faut une clé pour passer
CASE_CLE: int = 4 # Une clé, pour ouvrir les porte fermée

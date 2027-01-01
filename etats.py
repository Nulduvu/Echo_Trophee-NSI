# -- IMPORTER LES BIBLIOTHEQUE NECESSAIRE --
import json
import pygame

import constantes


# -- AUTRE VARIABLES --
camera: pygame.Vector2 = pygame.Vector2(0, 0)
langue: str = "fr"

# -- LES VARIABLES DU NIVEAU --
with open("assets/niveaux/niveau_0.json", "r+") as fichier_niveau:
    # Le niveau actuel, on le charge depuis un fichier .json. Il contient toutes les infos du niveau.
    niveau: dict = json.load(fichier_niveau)

    niveau_nom: str = niveau["nom"]
    # Le labyrinthe en luit même, pas besoins d'expliquer plus, ce sont les murs et les pièges...
    labyrinthe: list[list[int]] = niveau["labyrinthe"]
    # Le point d'apparition du niveau, la ou le joueur commence et réapparait après la mort
    point_apparition: list[int] = niveau["point_apparition"]
    # La fin du niveau, si le joueur l'atteint, on passe au niveau suivant.
    sortie: list[int] = niveau["sortie"]

# -- LES VARIABLES DU JOUEUR --
joueur_mort: bool = False # Vérifie si le joueur est actuellement mort
compteur_morts: int = 0 # Un compteur de mort pour compter les morts... ouais...
raison_mort: str = "suffocate" # La cause de la mort du joueur, permet d'afficher le bon message de mort
# Message de mort, doit s'afficher quand le joueur meurt
message_mort: pygame.Surface = constantes.MESSAGE_MORT_POLICE.render("None", True, pygame.Color("#FFFFFF"))
# Destination ou le message de mort doit s'afficher, c'est le milieu de l'écran
message_mort_dest: tuple[float, float] = (constantes.TAILLE_FENETRE.x / 2 - message_mort.get_width() / 2,
                                          constantes.TAILLE_FENETRE.y / 2 - message_mort.get_height() / 2)

with open("assets/langues/" + langue + ".json") as fichier_langues:
    textes: dict = json.load(fichier_langues)
    # Compteur de morts, compte le nombre de morts du joueur
    compteur_mort_texte: pygame.Surface = constantes.COMPTEUR_MORT_TEXTE_POLICE.render(textes["ui.compteur_mort"] + str(compteur_morts), True, pygame.Color("#FFFFFF"))
    # Destination ou le compteur de mort doit s'afficher, en bas à droite de l'écran
    compteur_mort_texte_dest: tuple[float, float] = (constantes.FENETRE.get_width() - compteur_mort_texte.get_width() - 10,
                                                 constantes.FENETRE.get_height() - compteur_mort_texte.get_height())

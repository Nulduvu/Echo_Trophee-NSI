# -- IMPORTER LES BIBLIOTHEQUE NECESSAIRE --
import json


# -- LES VARIABLES DU NIVEAU --
# Le niveau actuel, on le charge depuis un fichier .json. Il contient toutes les infos du niveau.
level: dict = json.load(open("assets/levels/level_0.json", "r+"))
# Le nom du niveau, pour l'afficher et donné un indice sur ce qui attend le joueur
level_name: str = level["name"]
# Le labyrinthe en luit même, pas besoins d'expliquer plus, ce sont les murs et les pièges...
maze: list[list[int]] = level["maze"]
# Le point d'apparition du niveau, la ou le joueur commence et réapparait après la mort
spawn_point: list[int] = level["spawn_point"]
# La fin du niveau, si le joueur l'atteint, on passe au niveau suivant.
end_point: list[int] = level["end_point"]
# la taille des cases pour le niveau, pour les niveaux plus grand pour éviter de sortir de l'écran
case_size: int = level["case_size"]

# -- LES VARIABLES DU JOUEUR --
# Un compteur de mort pour compter les morts... ouais...
death_counter: int = 0

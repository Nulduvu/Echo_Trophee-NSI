# -- IMPORTER LES BIBLIOTHEQUE NECESSAIRE --
import json


# -- LES VARIABLES DU NIVEAU --
# Le niveau actuel, on le charge depuis un fichier .json. Il contient toutes les infos du niveau.
niveau: dict = json.load(open("assets/niveaux/niveau_0.json", "r+"))
# Le nom du niveau, pour l'afficher et donné un indice sur ce qui attend le joueur
niveau_nom: str = niveau["nom"]
# Le labyrinthe en luit même, pas besoins d'expliquer plus, ce sont les murs et les pièges...
labyrinthe: list[list[int]] = niveau["labyrinthe"]
# Le point d'apparition du niveau, la ou le joueur commence et réapparait après la mort
point_apparition: list[int] = niveau["point_apparition"]
# La fin du niveau, si le joueur l'atteint, on passe au niveau suivant.
sortie: list[int] = niveau["sortie"]

# -- LES VARIABLES DU JOUEUR --
# Un compteur de mort pour compter les morts... ouais...
compteur_morts: int = 0

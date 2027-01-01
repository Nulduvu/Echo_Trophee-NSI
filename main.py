# -- IMPORTER LES BIBLIOTHEQUE NECESSAIRE --
import asyncio # Asyncio ne sert que pour faire fonctionner la bibliothèque Pygbag
import pygame

# Initialisé tous les modules de pygame, sinon ça crash
pygame.init()

# -- IMPORTER NOS FONCTIONS EST VARIABLES DE NOS AUTRES FICHIER --
import constantes # Les constantes du projet
import etats # Les variables globales au projet
import labyrinthe # Les fonctions/variables relatives au labyrinthe
import joueur # Les fonctions/variables relatives au joueur
import gui # l'interface graphique du jeu


# La boucle principale, on en fait une fonction asynchrone pour faire fonctionner la bibliothèque Pygbag
async def main():
    jeu_en_cour: bool = True # Vérifie si le jeu doit continuer de tourner

    while jeu_en_cour:
        # On récupère tous les évènements de pygame, comme les touche appuyé ou les clique de souris
        for event in pygame.event.get():
            # Si le joueur ferme la fenêtre du jeu
            if event.type == pygame.QUIT:
                jeu_en_cour = False
            # Si le joueur appuie sur une touche du clavier
            if event.type == pygame.KEYDOWN:
                # Si le joueur appuie sur échap
                if event.key == pygame.K_ESCAPE:
                    jeu_en_cour = False

        # Le temps en milliseconde entre chaque frame, sert à compter une durée par exemple
        delta: float = constantes.HORLOGE.tick(60) / 1000
        print(delta)
        print(constantes.HORLOGE.get_fps())

        await asyncio.sleep(0) # Ca ne fait rien, c'est juste pour la bibliothèque Pygbag

        # Début de la frame, on commence par remplir tout l'écran en noir
        constantes.FENETRE.fill(constantes.COULEUR_FOND)

        # Pour désiner les murs et pièges, ca sert a rien ducoup... sauf pour le debug !
        # labyrinthe.afficher()

        # Récupérer toute les touche du clavier tout juste appuyé
        etats_touche = pygame.key.get_just_pressed()
        # Calculer la direction vers laquelle se déplace le joueur
        direction: tuple[int, int] = (etats_touche[pygame.K_RIGHT] - etats_touche[pygame.K_LEFT], etats_touche[pygame.K_DOWN] - etats_touche[pygame.K_UP])

        joueur.deplacer(direction) # Déplacer le joueur dans la direction choisie
        joueur.deplacer_camera()
        joueur.afficher() # Afficher les murs autour du joueur et le gui
        joueur.verifier_la_case() # Activé les pièges qui nécessitent la presence du joueur
        joueur.reapparaitre(delta) # Faire réapparaitre le joueur s'il est mort

        gui.afficher() # afficher l'interface graphique du jeu

        pygame.display.flip() # Fin de la frame, on met a jour l'écran pour afficher tout ce qu'on a changé

    pygame.quit() # Fermé Pygame une fois le jeu fermé

# -- LANCEMENT DU JEU --
asyncio.run(main()) # C'est encore pour faire fonctionner Pygbag

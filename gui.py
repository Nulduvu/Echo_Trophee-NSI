import constantes
import etats


def _afficher_message_mort():
    if etats.joueur_mort:
        constantes.FENETRE.blit(etats.message_mort, etats.message_mort_dest)

    return

def _afficher_compteur_morts():
    constantes.FENETRE.blit(etats.compteur_mort_texte, etats.compteur_mort_texte_dest)

    return

def afficher():
    _afficher_message_mort()
    _afficher_compteur_morts()

    return
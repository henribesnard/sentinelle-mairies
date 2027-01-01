"""Point d'extension des commandes de `sentinelle`.

Chaque module de ce paquet qui expose une fonction `enregistrer(commandes)` est découvert
par `sentinelle.cli`. La fonction déclare ses sous-commandes :

    def enregistrer(commandes: Commandes) -> None:
        parseur = commandes.ajouter("travailleur", "Exécute les travaux de fond.", executer)
        parseur.add_argument("--une-fois", action="store_true")

    def executer(arguments: argparse.Namespace) -> int:
        ...
        return 0

On ajoute un fichier ici ; on ne modifie pas `cli.py`.
"""

import argparse
from collections.abc import Callable

Executeur = Callable[[argparse.Namespace], int | None]
"""Fonction lancée par une sous-commande ; renvoie le code de sortie (None vaut 0)."""


class Commandes:
    """Registre des sous-commandes, remis à chaque fonction `enregistrer`."""

    def __init__(self, sous_parseurs: "argparse._SubParsersAction[argparse.ArgumentParser]"):
        self._sous_parseurs = sous_parseurs

    def ajouter(self, nom: str, aide: str, executer: Executeur) -> argparse.ArgumentParser:
        """Déclare la sous-commande `nom` et renvoie son parseur pour ses options."""
        parseur = self._sous_parseurs.add_parser(nom, help=aide, description=aide)
        parseur.set_defaults(_executer=executer)
        return parseur

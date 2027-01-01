"""Commande `sentinelle` : découvre les sous-commandes de `sentinelle.commandes`."""

import argparse
import sys
from collections.abc import Sequence

import sentinelle
from sentinelle.commandes import Commandes
from sentinelle.decouverte import importer_modules

PAQUET_COMMANDES = "sentinelle.commandes"


def construire_parseur() -> argparse.ArgumentParser:
    """Parseur principal, avec une sous-commande par commande enregistrée."""
    parseur = argparse.ArgumentParser(
        prog="sentinelle",
        description="Sentinelle des mairies : commandes d'exploitation du serveur.",
    )
    parseur.add_argument("--version", action="version", version=sentinelle.__version__)
    sous_parseurs = parseur.add_subparsers(title="commandes", metavar="COMMANDE")
    commandes = Commandes(sous_parseurs)
    for module in importer_modules(PAQUET_COMMANDES):
        enregistrer = getattr(module, "enregistrer", None)
        if callable(enregistrer):
            enregistrer(commandes)
    return parseur


def main(arguments: Sequence[str] | None = None) -> int:
    """Point d'entrée de la commande `sentinelle`."""
    parseur = construire_parseur()
    espace = parseur.parse_args(arguments)
    executer = getattr(espace, "_executer", None)
    if executer is None:
        parseur.print_help(sys.stderr)
        return 2
    code = executer(espace)
    return int(code or 0)


if __name__ == "__main__":
    sys.exit(main())

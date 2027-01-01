"""Point d'extension des routes.

Chaque module de ce paquet qui expose un `router` (`fastapi.APIRouter`) est monté
automatiquement sous le préfixe `/api` par `sentinelle.api.application.create_app`.
On ajoute un fichier ici ; on ne modifie pas l'application.
"""

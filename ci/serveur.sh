#!/usr/bin/env bash
# Vérifications du serveur : format, lint, typage et tests, avec une base PostgreSQL
# lancée par `docker run`. Se lance depuis la racine du dépôt : `bash ci/serveur.sh`.
# Écrit le rapport JUnit `junit/serveur.xml`.
#
# Sans Docker, les tests marqués `base` sont sautés ; mais si CI=true, l'absence de Docker
# est une erreur : la CI ne saute jamais ces tests.
set -euo pipefail

racine="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
image_postgres="${SENTINELLE_IMAGE_POSTGRES:-postgres:17}"

docker_disponible() {
  command -v docker >/dev/null 2>&1 && docker info >/dev/null 2>&1
}

if docker_disponible; then
  avec_base=1
elif [ "${CI:-}" = "true" ]; then
  echo "ci/serveur.sh : Docker est indisponible alors que CI=true ;" \
    "les tests marqués « base » ne peuvent pas être sautés en CI." >&2
  exit 1
else
  avec_base=0
  echo "ci/serveur.sh : Docker indisponible, les tests marqués « base » seront sautés." >&2
fi

conteneur=""
arreter_postgres() {
  if [ -n "$conteneur" ]; then
    docker rm -f "$conteneur" >/dev/null 2>&1 || true
  fi
}
trap arreter_postgres EXIT

mkdir -p "$racine/junit"
cd "$racine/serveur"

uv sync --locked
uv run ruff format --check .
uv run ruff check .
uv run mypy

if [ "$avec_base" = 1 ]; then
  # Mot de passe jetable, propre à ce lancement ; jamais affiché.
  mot_de_passe="$(od -An -N16 -tx1 /dev/urandom | tr -d ' \n')"
  # Port de l'hôte choisi par Docker parmi les ports libres, sur 127.0.0.1 seulement.
  conteneur="$(docker run -d --rm \
    -e POSTGRES_PASSWORD="$mot_de_passe" \
    -p 127.0.0.1::5432 \
    "$image_postgres")"
  port="$(docker port "$conteneur" 5432/tcp | head -n 1 | sed 's/.*://')"

  # Attente par TCP : pendant l'initialisation, le serveur temporaire n'écoute que sur le
  # socket local, si bien que seul le vrai serveur répond ici.
  pret=0
  for _ in $(seq 1 60); do
    if docker exec "$conteneur" pg_isready -q -h 127.0.0.1 -U postgres; then
      pret=1
      break
    fi
    sleep 1
  done
  if [ "$pret" != 1 ]; then
    echo "ci/serveur.sh : PostgreSQL n'a pas répondu en 60 secondes." >&2
    docker logs "$conteneur" >&2 || true
    exit 1
  fi
  export SENTINELLE_BASE_DE_DONNEES_URL_TEST="postgresql+psycopg://postgres:${mot_de_passe}@127.0.0.1:${port}/postgres"
fi

uv run pytest --junitxml="$racine/junit/serveur.xml" -o junit_suite_name=serveur

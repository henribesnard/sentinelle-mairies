"""Fixtures de base de données fournies aux sessions suivantes (tests marqués `base`)."""

import pytest
from sqlalchemy import Engine, create_engine, inspect, text
from sqlalchemy.orm import Session


@pytest.mark.base
def test_session_base_annule_meme_ce_qui_est_valide(
    session_base: Session, moteur_base: Engine
) -> None:
    session_base.execute(text("CREATE TABLE essai_annulation (id integer)"))
    session_base.commit()
    assert session_base.execute(text("SELECT count(*) FROM essai_annulation")).scalar_one() == 0
    # Une autre connexion ne voit pas la table : la transaction englobante n'est pas validée.
    assert "essai_annulation" not in inspect(moteur_base).get_table_names()


@pytest.mark.base
def test_base_vide_ne_contient_aucune_table(base_vide: str) -> None:
    moteur = create_engine(base_vide)
    try:
        assert inspect(moteur).get_table_names() == []
    finally:
        moteur.dispose()

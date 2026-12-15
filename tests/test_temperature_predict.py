"""Tests du modele temperature (Equipe A)."""
import json

import pytest

from src.temperature.predict import MODEL_DIR, REQUIRED, predict

PAYLOAD = {
    "wsavg": 0.3,
    "rhavg": 64.38,
    "rs": 63.0,
    "prcp": 4.2,
    "date": "2025-01-01",
}


def test_artefacts_existent():
    assert (MODEL_DIR / "model.joblib").exists()
    assert (MODEL_DIR / "metadata.json").exists()


def test_format_de_la_reponse():
    result = predict(PAYLOAD)

    assert set(result.keys()) == {
        "tavg", "unit", "expected_error", "model_version", "warnings"
    }
    assert isinstance(result["tavg"], float)
    assert isinstance(result["unit"], str)
    assert isinstance(result["expected_error"], float)
    assert isinstance(result["warnings"], list)


def test_valeurs_reproductibles():
    assert predict(PAYLOAD) == predict(PAYLOAD)


def test_avertissement_hors_plage():
    payload = dict(PAYLOAD, rhavg=150)
    result = predict(payload)

    assert any("rhavg" in w for w in result["warnings"])


def test_erreur_sur_champ_manquant():
    for field in REQUIRED:
        incomplete = {k: v for k, v in PAYLOAD.items() if k != field}
        with pytest.raises(ValueError):
            predict(incomplete)


def test_metadata_contient_les_champs_du_contrat():
    metadata = json.loads((MODEL_DIR / "metadata.json").read_text(encoding="utf-8"))

    for key in ("name", "task", "version", "features", "input_ranges",
                "metrics", "trained_on", "tested_on"):
        assert key in metadata
    assert metadata["task"] == "regression"

"""Prediction de pluie a partir d'un payload d'un seul jour.

Exemple :
    from src.rain.predict import predict
    predict({"rhavg": 85, "rhmin": 65, "rs": 70,
                "tmax": 16, "tmin": 9, "wsmax": 3.5,
                "date": "2026-01-15"})
"""
import json
from functools import lru_cache

import joblib
import numpy as np

from src.common.data import ROOT
from src.rain.features import (
    RAW_FEATURES,
    REQUIRED,
    SEASON_FEATURES,
    build_payload_row,
)

MODEL_DIR = ROOT / "models" / "rain"


def sigmoid(z):
    return 1 / (1 + np.exp(-z))


@lru_cache(maxsize=1)
def _load():
    artefact = joblib.load(MODEL_DIR / "model.joblib")
    metadata = json.loads((MODEL_DIR / "metadata.json").read_text())
    return artefact, metadata


def predict(payload: dict) -> dict:
    """Retourne {"rain": bool, "probability": float}."""
    missing = [k for k in REQUIRED if k not in payload]
    if missing:
        raise ValueError(f"Champs manquants : {missing}")

    artefact, metadata = _load()

    # securite : l'ordre des variables ne doit pas avoir change
    if artefact["features"] != metadata["features"]:
        raise RuntimeError("Ordre des features incoherent entre modele et metadata")

    row = build_payload_row(payload)
    X = np.hstack((
        artefact["scaler"].transform(row[RAW_FEATURES]),
        row[SEASON_FEATURES].to_numpy(dtype=float),
        np.ones((1, 1)),  # colonne de biais, comme a l'entrainement
    ))
    probability = round(float(sigmoid(X @ artefact["theta"])[0, 0]), 4)
    threshold = float(metadata["threshold"])

    return {
        "rain": bool(probability >= threshold),
        "probability": probability,
    }

"""Prédiction de la température moyenne à partir d'un dictionnaire d'entrées.

Exemple :
    from src.temperature.predict import predict
    predict({"wsavg": 0.3, "rhavg": 64.38, "rs": 63.0, "prcp": 4.2, "date": "2025-01-01"})
"""
import json
from functools import lru_cache

import joblib
import numpy as np
import pandas as pd

from src.common.data import ROOT
from src.common.seasonal import season_values

MODEL_DIR = ROOT / "models" / "temperature"
REQUIRED = ["wsavg", "rhavg", "rs", "prcp", "date"]


# input = {
#     "wsavg":12,
#     "rhavg":23,
#     "rs":2,
#     "prcp":223,
#     "date":"12-12-2027"
# } 

@lru_cache(maxsize=1)
def _load():
    artefact = joblib.load(MODEL_DIR / "model.joblib")
    metadata = json.loads((MODEL_DIR / "metadata.json").read_text())
    return artefact, metadata


def predict(payload: dict) -> dict:
    missing = [k for k in REQUIRED if k not in payload]
    if missing:
        raise ValueError(f"Champs manquants : {missing}")

    artefact, metadata = _load()
    raw_names = artefact["raw_features"]

    # variables brutes -> standardisées (même scaler qu'à l'entraînement)
    raw = pd.DataFrame([[float(payload[c]) for c in raw_names ]], columns=raw_names)
    raw_scaled = artefact["scaler"].transform(raw)

    # saison calculée depuis la date (même fonction qu'à l'entraînement)
    season = np.array([season_values(payload["date"])])

    X = np.hstack((raw_scaled, season, np.ones((1, 1))))  # + colonne du biais
    tavg = float((X @ artefact["theta"])[0, 0])

    # avertissement si une valeur sort de la plage d'entraînement
    warnings = [
        f"{c} = {payload[c]} hors de la plage d'entraînement "
        f"[{r['min']}, {r['max']}]"
        for c, r in metadata["input_ranges"].items()
        if not r["min"] <= float(payload[c]) <= r["max"]
    ]
    
    return {
        "tavg": round(tavg, 2),
        "unit": metadata["unit"],
        "expected_error": metadata["metrics"]["mae"],
        "model_version": metadata["version"],
        "warnings": warnings,
    }
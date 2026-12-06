"""Definition des variables du modele rain (un seul endroit, train ET predict).

Lancer depuis la racine du projet.
"""
import pandas as pd

from src.common.seasonal import add_season, season_values

LABEL = "rain"
LABEL_THRESHOLD = 0.2
LABEL_DEFINITION = "prcp > 0.2 mm"

# L'ordre compte : il doit etre le meme dans train, predict et metadata.json.
RAW_FEATURES = ["rhavg", "rhmin", "rs", "dtr", "wsmax"]
SEASON_FEATURES = ["doy_sin", "doy_cos"]
FEATURES = RAW_FEATURES + SEASON_FEATURES

# Champs que l'API doit envoyer. dtr et la saison sont calcules ci-dessous.
# prcp n'est PAS un champ : c'est la cible.
PAYLOAD_FIELDS = ["rhavg", "rhmin", "rs", "tmax", "tmin", "wsmax"]
REQUIRED = PAYLOAD_FIELDS + ["date"]

UNITS = {
    "rhavg": "%",
    "rhmin": "%",
    "rs": "W/m2",
    "tmax": "deg C",
    "tmin": "deg C",
    "wsmax": "m/s",
}


def build_features(df: pd.DataFrame) -> pd.DataFrame:
    """Ajoute saison et dtr, calcule le label, garde date + variables + label.

    `prcp` sert uniquement a fabriquer le label : il n'est jamais une variable.
    """
    df = add_season(df)
    df["dtr"] = df["tmax"] - df["tmin"]
    df[LABEL] = (df["prcp"] > LABEL_THRESHOLD).astype(int)
    cols = ["date"] + FEATURES + [LABEL]
    return df[cols].dropna().reset_index(drop=True)


def build_payload_row(payload: dict) -> pd.DataFrame:
    """Construit la ligne de prediction dans l'ordre exact de FEATURES."""
    row = {
        "rhavg": float(payload["rhavg"]),
        "rhmin": float(payload["rhmin"]),
        "rs": float(payload["rs"]),
        "dtr": float(payload["tmax"]) - float(payload["tmin"]),
        "wsmax": float(payload["wsmax"]),
    }
    sin, cos = season_values(payload["date"])
    row["doy_sin"], row["doy_cos"] = sin, cos
    return pd.DataFrame([[row[c] for c in FEATURES]], columns=FEATURES)

"""
    Chargement, nettoyage et découpage des données (partagé par les deux modèles).
"""

from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
RAW_PATH = ROOT / "data" / "raw" / "BERKANE_daily_qc_gapfilled.csv"

# Date de coupure par défaut : entraînement avant, test à partir de cette date
SPLIT_DATE = "2025-01-01"


def load_raw(path=RAW_PATH) -> pd.DataFrame:
    """Lit le CSV brut (ne le modifie jamais)."""
    return pd.read_csv(path)


def clean(df: pd.DataFrame) -> pd.DataFrame:
    """Convertit la date et trie les lignes dans l'ordre chronologique."""
    df = df.copy()
    df["date"] = pd.to_datetime(df["date"])
    return df.sort_values("date").reset_index(drop=True)


def time_split(df: pd.DataFrame, split_date: str = SPLIT_DATE):
    """Découpage temporel : train = avant split_date, test = à partir de split_date."""
    train = df[df["date"] < split_date]
    test = df[df["date"] >= split_date]
    return train, test
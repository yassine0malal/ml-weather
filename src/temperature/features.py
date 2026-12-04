"""Définition des variables du modèle de température (un seul endroit, utilisé par train ET predict)."""
import pandas as pd

from src.common.seasonal import add_season

TARGET = "tavg"
RAW_FEATURES = ["wsavg", "rhavg", "rs", "prcp"]   # sont standardisées
SEASON_FEATURES = ["doy_sin", "doy_cos"]          # déjà entre -1 et 1, non standardisées
FEATURES = RAW_FEATURES + SEASON_FEATURES         # l'ordre compte !


def build_features(df: pd.DataFrame) -> pd.DataFrame:
    """Ajoute la saison puis garde date, variables et cible (sans valeurs manquantes)."""
    df = add_season(df)
    cols = ["date"] + FEATURES + [TARGET]
    return df[cols].dropna().reset_index(drop=True)
"""Variables saisonnières : position dans l'année sur un cercle (sin / cos)."""
import numpy as np
import pandas as pd

YEAR_LENGTH = 365.25


def season_values(date) -> tuple[float, float]:
    """Retourne (doy_sin, doy_cos) pour une seule date."""
    doy = pd.Timestamp(date).dayofyear
    angle = 2 * np.pi * doy / YEAR_LENGTH
    return float(np.sin(angle)), float(np.cos(angle))


def add_season(df: pd.DataFrame, date_col: str = "date") -> pd.DataFrame:
    """Ajoute les colonnes doy_sin et doy_cos à un DataFrame."""
    df = df.copy()
    doy = pd.to_datetime(df[date_col]).dt.dayofyear
    angle = 2 * np.pi * doy / YEAR_LENGTH
    
    df["doy_sin"] = np.sin(angle)
    df["doy_cos"] = np.cos(angle)
    return df
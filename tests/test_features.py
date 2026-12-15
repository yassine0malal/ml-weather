"""Tests des functions de features partagees par les deux modeles."""
import pandas as pd

from src.common.data import clean, load_raw
from src.common.seasonal import add_season, season_values
from src.rain.features import (
    FEATURES as RAIN_FEATURES,
    LABEL_DEFINITION,
    build_features as build_rain_features,
    build_payload_row,
)
from src.temperature.features import (
    FEATURES as TEMP_FEATURES,
    TARGET,
    build_features as build_temp_features,
)


def test_add_season_ajoute_les_deux_colonnes():
    df = pd.DataFrame({"date": ["2025-01-01", "2025-07-01"]})
    out = add_season(df)

    assert "doy_sin" in out.columns and "doy_cos" in out.columns
    assert out["doy_sin"].between(-1, 1).all()
    assert out["doy_cos"].between(-1, 1).all()
    assert "date" in df.columns  # la fonction ne modifie pas l'entree


def test_season_values_coherente_avec_add_season():
    sin, cos = season_values("2025-01-01")
    assert -1 <= sin <= 1 and -1 <= cos <= 1


def test_build_features_temperature_garde_la_cible_sans_nan():
    df = build_temp_features(clean(load_raw()))

    assert list(df.columns) == ["date"] + TEMP_FEATURES + [TARGET]
    assert len(df) > 0
    assert df.notna().all().all()


def test_build_features_rain_ne_contient_pas_prcp():
    raw = clean(load_raw())
    obs = raw[raw["prcp_src"] == "OBS"]
    df = build_rain_features(obs)

    assert list(df.columns) == ["date"] + RAIN_FEATURES + ["rain"]
    assert "prcp" not in df.columns
    assert df["rain"].isin([0, 1]).all()
    assert LABEL_DEFINITION == "prcp > 0.2 mm"


def test_build_features_rain_label_est_prcp_superieur_a_0_2():
    raw = clean(load_raw())
    obs = raw[raw["prcp_src"] == "OBS"].head(50)
    df = build_rain_features(obs)

    # l'ordre des lignes est conserve, donc on peut comparer directement
    expected = (obs["prcp"].to_numpy() > 0.2).astype(int)
    assert (df["rain"].to_numpy() == expected).all()


def test_build_payload_row_ordre_et_dts():
    payload = {
        "rhavg": 85, "rhmin": 65, "rs": 70,
        "tmax": 16, "tmin": 9, "wsmax": 3.5,
        "date": "2026-01-15",
    }
    row = build_payload_row(payload)

    assert list(row.columns) == RAIN_FEATURES
    assert row.loc[0, "dtr"] == 7
    assert "prcp" not in row.columns
    sin, cos = season_values(payload["date"])
    assert row.loc[0, "doy_sin"] == sin
    assert row.loc[0, "doy_cos"] == cos

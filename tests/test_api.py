"""Tests de l'API: routes, registre et schemas (Equipe A)."""
import pytest
from pydantic import ValidationError

from src.api.main import app
from src.api.registry import available_models, get_model
from src.api.routes import health, models, rain, temperature
from src.api.schemas import RainRequest, TemperatureRequest

PAYLOAD_T = {
    "wsavg": 0.3, "rhavg": 64.38, "rs": 63.0,
    "prcp": 4.2, "date": "2025-01-01",
}
PAYLOAD_R = {
    "rhavg": 85, "rhmin": 65, "rs": 70,
    "tmax": 16, "tmin": 9, "wsmax": 3.5,
    "date": "2026-01-15",
}


def test_routes_enregistrees():
    paths = {route.path for route in app.routes}
    assert {"/health", "/models", "/predict/temperature", "/predict/rain"} <= paths


def test_health():
    assert health.health() == {"status": "ok"}


def test_models_liste_les_deux_modeles():
    result = models.list_models()
    assert result["temperature"]["available"] is True
    assert result["rain"]["available"] is True


def test_registre_charge_les_deux_modeles():
    assert available_models() == {"rain": True, "temperature": True}
    artefact, metadata = get_model("rain")
    assert "theta" in artefact and "threshold" in metadata
    with pytest.raises(FileNotFoundError):
        get_model("inconnu")


def test_route_temperature():
    result = temperature.predict_temperature(TemperatureRequest(**PAYLOAD_T))
    assert "tavg" in result and isinstance(result["tavg"], float)


def test_route_pluie():
    result = rain.predict_rain(RainRequest(**PAYLOAD_R))
    assert set(result.keys()) == {"rain", "probability"}
    assert isinstance(result["rain"], bool)
    assert isinstance(result["probability"], float)


def test_schema_pluie_refuse_prcp():
    with pytest.raises(ValidationError):
        RainRequest(**dict(PAYLOAD_R, prcp=4.2))

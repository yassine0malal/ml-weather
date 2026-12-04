import datetime as dt

from pydantic import BaseModel, Field


class TemperatureRequest(BaseModel):
    wsavg: float = Field(..., ge=0, description="Vent moyen")
    rhavg: float = Field(..., ge=0, le=100, description="Humidité moyenne (%)")
    rs: float = Field(..., ge=0, description="Rayonnement solaire")
    prcp: float = Field(..., ge=0, description="Pluie (mm)")
    date: dt.date


class TemperatureResponse(BaseModel):
    tavg: float
    unit: str
    expected_error: float
    model_version: str
    warnings: list[str] = []
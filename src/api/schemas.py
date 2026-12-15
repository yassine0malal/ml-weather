import datetime as dt

from pydantic import BaseModel, ConfigDict, Field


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


class RainRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")  # refuse prcp et tout champ inconnu

    rhavg: float = Field(..., ge=16.01, le=99.95, description="Humidité moyenne (%)")
    rhmin: float = Field(..., ge=6.17, le=99.93, description="Humidité minimale (%)")
    rs: float = Field(..., ge=13.0, le=320.0, description="Rayonnement solaire (W/m2)")
    tmax: float = Field(..., ge=12.21, le=43.65, description="Température maximale (deg C)")
    tmin: float = Field(..., ge=-1.63, le=26.99, description="Température minimale (deg C)")
    wsmax: float = Field(..., ge=0.0, le=8.8, description="Vent maximal (m/s)")
    date: dt.date


class RainResponse(BaseModel):
    rain: bool
    probability: float
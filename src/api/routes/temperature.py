from fastapi import APIRouter, HTTPException

from src.api.schemas import TemperatureRequest, TemperatureResponse
from src.temperature.predict import predict

router = APIRouter(prefix="/predict", tags=["temperature"])


@router.post("/temperature", response_model=TemperatureResponse)
def predict_temperature(req: TemperatureRequest):
    
    payload = req.model_dump()
    payload["date"] = req.date.isoformat()
    
    try:
        return predict(payload)
    except FileNotFoundError:
        raise HTTPException(
            status_code=503,
            detail="Modèle non disponible : lancez python -m src.temperature.train",
        )
    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))
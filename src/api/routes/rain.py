from fastapi import APIRouter, HTTPException

from src.api.schemas import RainRequest, RainResponse
from src.rain.predict import predict

router = APIRouter(prefix="/predict", tags=["rain"])


@router.post("/rain", response_model=RainResponse)
def predict_rain(req: RainRequest):
    payload = req.model_dump()
    payload["date"] = req.date.isoformat()
    try:
        return predict(payload)
    except FileNotFoundError:
        raise HTTPException(
            status_code=503,
            detail="Modèle rain non disponible : lancez python -m src.rain.train",
        )
    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))

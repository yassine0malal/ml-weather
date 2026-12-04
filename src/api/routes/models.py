import json

from fastapi import APIRouter

from src.common.data import ROOT

router = APIRouter(tags=["models"])


@router.get("/models")
def list_models():
    
    """Liste les modèles : un dossier par modèle dans models/. Un modèle sans
    model.joblib ou avec un metadata.json vide/invalide est 'available: false'."""
    
    result = {}
    models_dir = ROOT / "models"
    for folder in sorted(p for p in models_dir.iterdir() if p.is_dir()):
        try:
            meta = json.loads((folder / "metadata.json").read_text())
            available = (folder / "model.joblib").exists()
            result[folder.name] = {**meta, "available": available}
        except (FileNotFoundError, json.JSONDecodeError):
            result[folder.name] = {"available": False}
    return result
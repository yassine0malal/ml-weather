"""Registre générique des modèles disponibles dans models/."""
import json
from functools import lru_cache

import joblib

from src.common.data import ROOT

MODELS_DIR = ROOT / "models"


def _load_one(folder) -> dict:
    """Charge l'artefact et les métadonnées d'un dossier modèle."""
    model_path = folder / "model.joblib"
    meta_path = folder / "metadata.json"
    if not model_path.exists() or not meta_path.exists():
        return {"available": False, "artefact": None, "metadata": None}
    try:
        metadata = json.loads(meta_path.read_text(encoding="utf-8"))
        artefact = joblib.load(model_path)
    except (OSError, EOFError, json.JSONDecodeError, ValueError):
        return {"available": False, "artefact": None, "metadata": None}
    return {"available": True, "artefact": artefact, "metadata": metadata}


@lru_cache(maxsize=1)
def load_registry() -> dict[str, dict]:
    """Parcourt models/ et charge tous les modèles valides."""
    if not MODELS_DIR.exists():
        return {}
    return {
        folder.name: _load_one(folder)
        for folder in sorted(p for p in MODELS_DIR.iterdir() if p.is_dir())
    }


def available_models() -> dict[str, bool]:
    """Indique pour chaque modèle s'il est chargé et disponible."""
    return {name: entry["available"] for name, entry in load_registry().items()}


def get_model(name: str) -> tuple[dict, dict]:
    """Retourne (artefact, metadata) pour un modèle disponible."""
    entry = load_registry().get(name)
    if not entry or not entry["available"]:
        raise FileNotFoundError(f"Modèle '{name}' non disponible")
    return entry["artefact"], entry["metadata"]

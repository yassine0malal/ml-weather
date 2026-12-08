import json

import pytest

from src.rain.features import REQUIRED
from src.rain.predict import MODEL_DIR, predict

PAYLOAD = {
    "rhavg": 85,
    "rhmin": 65,
    "rs": 70,
    "tmax": 16,
    "tmin": 9,
    "wsmax": 3.5,
    "date": "2026-01-15",
}


def test_model_artifacts_exist():
    assert (MODEL_DIR / "model.joblib").exists()
    assert (MODEL_DIR / "metadata.json").exists()


def test_predict_output_format_and_types():
    result = predict(PAYLOAD)

    assert set(result.keys()) == {"rain", "probability"}
    assert isinstance(result["rain"], bool)
    assert isinstance(result["probability"], float)
    assert 0.0 <= result["probability"] <= 1.0
    assert result == {"rain": True, "probability": 0.6548}


def test_predict_respects_metadata_threshold():
    metadata = json.loads((MODEL_DIR / "metadata.json").read_text())
    threshold = float(metadata["threshold"])

    result = predict(PAYLOAD)
    assert result["rain"] == (result["probability"] >= threshold)

    dry_payload = {
        "rhavg": 30,
        "rhmin": 15,
        "rs": 280,
        "tmax": 34,
        "tmin": 20,
        "wsmax": 1.5,
        "date": "2026-07-15",
    }
    dry_result = predict(dry_payload)
    assert dry_result["rain"] == (dry_result["probability"] >= threshold)


@pytest.mark.parametrize("missing_field", REQUIRED)
def test_predict_missing_field_raises_value_error(missing_field):
    incomplete = {k: v for k, v in PAYLOAD.items() if k != missing_field}
    with pytest.raises(ValueError):
        predict(incomplete)

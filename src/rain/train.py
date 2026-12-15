"""Entrainement du modele rain (regression logistique par descente de gradient).

Lancer depuis la racine du projet : python -m src.rain.train
"""
import json

import joblib
import numpy as np
from sklearn.metrics import roc_auc_score
from sklearn.preprocessing import StandardScaler

from src.common.data import ROOT, SPLIT_DATE, clean, load_raw, time_split
from src.rain.features import (
    FEATURES,
    LABEL,
    LABEL_DEFINITION,
    PAYLOAD_FIELDS,
    RAW_FEATURES,
    SEASON_FEATURES,
    UNITS,
    build_features,
)

MODEL_DIR = ROOT / "models" / "rain"
VERSION = "1.0.0"
VALID_START = "2024-01-01"
THRESHOLDS = np.arange(0.10, 0.76, 0.01)


def sigmoid(z):
    return 1 / (1 + np.exp(-z))


def model(X, theta):
    return sigmoid(X.dot(theta))


def cost_function(X, y, theta):
    h = np.clip(model(X, theta), 1e-15, 1 - 1e-15)
    return float(-1 / len(y) * np.sum(y * np.log(h) + (1 - y) * np.log(1 - h)))


def grad(X, y, theta):
    return 1 / len(y) * X.T.dot(model(X, theta) - y)


def gradient_descent(X, y, theta, learning_rate, n_iterations):
    history = np.zeros(n_iterations)
    for i in range(n_iterations):
        theta = theta - learning_rate * grad(X, y, theta)
        history[i] = cost_function(X, y, theta)
    return theta, history


def scores(y, pred):
    tp = int(np.sum((pred == 1) & (y == 1)))
    tn = int(np.sum((pred == 0) & (y == 0)))
    fp = int(np.sum((pred == 1) & (y == 0)))
    fn = int(np.sum((pred == 0) & (y == 1)))
    precision = tp / (tp + fp) if tp + fp else 0.0
    recall = tp / (tp + fn) if tp + fn else 0.0
    f1 = 2 * precision * recall / (precision + recall) if precision + recall else 0.0
    return {
        "accuracy": float((tp + tn) / len(y)),
        "precision": float(precision),
        "recall": float(recall),
        "f1": float(f1),
    }


def prepare(scaler, part):
    X = np.hstack((scaler.transform(part[RAW_FEATURES]),
                   part[SEASON_FEATURES].to_numpy(dtype=float)))
    return np.hstack((X, np.ones((len(part), 1))))


def main(learning_rate=0.1, n_iterations=3000):
    # 1) donnees : OBS seulement, label et variables construits dans features.py
    raw = clean(load_raw())
    obs = raw[raw["prcp_src"] == "OBS"].copy()
    data = build_features(obs)

    # 2) decoupage temporel commun, puis validation interne sur 2024
    train_all, test = time_split(data, SPLIT_DATE)
    train = train_all[train_all["date"] < VALID_START]
    val = train_all[train_all["date"] >= VALID_START]

    # 3) scaler ajuste sur le train seulement
    scaler = StandardScaler().fit(train[RAW_FEATURES])
    x_train, x_val, x_test = (prepare(scaler, p) for p in (train, val, test))
    y_train = train[[LABEL]].to_numpy()
    y_val = val[[LABEL]].to_numpy()
    y_test = test[[LABEL]].to_numpy()

    # 4) entrainement reproductible
    np.random.seed(0)
    theta0 = np.random.randn(x_train.shape[1], 1)
    theta, cost_h = gradient_descent(
        x_train, y_train, theta0, learning_rate, n_iterations
    )

    # 5) seuil regle sur la validation, jamais sur le test
    f1_val = [scores(y_val, (model(x_val, theta) >= s).astype(int))["f1"]
              for s in THRESHOLDS]
    threshold = round(float(THRESHOLDS[int(np.argmax(f1_val))]), 2)

    # 6) modele final : on reentraine sur tout le bloc 2018-2024 (validation incluse)
    #    pour respecter trained_on jusqu'au 2024-12-31.
    scaler_final = StandardScaler().fit(train_all[RAW_FEATURES])
    x_final = prepare(scaler_final, train_all)
    x_test_final = prepare(scaler_final, test)
    y_all = train_all[[LABEL]].to_numpy()

    np.random.seed(0)
    theta_final, cost_h = gradient_descent(
        x_final, y_all, np.random.randn(x_final.shape[1], 1),
        learning_rate, n_iterations,
    )

    # 7) evaluation unique sur le test
    prob_test = model(x_test_final, theta_final)
    pred_test = (prob_test >= threshold).astype(int)
    s = scores(y_test, pred_test)
    metrics = {k: round(s[k], 4) for k in ("precision", "recall", "f1")}
    metrics["roc_auc"] = round(float(roc_auc_score(y_test, prob_test)), 4)

    # 8) sauvegarde du modele
    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    joblib.dump(
        {
            "theta": theta_final,
            "scaler": scaler_final,
            "features": FEATURES,
            "raw_features": RAW_FEATURES,
            "season_features": SEASON_FEATURES,
            "threshold": threshold,
        },
        MODEL_DIR / "model.joblib",
    )

    # 9) metadonnees : les plages sont celles des champs du payload
    obs_train = obs[obs["date"] < SPLIT_DATE]
    rain_rate = round(float(train_all[LABEL].mean()), 4)
    metadata = {
        "name": "rain",
        "task": "classification",
        "version": VERSION,
        "features": FEATURES,
        "input_ranges": {
            c: {
                "min": round(float(obs_train[c].min()), 3),
                "max": round(float(obs_train[c].max()), 3),
                "unit": UNITS[c],
            }
            for c in PAYLOAD_FIELDS
        },
        "label_definition": LABEL_DEFINITION,
        "threshold": threshold,
        "metrics": metrics,
        "class_balance": {
            "rain": rain_rate,
            "no_rain": round(1 - rain_rate, 4),
        },
        "trained_on": {
            "start": str(train_all["date"].min().date()),
            "end": str(train_all["date"].max().date()),
        },
        "tested_on": {
            "start": str(test["date"].min().date()),
            "end": str(test["date"].max().date()),
        },
    }
    (MODEL_DIR / "metadata.json").write_text(
        json.dumps(metadata, indent=2, ensure_ascii=False), encoding="utf-8"
    )

    print("Train :", len(train), "jours | Validation :", len(val),
          "| Test :", len(test), "jours")
    print("Cout :", round(cost_h[0], 4), "->", round(cost_h[-1], 4))
    print("Seuil :", threshold)
    print("Metriques test :", metrics)
    print("Modele sauvegarde dans", MODEL_DIR)
    return metadata


if __name__ == "__main__":
    main()

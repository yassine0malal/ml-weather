"""Entraînement du modèle de température (régression linéaire par descente de gradient).

Lancer depuis la racine du projet :  python -m src.temperature.train
"""
import json

import joblib
import numpy as np
from sklearn.preprocessing import StandardScaler

from src.common.data import ROOT, SPLIT_DATE, clean, load_raw, time_split
from src.temperature.features import FEATURES, RAW_FEATURES, SEASON_FEATURES, TARGET, build_features

MODEL_DIR = ROOT / "models" / "temperature"
VERSION = "1.0.0"


# ---- Modèle linéaire (même code que dans le notebook) -----------------------
def model(X, theta):
    return X.dot(theta)


def cost_function(X, y, theta):
    m = len(y)
    return 1 / (2 * m) * np.sum((model(X, theta) - y) ** 2)


def grad(X, y, theta):
    m = len(y)
    return 1 / m * X.T.dot(model(X, theta) - y)


def gradient_descent(X, y, theta, learning_rate, n_iterations):
    cost_history = np.zeros(n_iterations)
    for i in range(n_iterations):
        theta = theta - learning_rate * grad(X, y, theta)
        cost_history[i] = cost_function(X, y, theta)
    return theta, cost_history


# ---- Métriques ---------------------------------------------------------------
def r2(y, pred):
    return float(1 - ((y - pred) ** 2).sum() / ((y - y.mean()) ** 2).sum())


def mae(y, pred):
    return float(np.abs(y - pred).mean())


def rmse(y, pred):
    return float(np.sqrt(((y - pred) ** 2).mean()))


def with_intercept(X):
    return np.hstack((X, np.ones((X.shape[0], 1))))


def main(learning_rate=0.1, n_iterations=1000):
    # 1) données
    data = build_features(clean(load_raw()))
    train, test = time_split(data, SPLIT_DATE)

    # 2) standardisation : on n'ajuste le scaler que sur le train, et seulement sur les 4 variables brutes
    scaler = StandardScaler()
    x_train = np.hstack(( scaler.fit_transform(train[RAW_FEATURES]), train[SEASON_FEATURES].to_numpy() ))
    # hstack( (---,----) )
    x_test = np.hstack((scaler.transform(test[RAW_FEATURES]), test[SEASON_FEATURES].to_numpy()))
    x_train, x_test = with_intercept(x_train), with_intercept(x_test)
    y_train, y_test = train[[TARGET]].to_numpy(), test[[TARGET]].to_numpy()

    # 3) entraînement
    np.random.seed(0)
    theta0 = np.random.randn(x_train.shape[1], 1)
    theta, cost_history = gradient_descent(x_train, y_train, theta0, learning_rate, n_iterations)

    # 4) évaluation
    pred_test = model(x_test, theta)
    baseline = np.full_like(y_test, y_train.mean())
    
    metrics = {
        "r2": round(r2(y_test, pred_test), 4),
        "mae": round(mae(y_test, pred_test), 3),
        "rmse": round(rmse(y_test, pred_test), 3),
        "baseline_mae": round(mae(y_test, baseline), 3),
    }
    
    print("Train :", len(train), "jours | Test :", len(test), "jours")
    print("Métriques test :", metrics)

    # 5) sauvegarde du modèle + métadonnées
    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    joblib.dump(
        {"scaler": scaler, "theta": theta, "features": FEATURES,
            "raw_features": RAW_FEATURES, "season_features": SEASON_FEATURES},
        MODEL_DIR / "model.joblib",
    )
    
    metadata = {
        "name": "temperature",
        "task": "regression",
        "version": VERSION,
        "target": TARGET,
        "unit": "°C",
        "features": FEATURES,
        "input_ranges": {
            c: {"min": float(data[c].min()), "max": float(data[c].max())} for c in RAW_FEATURES #["wsavg", "rhavg", "rs", "prcp"]
        },
        "metrics": metrics,
        "trained_on": {"start": str(train["date"].min().date()), "end": str(train["date"].max().date())},
        "tested_on": {"start": str(test["date"].min().date()), "end": str(test["date"].max().date())},
        "learning_rate": learning_rate,
        "n_iterations": n_iterations,
    }
    (MODEL_DIR / "metadata.json").write_text(
        json.dumps(metadata, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    print("Modèle sauvegardé dans", MODEL_DIR)
    return metadata


if __name__ == "__main__":
    main()
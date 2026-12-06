# Contrat des modèles : projet weather-ml (station BERKANE)

Ce document décrit l'organisation du projet, ce que chaque équipe doit livrer, et les règles à respecter pour que les deux modèles fonctionnent ensemble dans la même API et la même interface web.

## 1. Vue d'ensemble

Le projet contient **deux modèles indépendants**, exposés par une **seule API (FastAPI)** et une **seule interface web (HTML/JS)** :

| Modèle | Type | Cible | Équipe |
|---|---|---|---|
| `temperature` | Régression linéaire | `tavg` (température moyenne, °C) | Équipe A |
| `rain` | Classification | pluie : oui / non | Équipe B |

Principe : **chaque modèle est un paquet autonome**. Une équipe peut livrer ou mettre à jour son modèle sans toucher au code de l'autre ni à l'API.

Données : `data/raw/BERKANE_daily_qc_gapfilled.csv` (2 640 jours, du 2018-12-11 au 2026-03-03). Ce fichier ne doit jamais être modifié.

## 2. Structure des fichiers

```
weather-ml/
├── README.md
├── requirements.txt
├── .gitignore
├── Makefile                      # make train-temp / train-rain / run / test
│
├── data/
│   ├── raw/BERKANE_daily_qc_gapfilled.csv
│   └── processed/                # fichiers nettoyés, générés par le code
│
├── notebooks/
│   ├── 01_explore.ipynb                  # exploration partagée
│   ├── 02_temperature_regression.ipynb   # Équipe A
│   └── 03_rain_classification.ipynb      # Équipe B
│
├── src/
│   ├── common/                   # code partagé (modifié par accord commun)
│   │   ├── data.py               # load_raw(), clean(), time_split()
│   │   └── seasonal.py           # add_season(df) : sin/cos du jour de l'année
│   ├── temperature/              # Équipe A
│   │   ├── features.py
│   │   ├── train.py
│   │   └── predict.py
│   ├── rain/                     # Équipe B
│   │   ├── features.py
│   │   ├── train.py
│   │   └── predict.py
│   └── api/                      # Équipe A (intégration)
│       ├── main.py
│       ├── registry.py
│       ├── schemas.py
│       └── routes/
│           ├── health.py
│           ├── models.py
│           ├── temperature.py
│           └── rain.py
│
├── models/                       # artefacts entraînés, un dossier par modèle
│   ├── temperature/{model.joblib, metadata.json}
│   └── rain/{model.joblib, metadata.json}
│
├── frontend/
│   ├── index.html
│   ├── css/style.css
│   └── js/{api.js, temperature.js, rain.js}
│
├── tests/
│   ├── test_features.py
│   ├── test_temperature_predict.py
│   ├── test_rain_predict.py
│   └── test_api.py
│
└── docs/MODEL_CONTRACT.md        # ce document
```

## 3. Responsabilités par équipe

### Équipe A : modèle `temperature` + intégration

À implémenter :
- `src/common/` : chargement, nettoyage, découpage temporel et variables saisonnières (à valider avec l'équipe B).
- `src/temperature/` : `features.py`, `train.py`, `predict.py`.
- `models/temperature/` : `model.joblib` et `metadata.json`.
- `src/api/` : application FastAPI, registre des modèles, schémas, routes.
- `frontend/` : interface web avec les deux modèles.
- `tests/` et `README.md`.

Modèle de départ :
- Variables d'entrée : `rs`, `rhavg`, `wsavg`, `prcp` (+ `sin`/`cos` du jour de l'année, qui font passer le R² d'environ 0,48 à 0,86 sur le jeu de test 2025+).
- Variables **interdites** : `tmax`, `tmin`, `tdavg`, `vpdavg`, `et0_*` (elles contiennent déjà la réponse).

### Équipe B : modèle `rain`

À implémenter :
- `src/rain/` : `features.py`, `train.py`, `predict.py`.
- `models/rain/` : `model.joblib` et `metadata.json`.
- `notebooks/03_rain_classification.ipynb`.
- `tests/test_rain_predict.py`.

L'équipe B prend en charge l'intégration du modèle `rain` dans `src/api/` : `routes/rain.py`, `registry.py`, les schémas `RainRequest`/`RainResponse` et les 2 lignes d'inclusion dans `main.py`. Elle ne modifie pas `src/temperature/`, `frontend/` ni les routes `health`, `models`, `temperature` de l'Équipe A. Aucune demande d'accord n'est nécessaire pour le code de la route pluie.

### Responsabilités communes
- Utiliser le même découpage temporel (`src/common/data.py`).
- `src/common/` est partagé : prévenir l'autre équipe avant de le modifier.

## 4. Ce que l'équipe B doit livrer (checklist)

1. Dossier `models/rain/` contenant `model.joblib` et `metadata.json`.
2. Fichier `src/rain/predict.py` avec la fonction :

   ```python
   def predict(payload: dict) -> dict:
       """Retourne {"rain": bool, "probability": float}"""
   ```

   - `probability` est la probabilité de pluie entre 0 et 1.
   - `rain` vaut `probability >= threshold` (le seuil est défini dans `metadata.json`).
3. Fichier `metadata.json` avec les champs obligatoires :

   ```json
   {
     "name": "rain",
     "task": "classification",
     "version": "1.0.0",
     "features": ["rs", "rhavg", "wsavg", "..."],
     "input_ranges": {
       "rs": {"min": 13, "max": 320, "unit": "W/m2"},
       "rhavg": {"min": 16, "max": 100, "unit": "%"}
     },
     "label_definition": "prcp >= 0.1 mm",
     "threshold": 0.5,
     "metrics": {
       "precision": 0.0, "recall": 0.0, "f1": 0.0, "roc_auc": 0.0
     },
     "class_balance": {"rain": 0.0, "no_rain": 0.0},
     "trained_on": {"start": "2018-12-11", "end": "2024-12-31"},
     "tested_on": {"start": "2025-01-01", "end": "2026-03-03"}
   }
   ```

   Les valeurs ci-dessus sont des exemples : l'équipe B les remplace par ses résultats réels. Les noms de champs et leur structure ne changent pas.
4. Un test `tests/test_rain_predict.py` qui charge le modèle et vérifie le format de la réponse.
5. Une section dans le README décrivant le modèle (variables, résultats, limites).

## 5. Règles à respecter

1. **Pas de fuite de données (leakage)** : le modèle `rain` ne doit **jamais** utiliser `prcp` comme variable d'entrée, car le label en est issu. (Le modèle `temperature` utilise `prcp`, ce qui est correct car sa cible est différente.)
2. **Définition du label** : fixée par l'Équipe B (`prcp > 0.2 mm` pour la v1) et écrite dans `metadata.json`.
3. **Même jour ou lendemain** : décider si le modèle estime la pluie du jour à partir des capteurs du jour, ou prévoit celle du lendemain (variables du jour précédent). À documenter dans le README.
4. **Découpage temporel, jamais aléatoire** : entraînement jusqu'au 2024-12-31, test à partir du 2025-01-01. Les données météo journalières sont autocorrélées.
5. **Données imputées** : environ 12 % des valeurs de `prcp` sont imputées (`prcp_src = SREG`). Pour l'évaluation, privilégier les lignes `OBS`.
6. **Déséquilibre des classes** : les jours de pluie sont minoritaires. L'exactitude (accuracy) seule est trompeuse : rapporter précision, rappel, F1 et ROC-AUC.
7. **Même ordre des variables** : l'ordre dans `metadata.json["features"]` doit correspondre à celui de l'entraînement. Les variables de l'API sont construites par `features.py`, la même fonction pour l'entraînement et la prédiction.
8. **Colonnes à ne pas utiliser comme variables** : `station`, `batt`, `panel`, `*_qc`, `*_src`, `*_unc`, `iforest_score`.

## 6. API

| Méthode | Chemin | Rôle |
|---|---|---|
| GET | `/health` | le service fonctionne |
| GET | `/models` | modèles chargés, métriques, plages d'entrée (l'interface construit ses formulaires à partir de cette réponse) |
| POST | `/predict/temperature` | `{rs, rhavg, wsavg, prcp, date}` → `{tavg, unit, expected_error}` |
| POST | `/predict/rain` | variables définies par le modèle → `{rain, probability}` |

Si `models/rain/` n'est pas encore livré, `/predict/rain` renvoie une erreur claire « modèle non disponible » et l'interface affiche la carte « bientôt disponible ». Le modèle `temperature` peut donc être publié en premier.

## 7. Interface web

- Une page avec deux cartes : **Température** et **Pluie**.
- Les formulaires sont générés à partir de `GET /models` (champs, unités, plages min/max).
- Avertissement si une valeur sort de la plage d'entraînement.
- Affichage du résultat avec une indication d'incertitude : erreur moyenne (MAE) pour la température, probabilité pour la pluie.

## 8. Intégration et livraison

1. Chaque équipe travaille sur sa branche (`feature/temperature`, `feature/rain`).
2. L'équipe B dépose son modèle dans `models/rain/` et ouvre une demande de fusion.
3. L'équipe A lance `make test` : le registre doit charger les deux modèles et `test_api.py` doit passer.
4. Lancement local : `make run` (uvicorn), puis ouvrir `http://localhost:8000`.
5. Chaque nouvelle version d'un modèle incrémente `version` dans `metadata.json`.

## 9. Limites à documenter dans le README

- Les entrées sont des mesures du même jour : c'est une **estimation**, pas une prévision météo (sauf choix contraire pour le modèle de pluie).
- Les données viennent d'une seule station : le modèle ne se généralise pas à d'autres lieux.
- Un modèle linéaire est un point de départ : les résultats sont à interpréter avec leurs métriques d'erreur.# ml-weather

## 10. Suivi Equipe B : modele rain

Fait par Bugshadow, reste a faire par Nasr. Detail dans `docs/NOTE_NASR.md`.

### 10.1 Deja fait - Bugshadow

- `src/rain/features.py` : 7 variables dans cet ordre : `rhavg, rhmin, rs, dtr, wsmax, doy_sin, doy_cos`. Label `prcp > 0.2 mm`. `prcp` n'est jamais une variable d'entree.
- `src/rain/train.py` : filtre `OBS`, split temporel au 2025-01-01, seuil regle sur la validation 2024, puis reentrainement sur tout le bloc 2018-2024.
- `src/rain/predict.py` : `predict(payload)` retourne exactement `{"rain": bool, "probability": float}`, avec le seuil lu dans `metadata.json`.
- `models/rain/model.joblib` et `models/rain/metadata.json` : artefacts generes par l'entrainement.
- `notebooks/03_rain_classification.ipynb` : exploration completee, synchronisee avec le modele livre.
- `docs/NOTE_NASR.md` : note de passation ecrite pour nasr.

Resultats du modele livre (test 2025+, 171 jours OBS dont 28 pluie) :

| Element | Valeur |
|---|---|
| label_definition | `prcp > 0.2 mm` |
| threshold | 0.49 |
| precision | 0.7037 |
| recall | 0.6786 |
| f1 | 0.6909 |
| roc_auc | 0.9328 |
| class_balance | rain 0.2755 / no_rain 0.7245 |
| trained_on | 2018-12-11 a 2024-12-31 |
| tested_on | 2025-01-01 a 2026-03-03 |

Payload attendu par `POST /predict/rain` : `rhavg, rhmin, rs, tmax, tmin, wsmax, date`.
Pas de `prcp` (fuite de donnees), pas de `dtr` ni de `doy_sin`/`doy_cos` : ils sont
calcules cote serveur par `features.py`. Les plages min/max sont dans
`metadata.json["input_ranges"]`.

### 10.2 Reste a faire - Nasr 

- [ ] `tests/test_rain_predict.py` : charger le modele, verifier les cles `rain` et `probability`, le type bool/float, `rain == probability >= threshold`, et l'erreur sur champ manquant.
- [ ] `src/api/schemas.py` : ajouter `RainRequest` (6 champs + date) et `RainResponse` (`rain: bool`, `probability: float`).
- [ ] `src/api/routes/rain.py` : route `POST /predict/rain` qui appelle `src.rain.predict.predict()`.
- [ ] `src/api/registry.py` : charger les deux modeles et dire lesquels sont disponibles.
- [ ] `src/api/main.py` : 2 lignes seulement (importer `rain` et `app.include_router(rain.router)`).
- [ ] Verifier `pytest tests/test_rain_predict.py`, `GET /models` (`rain` disponible) et `POST /predict/rain` avec le payload d'exemple : `{"rain": true, "probability": 0.6548}`.


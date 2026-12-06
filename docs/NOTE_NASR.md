# Note pour Nasr - ce que tu dois ajouter (Equipe B, modele pluie)

Je t'ecris cette note pour te passer le relais proprement. Je la mets dans `docs/`
comme ca tu l'as sous la main, et tu peux la relire pendant que tu codes.

On est deux dans l'Equipe B. Moi je m'occupe du modele `rain` (les fichiers dans
`src/rain/` et les artefacts dans `models/rain/`). Toi tu t'occupes de tout ce qui
le branche dans l'API et de son test. On ne touche pas au travail de l'Equipe A.

## 1. Comment le projet travaille

Le projet a **deux modeles independants** et **une seule API** :

| Modele | Type | Cible | Equipe |
|---|---|---|---|
| `temperature` | regression | `tavg` | Equipe A |
| `rain` | classification | pluie oui / non | nous |

Chaque modele est un paquet autonome : `src/temperature/` et `src/rain/`.
L'API (`src/api/`) les appelle tous les deux, et le frontend (`frontend/`) affiche
deux cartes. Le contrat general est dans `README.md` : c'est lui qui fait foi.

Le flux complet pour la pluie :

```
payload du frontend
  -> POST /predict/rain                 (toi)
  -> src.rain.predict.predict(payload)  (moi)
  -> build_payload_row() + scaler + theta (src/rain/features.py et model.joblib)
  -> {"rain": bool, "probability": float}
  -> reponse JSON au frontend           (toi)
```

Les donnees brutes sont dans `data/raw/BERKANE_daily_qc_gapfilled.csv`.
**On ne les modifie jamais.** Le code partage (`src/common/data.py` et
`src/common/seasonal.py`) est a nous deux : on ne le change qu'apres accord avec
l'Equipe A.

## 2. Ce que j'ai deja livre (ne pas refaire)

- `src/rain/features.py` : les 7 variables dans cet ordre :
  `rhavg, rhmin, rs, dtr, wsmax, doy_sin, doy_cos`.
- `src/rain/train.py` : filtre `OBS`, split au 2025-01-01, seuil regle sur 2024,
  puis reentrainement sur tout 2018-2024.
- `src/rain/predict.py` : la fonction `predict(payload)`.
- `models/rain/model.joblib` et `models/rain/metadata.json`.

Valeurs utiles pour toi, deja ecrites dans `metadata.json` :

- `label_definition` : `prcp > 0.2 mm`
- `threshold` : `0.49`
- `features` : `rhavg, rhmin, rs, dtr, wsmax, doy_sin, doy_cos`
- `input_ranges` : les 6 champs du payload, avec min, max et unite
- `metrics` : precision 0.7037, recall 0.6786, f1 0.6909, roc_auc 0.9328
- `trained_on` : 2018-12-11 a 2024-12-31 ; `tested_on` : 2025-01-01 a 2026-03-03

Le notebook `notebooks/03_rain_classification.ipynb` contient toute la demarche
et les memes chiffres. Si tu veux comprendre d'ou vient une valeur, commence par la.

**Point important pour ton formulaire :** l'API doit envoyer `rhavg, rhmin, rs,
tmax, tmin, wsmax, date`. Pas `prcp` (ca serait une fuite de donnees), pas `dtr`
et pas `doy_sin`/`doy_cos` : je les calcule cote serveur avec `features.py`.
Les plages min/max pour les 6 champs sont deja dans `metadata.json["input_ranges"]`.

## 3. Tes fichiers, un par un

### 3.1 `tests/test_rain_predict.py`

C'est le plus simple et le plus rapide a faire. Commence par lui.

A tester :

- le modele se charge (`models/rain/model.joblib` existe) ;
- avec un payload complet, la reponse contient **exactement** les cles `rain` et
  `probability` ;
- `rain` est un `bool`, `probability` est un `float` entre 0 et 1 ;
- `rain == (probability >= threshold)` avec le seuil lu dans `metadata.json` ;
- un champ manquant leve une `ValueError` ;
- aucun test n'envoie `prcp`.

Payload d'exemple (celui du notebook) :

```python
PAYLOAD = {
    "rhavg": 85, "rhmin": 65, "rs": 70,
    "tmax": 16, "tmin": 9, "wsmax": 3.5,
    "date": "2026-01-15",
}
# attendu : probability 0.6548, rain True
```

Lance-le avec :

```bash
python -m pytest tests/test_rain_predict.py -v
```

### 3.2 `src/api/schemas.py`

Il contient deja `TemperatureRequest` et `TemperatureResponse`. Tu ajoutes a cote :

- `RainRequest` : les 6 champs + `date`, avec les memes contraintes que
  `input_ranges` (par exemple `rhavg` entre 16.01 et 99.95) ;
- `RainResponse` : `rain: bool`, `probability: float`.

Tu ne modifies pas les classes Temperature.

### 3.3 `src/api/routes/rain.py`

Fichier vide pour l'instant. Tu y mets un routeur :

```python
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
        raise HTTPException(status_code=503, detail="Modele rain non disponible")
    except ValueError as e:
        raise HTTPException(status_code=422, detail=str(e))
```

Calque-toi sur `src/api/routes/temperature.py` : c'est le meme schema, avec
moins de champs.

### 3.4 `src/api/registry.py`

Fichier vide. Son role est de charger les modeles et de dire lesquels sont
disponibles. Regarde `src/api/routes/models.py` : il parcourt deja le dossier
`models/` pour construire `GET /models`. Garde ca generique : ne mets pas de code
propre a `temperature` dedans, et ne duplicated pas la lecture des metadonnees.

Si tu n'es pas sur de l'interface que l'Equipe A attend pour ce fichier, demande
lui avant de coder. C'est une responsabilite commune, pas une raison de deviner.

### 3.5 `src/api/main.py`

Deux lignes seulement, a ajouter :

```python
from src.api.routes import health, models, temperature, rain
...
app.include_router(rain.router)
```

Tu ne touches a aucune autre ligne : CORS, health, models et temperature
appartiennent a l'Equipe A. Si elle modifie ce fichier en parallele, on reglera
le conflit ensemble au moment de la fusion.

## 4. Regles a ne pas casser

- Ne jamais mettre `prcp` dans une feature ou dans une reponse de modele pluie.
- Ne pas faire de split aleatoire : on utilise `time_split()` de `src/common/data.py`.
- Ne pas modifier `src/common/` sans accord des deux equipes.
- Ne pas modifier `src/temperature/`, `frontend/` ni les routes A.
- L'ordre des features doit rester celui de `metadata.json`.
- Ne pas ecrire le seuil en dur : `predict.py` le lit dans `metadata.json`.
- Si tu reentraines, relance le processus : `predict.py` met le chargement en
  cache avec `lru_cache`.

## 5. Verifier que ca marche

```bash
cd ml-weather

python -m src.rain.train          # deja fait, mais tu peux le relancer
python -m pytest tests/test_rain_predict.py -v
uvicorn src.api.main:app --reload
```

Ensuite ouvre `http://localhost:8000` et teste :

- `GET /health`
- `GET /models` : `rain` doit apparaitre avec `"available": true`
- `POST /predict/rain` avec le payload d'exemple -> `{"rain": true, "probability": 0.6548}`

Si `make test` ne marche pas, c'est le Makefile de l'Equipe A : demande-lui,
ne le modifie pas toi-meme.

## 6. Ton commit

On travaille sur la branche `feature/rain` :

```bash
git checkout feature/rain

git add tests/test_rain_predict.py src/api/schemas.py src/api/routes/rain.py src/api/registry.py src/api/main.py

git commit -m "feat(rain): brancher la route pluie dans l'API et ajouter son test"

git push origin feature/rain
```



Merci, Yalah ba nasr allahuma yassir.
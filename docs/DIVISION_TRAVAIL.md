# Division du travail et de la presentation - Equipe B (pluie)

Ce fichier dit qui a fait quoi et comment on presente le notebook pluie ensemble.
Le notebook `notebooks/03_rain_classification.ipynb` est le support unique des deux
parties : on ne change pas de fichier quand on passe d'un orateur a l'autre.

## 1. Qui a fait quoi dans le projet

| Domaine | Responsable | Fichiers |
|---|---|---|
| Modele pluie | Bugshadow | `src/rain/features.py`, `src/rain/train.py`, `src/rain/predict.py` |
| Artefacts pluie | Bugshadow | `models/rain/model.joblib`, `models/rain/metadata.json` |
| Exploration pluie | Bugshadow | `notebooks/03_rain_classification.ipynb`, sections 1 a 9 |
| Videos Manim | Bugshadow | `manim/rain/*.py`, `manim/rain/*.json`, 5 videos MP4 |
| Test du modele | Nasr | `tests/test_rain_predict.py` |
| Schemas API | Nasr | `src/api/schemas.py` (`RainRequest`, `RainResponse`) |
| Route pluie | Nasr | `src/api/routes/rain.py` |
| Registre | Nasr | `src/api/registry.py` |
| API principale | Nasr | 2 lignes dans `src/api/main.py` |
| Frontend pluie | Nasr | `RainForm.jsx`, `App.jsx`, `api.js`, `index.css`, `vite.config.js` |
| Partie presentation 2 | Nasr | `notebooks/03_rain_classification.ipynb`, sections 10 a 15 |
| Equipe A | Equipe A | `src/common/`, `src/temperature/`, routes `health` et `models` |

Regle : ni l'un ni l'autre ne modifie `src/temperature/` ou `src/common/` sans en parler.

## 2. Presentation commune (5 minutes au total)

### Partie 1 - Bugshadow (2 min 30)

| Temps | Section du notebook | A dire |
|---|---|---|
| 0:00 - 0:30 | 1 et 2 | Le contrat : pas de `prcp` en entree, split temporel, lignes `OBS`. Chargement via `src/common/`. |
| 0:30 - 1:10 | 3 et 4 | Label `prcp > 0.2 mm` (la rosee est exclue). 320 valeurs SREG imputees, 59 % de pluie contre 27 % sur OBS. |
| 1:10 - 1:40 | 5, 6, 7 | 7 variables, pas d'historique (predict recoit un seul jour). Train avant 2025, validation 2024, test 2025+. |
| 1:40 - 2:30 | 8 et 9 | Normalisation sur le train seul. Video sigmoide, video log loss, video gradient. |

### Partie 2 - Nasr (2 min 30)

Nasr presente **le notebook**, pas uniquement l'API. Il enchaine directement apres Bugshadow.

| Temps | Section du notebook | A dire |
|---|---|---|
| 0:00 - 0:40 | 10 | Le seuil 0,49 regle sur la validation 2024, jamais sur le test. Video Manim du seuil. |
| 0:40 - 1:30 | 11 | Metriques: precision 0,7037, recall 0,6786, F1 0,6909, AUC 0,9328. Matrice [[133,10],[9,19]]. |
| 1:30 - 2:00 | 12 a 14 | Prediction d'un jour (65,5 % -> pluie). Comparaison KNN / SVM / logistique et choix justifie. |
| 2:00 - 2:30 | 15 | Integration: payload -> POST /predict/rain -> predict -> frontend. Video Manim du flux. |

## 3. Deroulement pratique

1. Ouvrir Jupyter depuis la racine du projet pour que les videos relatives fonctionnent.
2. Bugshadow commence et presente jusqu'a la fin de la section 9.
3. Nasr enchaine a la section 10 sans changer de notebook.
4. Les videos sont dans des cellules markdown (`<video controls>`) : il suffit de cliquer lecture.
5. Si la question porte sur le modele, Bugshadow repond ; sur l'API ou le frontend, Nasr repond ;
   sur les limites, les deux repondent.

## 4. Points a ne pas oublier a l'oral

- Le modele estime la pluie **du jour meme** avec les capteurs du jour : ce n'est pas une prevision.
- `prcp` n'est jamais une variable d'entree.
- Le test ne contient que 171 jours OBS dont 28 pluies : les metriques sont bruitees.
- Le SVM a un meilleur F1 brut (0,696) mais sort un score, pas une probabilite : on garde la logistique.
- Le frontend envoie `tmax` et `tmin` pour calculer `dtr` cote serveur, jamais `dtr` directement.

W la nsba lihom, bslama.

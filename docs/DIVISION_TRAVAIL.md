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
| Presentation interface pluie | Nasr | demo navigateur, carte Pluie, video `ApiFlowScene` |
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

Nasr presente **le notebook**, mais il est surtout responsable de la **presentation de
l'interface pluie**. Ses explications dans le notebook sont volontairement reduites pour
lui laisser le temps de faire la demo dans le navigateur.

| Temps | Section du notebook | A dire |
|---|---|---|
| 0:00 - 0:50 | 10 a 14 | Il va vite : seuil 0,49, metriques, prediction d'un jour, comparaison des modeles. |
| 0:50 - 2:30 | 15 | Il presente l'interface pluie : navigateur, carte Pluie, resultat en direct, video du flux. |

A dire pendant la demo : `npm run dev`, ouverture de `http://localhost:5173`, clic sur
`Predire la pluie`, puis lecture de la carte : **Pluie, probabilite 65,5 %**.

## 3. Deroulement pratique

1. Ouvrir Jupyter depuis la racine du projet pour que les videos relatives fonctionnent.
2. Bugshadow commence et presente jusqu'a la fin de la section 9.
3. Nasr enchaine a la section 10 sans changer de notebook.
4. Les videos sont dans des cellules markdown (`<video controls>`) : il suffit de cliquer lecture.
5. Nasr montre ensuite l'interface pluie dans le navigateur : c'est sa responsabilite.
6. Si la question porte sur le modele, Bugshadow repond ; sur l'API, le frontend ou
   l'interface, Nasr repond ; sur les limites, les deux repondent.

## 4. Points a ne pas oublier a l'oral

- Le modele estime la pluie **du jour meme** avec les capteurs du jour : ce n'est pas une prevision.
- `prcp` n'est jamais une variable d'entree.
- Le test ne contient que 171 jours OBS dont 28 pluies : les metriques sont bruitees.
- Le SVM a un meilleur F1 brut (0,696) mais sort un score, pas une probabilite : on garde la logistique.
- Le frontend envoie `tmax` et `tmin` pour calculer `dtr` cote serveur, jamais `dtr` directement.

W la nsba lihom, bslama.

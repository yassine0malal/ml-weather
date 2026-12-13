# Projet : prédiction de la température (Berkane) - régression linéaire "from scratch"

Groupe : (noms + filières ici)

## Contenu

```
project/
  notebook_tavg_regression.ipynb   <- le notebook (modèle from scratch + dataset)
  data/raw/BERKANE_daily_qc_gapfilled.csv   <- À METTRE ICI (ton dataset)
  manim/
    style.py            couleurs / titre communs (NE PAS dupliquer)
    scene_data.py       Scène 1  Données + saisons (sin/cos)
    scene_model.py      Scène 2  ŷ = Xθ avec les vrais poids
    scene_cost.py       Scène 3  fonction coût MSE
    scene_gradient.py   Scène 4  dérivation du gradient
    scene_descent.py    Scène 5  descente de gradient + vraie courbe de coût
    scene_eval.py       Scène 6  R², RMSE, MAE avec les vraies valeurs
  render_all.sh         rend toutes les scènes
  script_video.md       texte à dire, minute par minute
```

## Installation (une seule fois, chaque personne)

```bash
pip install manim numpy pandas matplotlib seaborn scikit-learn
```
Manim a aussi besoin de **ffmpeg** et d'une installation **LaTeX** (MiKTeX sous Windows, `texlive` sous Linux/Mac) pour les formules.

## Ordre de travail

1. Lancer le notebook de haut en bas. La dernière section écrit 3 fichiers :
   `manim/theta.json`, `manim/cost_history.json`, `manim/metrics.json`.
   Les scènes manim les lisent pour afficher **vos vrais résultats**.
   (Sans ces fichiers, des valeurs par défaut sont utilisées.)
2. Aperçu rapide d'une scène :
   ```bash
   cd manim
   manim -pql scene_cost.py CostScene
   ```
3. Rendu final de tout : `./render_all.sh hq` (Windows : lancer les 6 commandes à la main).
4. Les vidéos sont dans `manim/media/videos/<nom_scene>/1080p60/`.
5. Chacun enregistre sa voix sur ses scènes (voir `script_video.md`), montage dans DaVinci Resolve / CapCut.

## Répartition proposée (2 personnes, A et B)

| Scène | Qui |
|---|---|
| 1 Données, 4 Gradient, 6 Évaluation | A |
| 2 Modèle, 3 Coût, 5 Descente | B |

## Dépannage

- `LaTeX Error` : LaTeX n'est pas installé ou pas dans le PATH.
- Le texte accentué ne s'affiche pas : vérifier que Pango est installé (pip install manimpango).
- Lent : toujours utiliser `-ql` pendant le développement, `-qh` seulement à la fin.

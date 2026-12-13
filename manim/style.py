"""Style partagé pour toutes les scènes manim (mêmes couleurs, même titre).

Chaque scène fait : `from style import *`

Repères de l'écran manim (16:9) : largeur 14,2 / hauteur 8, origine au centre.
  - titre            : y ≈ +3.3
  - zone de contenu  : y de +2.6 à -2.6
  - légende du bas   : y ≈ -3.1
  - zone gauche      : x de -6.5 à -0.4  (centre -3.4)
  - zone droite      : x de +0.4 à +6.5  (centre +3.4)
"""
import json
import os

import numpy as np
from manim import *

# ---------- Couleurs ----------
MAIN = "#4DA3FF"    # bleu : modèle / données
ACCENT = "#FF6B6B"  # rouge : erreur / gradient
GOOD = "#5FD38D"    # vert : résultat / bon
MUTED = "#9AA4B2"   # gris : texte secondaire
BG = "#0e1117"      # fond sombre
TITLE_SIZE = 44

# ---------- Données du projet ----------
FEATURES = ["wsavg", "rhavg", "rs", "prcp", "doy_sin", "doy_cos", "biais"]

# Valeurs par défaut (à remplacer par les vraies : voir theta.json ci-dessous)
DEFAULT_THETA = [0.5, -1.2, 3.4, -0.3, -2.1, -4.0, 18.0]

HERE = os.path.dirname(os.path.abspath(__file__))


def _load_json(name, default):
    """Cherche le fichier dans manim/ puis dans le dossier parent (project/)."""
    for folder in (HERE, os.path.dirname(HERE), os.getcwd()):
        path = os.path.join(folder, name)
        if os.path.exists(path):
            with open(path, encoding="utf-8") as f:
                return json.load(f)
    return default


def load_theta():
    """theta_final exporté par le notebook (theta.json). Sinon valeurs par défaut."""
    return _load_json("theta.json", DEFAULT_THETA)


def load_cost_history():
    """cost_h exporté par le notebook (cost_history.json). Sinon courbe fictive."""
    default = [60 * (0.93 ** i) + 1.5 for i in range(100)]
    return _load_json("cost_history.json", default)


def load_metrics():
    """r2 / rmse / mae exportés par le notebook (metrics.json)."""
    return _load_json("metrics.json", {"r2": 0.85, "rmse": 2.5, "mae": 2.0})


# ---------- Helpers de mise en page ----------
def setup(scene):
    scene.camera.background_color = BG


def fit(mobj, width=12.4):
    """Réduit l'objet s'il dépasse `width` (évite tout débordement)."""
    if mobj.width > width:
        mobj.scale_to_fit_width(width)
    return mobj


def at(mobj, x, y):
    """Place le centre de l'objet en (x, y)."""
    return mobj.move_to(np.array([x, y, 0.0]))


def make_title(text):
    return at(fit(Text(text, font_size=TITLE_SIZE, color=WHITE)), 0, 3.3)


def caption(text, color=MUTED, size=26, width=12.4):
    return fit(Text(text, font_size=size, color=color), width)

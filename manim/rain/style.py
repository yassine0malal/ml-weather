"""Style partage pour les scenes manim du modele rain (memes couleurs que temperature)."""
import json
import os

import numpy as np
from manim import *

MAIN = "#4DA3FF"
ACCENT = "#FF6B6B"
GOOD = "#5FD38D"
MUTED = "#9AA4B2"
BG = "#0e1117"
TITLE_SIZE = 44

FEATURES = ["rhavg", "rhmin", "rs", "dtr", "wsmax", "doy_sin", "doy_cos", "biais"]

HERE = os.path.dirname(os.path.abspath(__file__))


def load_json(name, default):
    path = os.path.join(HERE, name)
    if os.path.exists(path):
        with open(path, encoding="utf-8") as f:
            return json.load(f)
    return default


def load_theta():
    return load_json("theta.json", [0.5] * len(FEATURES))


def load_cost_history():
    return load_json("cost_history.json", [1.2 * 0.98 ** i for i in range(3000)])


def load_metrics():
    return load_json("metrics.json", {"f1": 0.69, "roc_auc": 0.93})


def setup(scene):
    scene.camera.background_color = BG


def fit(mobj, width=12.4):
    if mobj.width > width:
        mobj.scale_to_fit_width(width)
    return mobj


def at(mobj, x, y):
    return mobj.move_to(np.array([x, y, 0.0]))


def make_title(text):
    return at(fit(Text(text, font_size=TITLE_SIZE, color=WHITE)), 0, 3.3)


def caption(text, color=MUTED, size=26, width=12.4):
    return fit(Text(text, font_size=size, color=color), width)

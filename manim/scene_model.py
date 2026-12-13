"""Scène 2 - Le modèle  y_hat = X . theta  (membre B).

Rendu : manim -pql scene_model.py ModelScene
Utilise theta.json (exporté par le notebook) pour afficher les vrais poids.

Mise en page : gauche = formule et légende, droite = tableau des poids.
"""
from style import *


class ModelScene(Scene):
    def construct(self):
        setup(self)
        self.add(make_title("Le modèle : régression linéaire"))

        theta = load_theta()
        theta = [float(t[0]) if isinstance(t, list) else float(t) for t in theta]

        # ---------------- Zone gauche : formule ----------------
        formula = at(MathTex(r"\hat{y}=X\,\theta", font_size=76), -3.4, 1.5)
        expanded = at(fit(MathTex(
            r"\hat{y}=\theta_1x_1+\theta_2x_2+\dots+\theta_6x_6+\theta_7",
            font_size=34), 6.0), -3.4, 0.2)
        leg1 = at(caption("x1 ... x6 : les 6 variables", size=26, width=6.0), -3.4, -0.9)
        leg2 = at(caption("theta7 : le biais (colonne de 1)", size=26, width=6.0, color=GOOD), -3.4, -1.55)

        self.play(Write(formula))
        self.wait(0.5)
        self.play(Write(expanded))
        self.play(FadeIn(leg1), FadeIn(leg2))

        # ---------------- Zone droite : tableau des poids ----------------
        X_NAME, X_VAL = 0.9, 6.2
        h_name = Text("Variable", font_size=24, color=MUTED).move_to(
            np.array([X_NAME, 2.65, 0]), aligned_edge=LEFT)
        h_val = MathTex(r"\theta", font_size=34, color=MUTED).move_to(
            np.array([X_VAL, 2.65, 0]), aligned_edge=RIGHT)
        sep = Line(np.array([X_NAME - 0.2, 2.35, 0]), np.array([X_VAL + 0.2, 2.35, 0]),
                   color=MUTED, stroke_width=2)

        rows = VGroup()
        for k, (name, th) in enumerate(zip(FEATURES, theta)):
            y = 1.95 - k * 0.58
            if name == "biais":
                color = WHITE
            else:
                color = GOOD if th >= 0 else ACCENT
            left = Text(name, font_size=28, color=MAIN if name != "biais" else GOOD).move_to(
                np.array([X_NAME, y, 0]), aligned_edge=LEFT)
            right = MathTex(f"{th:+.3f}", font_size=34, color=color).move_to(
                np.array([X_VAL, y, 0]), aligned_edge=RIGHT)
            rows.add(VGroup(left, right))

        self.play(FadeIn(h_name), FadeIn(h_val), Create(sep))
        self.play(LaggedStart(*[FadeIn(r, shift=UP * 0.2) for r in rows], lag_ratio=0.2))
        self.wait(1)

        # Mise en évidence de la ligne du biais
        box = SurroundingRectangle(rows[-1], color=GOOD, buff=0.12, stroke_width=2)
        self.play(Create(box), Indicate(leg2, color=GOOD))

        note = at(caption("Vert : theta > 0 (fait monter tavg)    Rouge : theta < 0 (la fait baisser)",
                          size=24, width=12.0), 0, -3.1)
        self.play(FadeIn(note))
        self.wait(2.5)

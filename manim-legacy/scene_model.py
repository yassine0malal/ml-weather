"""Scène 2 - Le modèle  y_hat = X . theta  (membre B).

Rendu : manim -pql scene_model.py ModelScene
Utilise theta.json (exporté par le notebook) pour afficher les vrais poids.
"""
from style import *


class ModelScene(Scene):
    def construct(self):
        setup(self)
        self.add(make_title("Le modèle : régression linéaire"))

        theta = load_theta()
        theta = [float(t[0]) if isinstance(t, list) else float(t) for t in theta]

        formula = MathTex(r"\hat{y} = X\,\theta", font_size=64)
        self.play(Write(formula))
        self.wait(1)
        self.play(formula.animate.scale(0.6).to_edge(UP, buff=1.4))

        expanded = MathTex(
            r"\hat{y} = \theta_1 x_1 + \theta_2 x_2 + \dots + \theta_6 x_6 + \theta_7",
            font_size=36).next_to(formula, DOWN, buff=0.3)
        self.play(Write(expanded))
        self.wait(0.5)

        # Tableau : variable -> poids appris
        rows = VGroup()
        for name, th in zip(FEATURES, theta):
            color = MAIN if name != "biais" else GOOD
            left = Text(name, font_size=26, color=color)
            right = MathTex(f"{th:+.3f}", font_size=34, color=color)
            rows.add(VGroup(left, right).arrange(RIGHT, buff=0.6))
        for r in rows:
            r[0].set_x(-1.2)
            r[1].set_x(1.2)
        rows.arrange(DOWN, buff=0.18).next_to(expanded, DOWN, buff=0.45)
        for r in rows:  # ré-aligne les deux colonnes après arrange
            r[0].set_x(-1.2, direction=RIGHT)
            r[1].set_x(1.2, direction=LEFT)

        head_l = Text("Variable", font_size=22, color=MUTED).next_to(rows, UP, buff=0.15).set_x(-1.7)
        head_r = Text("Poids θ", font_size=22, color=MUTED).next_to(rows, UP, buff=0.15).set_x(1.7)

        self.play(FadeIn(head_l), FadeIn(head_r))
        self.play(LaggedStart(*[FadeIn(r, shift=UP * 0.2) for r in rows], lag_ratio=0.2))
        self.wait(1)

        note = caption("Le biais = colonne de 1 ajoutée à X (la dernière ligne)", size=24)
        note.to_edge(DOWN, buff=0.4)
        self.play(Write(note), Indicate(rows[-1], color=GOOD))
        self.wait(2)

"""Scène 6 - Évaluation : R², RMSE, MAE  (membre A).

Rendu : manim -pql scene_eval.py EvaluationScene
Utilise metrics.json (exporté par le notebook) pour les vraies valeurs.
"""
from style import *


class EvaluationScene(Scene):
    def construct(self):
        setup(self)
        self.add(make_title("Évaluation du modèle"))
        m = load_metrics()

        r2 = MathTex(
            r"R^2 = 1-\frac{\sum_i (y_i-\hat{y}_i)^2}{\sum_i (y_i-\bar{y})^2}",
            font_size=48)
        r2.set_color_by_tex(r"\hat{y}", ACCENT)
        self.play(Write(r2))
        self.wait(1)
        self.play(r2.animate.scale(0.75).shift(UP * 1.2))

        num = Text("erreurs du modèle", font_size=24, color=ACCENT)
        den = Text("erreurs si on prédit toujours la moyenne", font_size=24, color=MUTED)
        VGroup(num, den).arrange(DOWN, aligned_edge=LEFT, buff=0.15).next_to(r2, DOWN, buff=0.35)
        self.play(FadeIn(num), FadeIn(den))
        self.wait(1)

        # Barre de 0 à 1
        bar = NumberLine(x_range=[0, 1, 0.25], length=8, include_numbers=True,
                         font_size=24, color=MUTED).shift(DOWN * 1.4)
        bar_lab = caption("0 = pas mieux que la moyenne        1 = parfait", size=22)
        bar_lab.next_to(bar, DOWN, buff=0.5)
        r2v = max(0.0, min(1.0, float(m["r2"])))
        marker = Triangle(color=GOOD, fill_opacity=1).scale(0.15).rotate(PI)
        marker.move_to(bar.n2p(0) + UP * 0.25)
        val = MathTex(rf"R^2={float(m['r2']):.3f}", font_size=40, color=GOOD).next_to(bar, UP, buff=0.9)

        self.play(Create(bar), FadeIn(bar_lab), FadeIn(marker))
        self.play(marker.animate.move_to(bar.n2p(r2v) + UP * 0.25), run_time=2)
        self.play(Write(val))
        self.wait(1)

        errs = VGroup(
            MathTex(rf"\text{{RMSE}}={float(m['rmse']):.2f}\,^\circ C", font_size=34, color=MAIN),
            MathTex(rf"\text{{MAE}}={float(m['mae']):.2f}\,^\circ C", font_size=34, color=MAIN),
        ).arrange(RIGHT, buff=1.0).to_edge(DOWN, buff=0.35)
        self.play(FadeIn(errs, shift=UP * 0.2))
        self.wait(2.5)

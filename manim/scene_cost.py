"""Scène 3 - Fonction coût (MSE)  (membre B).

Rendu : manim -pql scene_cost.py CostScene

Mise en page : gauche = nuage de points et droite, droite = formule et valeur de J.
"""
from style import *


class CostScene(Scene):
    def construct(self):
        setup(self)
        self.add(make_title("Fonction coût : erreur quadratique moyenne"))

        # ---------------- Zone gauche : points + droite + erreurs ----------------
        axes = Axes(x_range=[0, 6, 1], y_range=[0, 6, 1], x_length=6.0, y_length=4.0,
                    axis_config={"color": MUTED})
        at(axes, -3.4, -0.1)
        pts_xy = [(0.8, 1.2), (1.6, 2.6), (2.5, 2.0), (3.4, 3.9), (4.3, 3.4), (5.2, 5.0)]
        dots = VGroup(*[Dot(axes.c2p(x, y), color=MAIN) for x, y in pts_xy])

        a = ValueTracker(0.35)  # pente de la droite (mauvais modèle au départ)
        b = ValueTracker(1.5)

        line = always_redraw(lambda: axes.plot(
            lambda x: a.get_value() * x + b.get_value(), x_range=[0, 6], color=GOOD))

        def residuals():
            lines = VGroup()
            for x, y in pts_xy:
                y_hat = a.get_value() * x + b.get_value()
                lines.add(DashedLine(axes.c2p(x, y), axes.c2p(x, y_hat), color=ACCENT))
            return lines

        res = always_redraw(residuals)

        self.play(Create(axes), FadeIn(dots))
        self.play(Create(line))
        self.add(res)
        self.wait(1)

        # ---------------- Zone droite : formule, légende, valeur de J ----------------
        f1 = at(fit(MathTex(
            r"J(\theta)=\frac{1}{2m}\sum_{i=1}^{m}\left(\hat{y}_i-y_i\right)^2",
            font_size=32), 6.0), 3.4, 1.9)

        leg_a = VGroup(MathTex(r"\hat{y}_i-y_i", font_size=30, color=ACCENT),
                       Text(": erreur du jour i", font_size=24, color=ACCENT)
                       ).arrange(RIGHT, buff=0.2)
        leg_b = Text("au carré : les grosses erreurs pèsent plus", font_size=22, color=MUTED)
        leg_c = Text("moyenne sur les m jours", font_size=22, color=MUTED)
        legend = VGroup(leg_a, leg_b, leg_c).arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        fit(legend, 6.0)
        at(legend, 3.4, 0.4)

        self.play(Write(f1))
        self.play(FadeIn(legend, shift=UP * 0.2))

        # Valeur de J mise à jour pendant qu'on améliore la droite
        def cost_value():
            j = sum((a.get_value() * x + b.get_value() - y) ** 2 for x, y in pts_xy)
            return j / (2 * len(pts_xy))

        j_text = always_redraw(lambda: at(MathTex(
            rf"J = {cost_value():.2f}", font_size=48, color=ACCENT), 3.4, -1.3))
        self.add(j_text)

        self.play(a.animate.set_value(0.8), b.animate.set_value(0.4), run_time=3)
        self.play(a.animate.set_value(0.85), b.animate.set_value(0.45), run_time=1.5)
        self.wait(1)

        msg = at(caption("Plus la droite colle aux points, plus J diminue",
                         color=GOOD, size=28, width=12.0), 0, -3.1)
        self.play(Write(msg))
        self.wait(2)

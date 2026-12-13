"""Scène 3 - Fonction coût (MSE)  (membre B).

Rendu : manim -pql scene_cost.py CostScene
"""
from style import *


class CostScene(Scene):
    def construct(self):
        setup(self)
        self.add(make_title("Fonction coût : erreur quadratique moyenne"))

        axes = Axes(x_range=[0, 6, 1], y_range=[0, 6, 1], x_length=5.2, y_length=3.8,
                    axis_config={"color": MUTED}).to_edge(LEFT, buff=0.8).shift(DOWN * 0.4)
        pts_xy = [(0.8, 1.2), (1.6, 2.6), (2.5, 2.0), (3.4, 3.9), (4.3, 3.4), (5.2, 5.0)]
        dots = VGroup(*[Dot(axes.c2p(x, y), color=MAIN) for x, y in pts_xy])

        a = ValueTracker(0.35)  # pente de la droite (mauvais modèle au départ)
        b = ValueTracker(1.5)

        def line_fn():
            return axes.plot(lambda x: a.get_value() * x + b.get_value(),
                             x_range=[0, 6], color=GOOD)

        line = always_redraw(line_fn)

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

        # Formule
        f1 = MathTex(r"J(\theta)=\frac{1}{2m}\sum_{i=1}^{m}\left(\hat{y}_i-y_i\right)^2",
                     font_size=34).to_edge(RIGHT, buff=0.6).shift(UP * 1.2)
        legend = VGroup(
            Text("erreur  ŷᵢ − yᵢ", font_size=22, color=ACCENT),
            Text("au carré  → grosses erreurs punies", font_size=22, color=MUTED),
            Text("moyenne sur les m jours", font_size=22, color=MUTED),
        ).arrange(DOWN, aligned_edge=LEFT, buff=0.2).next_to(f1, DOWN, buff=0.5)

        self.play(Write(f1))
        self.play(FadeIn(legend, shift=UP * 0.2))

        # Valeur de J qui se met à jour pendant qu'on améliore la droite
        def cost_value():
            j = sum((a.get_value() * x + b.get_value() - y) ** 2 for x, y in pts_xy)
            return j / (2 * len(pts_xy))

        j_text = always_redraw(lambda: MathTex(
            rf"J = {cost_value():.2f}", font_size=40, color=ACCENT
        ).next_to(legend, DOWN, buff=0.5))
        self.add(j_text)

        self.play(a.animate.set_value(0.8), b.animate.set_value(0.4), run_time=3)
        self.play(a.animate.set_value(0.85), b.animate.set_value(0.45), run_time=1.5)
        self.wait(1)
        msg = caption("Mieux la droite colle aux points, plus J diminue", color=GOOD, size=24)
        msg.to_edge(DOWN, buff=0.4)
        self.play(Write(msg))
        self.wait(2)

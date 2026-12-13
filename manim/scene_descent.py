"""Scène 5 - Descente de gradient (membre A ou B).

Rendu : manim -pql scene_descent.py GradientDescentScene

Partie 1 : intuition 1D (bille qui descend la parabole).
Partie 2 : VRAIE courbe de coût du notebook (cost_history.json).

Mise en page : graphique au centre, règle de mise à jour en bas (partie 1),
légende à droite (partie 1), message final en bas (partie 2).
"""
from style import *


class GradientDescentScene(Scene):
    def construct(self):
        setup(self)
        self.add(make_title("Descente de gradient"))

        # ---------------- Partie 1 : intuition 1D ----------------
        axes = Axes(x_range=[-3, 3, 1], y_range=[0, 9, 3], x_length=7.0, y_length=4.0,
                    axis_config={"color": MUTED})
        at(axes, -0.6, 0.2)
        curve = axes.plot(lambda x: x ** 2, color=MAIN)
        label = MathTex(r"J(\theta)", color=MAIN, font_size=40).next_to(
            axes.c2p(2.4, 5.8), UR, buff=0.05)
        rule = at(MathTex(r"\theta \leftarrow \theta-\alpha\,\nabla J(\theta)", font_size=52), 0, -2.95)

        theta = ValueTracker(-2.6)
        dot = always_redraw(lambda: Dot(
            axes.c2p(theta.get_value(), theta.get_value() ** 2), color=ACCENT, radius=0.13))
        tangent = always_redraw(lambda: axes.plot(
            lambda x: theta.get_value() ** 2 + 2 * theta.get_value() * (x - theta.get_value()),
            x_range=[max(-3, theta.get_value() - 1), min(3, theta.get_value() + 1)],
            color=GOOD))

        # Légende à droite (hors du graphique)
        alpha_txt = at(MathTex(r"\alpha = 0{,}3", font_size=44, color=WHITE), 5.3, 1.4)
        leg1 = at(Text("droite verte :", font_size=24, color=GOOD), 5.3, 0.45)
        leg2 = at(Text("pente = gradient", font_size=24, color=GOOD), 5.3, 0.0)
        leg3 = at(Text("point rouge : theta", font_size=24, color=ACCENT), 5.3, -0.7)

        self.play(Create(axes), Create(curve), Write(label))
        self.play(Write(rule))
        self.add(tangent, dot)
        self.play(FadeIn(alpha_txt), FadeIn(leg1), FadeIn(leg2), FadeIn(leg3))

        t, lr = -2.6, 0.3
        for _ in range(8):
            t = t - lr * 2 * t  # gradient de x^2 = 2x
            self.play(theta.animate.set_value(t), run_time=0.7)
        self.wait(1)

        # ---------------- Partie 2 : vraie courbe de coût ----------------
        self.play(*[FadeOut(m) for m in
                    (axes, curve, label, dot, tangent, alpha_txt, leg1, leg2, leg3, rule)])

        cost = [float(c) for c in load_cost_history()]
        n = len(cost)
        y_max = max(cost) * 1.08
        ax2 = Axes(x_range=[0, n, max(1, n // 5)], y_range=[0, y_max, y_max / 4],
                   x_length=10.5, y_length=4.2, axis_config={"color": MUTED, "include_numbers": False})
        at(ax2, 0.3, 0.2)

        x_lab = at(caption("itérations", size=24, width=4), 0.3, -2.5)
        y_lab = MathTex(r"J(\theta)", font_size=36)
        y_lab.next_to(ax2, LEFT, buff=0.15)
        x_start = Text("0", font_size=20, color=MUTED).next_to(ax2.c2p(0, 0), DOWN, buff=0.15)
        x_end = Text(str(n), font_size=20, color=MUTED).next_to(ax2.c2p(n, 0), DOWN, buff=0.15)

        graph = ax2.plot_line_graph(list(range(n)), cost, add_vertex_dots=False,
                                    line_color=ACCENT, stroke_width=5)["line_graph"]

        self.play(Create(ax2), FadeIn(x_lab), FadeIn(y_lab), FadeIn(x_start), FadeIn(x_end))
        self.play(Create(graph), run_time=4)

        d0 = Dot(ax2.c2p(0, cost[0]), color=WHITE)
        d1 = Dot(ax2.c2p(n - 1, cost[-1]), color=GOOD)
        t0 = Text(f"début : J = {cost[0]:.2f}", font_size=24, color=WHITE).next_to(d0, RIGHT, buff=0.25)
        t1 = Text(f"fin : J = {cost[-1]:.2f}", font_size=24, color=GOOD).next_to(d1, UP, buff=0.3)
        fit(t1, 3.0)
        self.play(FadeIn(d0), FadeIn(t0), FadeIn(d1), FadeIn(t1))

        msg = at(caption("Le coût réel de notre modèle diminue à chaque itération",
                         color=GOOD, size=28, width=12.0), 0, -3.2)
        self.play(Write(msg))
        self.wait(2.5)

"""Scène 5 - Descente de gradient (membre A ou B).

Rendu : manim -pql scene_descent.py GradientDescentScene

Partie 1 : version 1D simplifiée (bille qui descend la parabole).
Partie 2 : VRAIE courbe de coût du notebook (cost_history.json).
"""
from style import *


class GradientDescentScene(Scene):
    def construct(self):
        setup(self)
        title = make_title("Descente de gradient")
        self.add(title)

        # ---------- Partie 1 : intuition 1D ----------
        axes = Axes(x_range=[-3, 3, 1], y_range=[0, 9, 3], x_length=6, y_length=3.6,
                    axis_config={"color": MUTED}).shift(DOWN * 0.2)
        curve = axes.plot(lambda x: x ** 2, color=MAIN)
        label = MathTex(r"J(\theta)", color=MAIN).next_to(axes.c2p(2.3, 5.3), UR, buff=0.1)
        rule = MathTex(r"\theta \leftarrow \theta-\alpha\,\nabla J(\theta)",
                       font_size=44).to_edge(DOWN, buff=0.5)

        theta = ValueTracker(-2.6)
        dot = always_redraw(lambda: Dot(
            axes.c2p(theta.get_value(), theta.get_value() ** 2), color=ACCENT, radius=0.12))
        tangent = always_redraw(lambda: axes.plot(
            lambda x: theta.get_value() ** 2 + 2 * theta.get_value() * (x - theta.get_value()),
            x_range=[theta.get_value() - 1, theta.get_value() + 1], color=GOOD))

        self.play(Create(axes), Create(curve), Write(label))
        self.play(Write(rule))
        self.add(tangent, dot)

        alpha_txt = MathTex(r"\alpha = 0{,}3", font_size=32, color=MUTED).to_corner(UR).shift(DOWN * 1.2)
        self.play(FadeIn(alpha_txt))

        t, lr = -2.6, 0.3
        for _ in range(8):
            t = t - lr * 2 * t  # gradient de x^2 = 2x
            self.play(theta.animate.set_value(t), run_time=0.7)
        self.wait(1)

        # ---------- Partie 2 : vraie courbe de coût ----------
        self.play(*[FadeOut(m) for m in (axes, curve, label, dot, tangent, alpha_txt)])
        cost = [float(c) for c in load_cost_history()]
        n = len(cost)
        y_max = max(cost) * 1.05
        ax2 = Axes(x_range=[0, n, max(1, n // 5)], y_range=[0, y_max, y_max / 4],
                   x_length=7, y_length=3.6, axis_config={"color": MUTED, "include_numbers": False}
                   ).shift(DOWN * 0.2)
        x_lab = caption("itérations", size=22).next_to(ax2, DOWN, buff=0.2)
        y_lab = MathTex(r"J(\theta)", font_size=30).next_to(ax2, LEFT, buff=0.2)
        graph = ax2.plot_line_graph(list(range(n)), cost, add_vertex_dots=False,
                                    line_color=ACCENT, stroke_width=4)
        self.play(Create(ax2), FadeIn(x_lab), FadeIn(y_lab))
        self.play(Create(graph), run_time=4)
        msg = caption(f"Coût réel du notebook : {cost[0]:.2f} → {cost[-1]:.2f}", color=GOOD, size=26)
        msg.next_to(rule, UP, buff=0.3)
        self.play(Write(msg))
        self.wait(2)

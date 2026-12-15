"""Scene 2 - La log loss et sa courbe de convergence reelle."""
from style import *


class RainCostScene(Scene):
    def construct(self):
        setup(self)
        self.add(make_title("Log loss : la fonction cout"))

        cost = load_cost_history()
        formula = at(fit(MathTex(
            r"J(\theta)=-\frac{1}{m}\sum\big[y\log h+(1-y)\log(1-h)\big]",
            font_size=34), 12.0), 0, 2.2)
        note_top = at(caption("log(0) est evite avec np.clip a 1e-15", size=23, color=MUTED), 0, 1.55)

        def value(x):
            i = min(int(x), len(cost) - 1)
            return cost[i]

        axes = Axes(
            x_range=[0, 3000, 500], y_range=[0, 1.3, 0.25],
            x_length=10, y_length=4.0,
            axis_config={"color": MUTED, "stroke_width": 2},
        ).shift(DOWN * 0.35)
        labels = axes.get_axis_labels(MathTex("iterations", font_size=24, color=MUTED),
                                      MathTex("J", color=MUTED))
        graph = axes.plot(value, x_range=[0, 2999], color=ACCENT, stroke_width=5)

        start = at(MathTex(f"J_0={cost[0]:.3f}", font_size=28, color=MUTED), -3.6, 0.85)
        end = at(MathTex(f"J_{{final}}={cost[-1]:.3f}", font_size=28, color=GOOD), 3.4, -1.95)
        note = at(caption("Erreur quadratique non convexe avec une sigmoide : on utilise la log loss",
                          size=22), 0, -3.1)

        self.play(Write(formula), FadeIn(note_top))
        self.play(Create(axes), FadeIn(labels))
        self.play(Create(graph))
        self.play(FadeIn(start), FadeIn(end))
        self.play(FadeIn(note))
        self.wait(2)

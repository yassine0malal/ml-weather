"""Scene 1 - La sigmoide : transformer z en probabilite."""
from style import *


class SigmoidScene(Scene):
    def construct(self):
        setup(self)
        self.add(make_title("Sigmoide : de z a la probabilite"))

        formula = at(MathTex(r"\sigma(z)=\frac{1}{1+e^{-z}}", font_size=60), 0, 2.05)
        axes = Axes(
            x_range=[-8, 8, 2], y_range=[0, 1, 0.25],
            x_length=10, y_length=4.0,
            axis_config={"color": MUTED, "stroke_width": 2},
        ).shift(DOWN * 0.45)
        labels = axes.get_axis_labels(MathTex("z", color=MUTED), MathTex("p", color=MUTED))
        curve = axes.plot(lambda x: 1 / (1 + np.exp(-x)), x_range=[-8, 8], color=MAIN, stroke_width=6)
        half = Line(axes.c2p(-8, 0.5), axes.c2p(8, 0.5), color=GOOD, stroke_width=2)
        note = at(caption("z = X . theta  ->  p entre 0 et 1  |  seuil = 0.49", size=24), 0, -3.1)

        self.play(Write(formula))
        self.play(Create(axes), FadeIn(labels))
        self.play(Create(curve), Create(half))
        dot = Dot(axes.c2p(0, 0.5), color=ACCENT, radius=0.09)
        self.play(FadeIn(dot))
        self.play(FadeIn(note))
        self.wait(2)

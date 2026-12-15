"""Scene 3 - Le gradient et la mise a jour des poids."""
from style import *


class RainGradientScene(Scene):
    def construct(self):
        setup(self)
        self.add(make_title("Descente de gradient"))

        theta = load_theta()
        grad_formula = at(fit(MathTex(
            r"\nabla J(\theta)=\frac{1}{m}X^T\big(h_\theta(X)-y\big)", font_size=46), 11.5), 0, 1.7)
        update = at(MathTex(r"\theta := \theta - \alpha\,\nabla J(\theta)", font_size=44), 0, 0.5)
        note = at(caption("Meme gradient que la regression lineaire : seul h change (sigmoide)",
                          size=23), 0, -0.55)

        self.play(Write(grad_formula))
        self.play(Write(update))
        self.play(FadeIn(note))

        names = FEATURES
        rows = VGroup()
        for k, (name, val) in enumerate(zip(names, theta)):
            x = -4.8 + (k % 4) * 3.2
            y = -1.35 - (k // 4) * 0.75
            label = Text(name, font_size=22, color=MAIN).move_to(np.array([x - 0.9, y, 0]))
            num = MathTex(f"{val:+.2f}", font_size=26,
                          color=GOOD if val >= 0 else ACCENT).move_to(np.array([x + 0.7, y, 0]))
            rows.add(VGroup(label, num))

        self.play(LaggedStart(*[FadeIn(r, shift=UP * 0.2) for r in rows], lag_ratio=0.15))
        bottom = at(caption("Vert : theta positif  |  Rouge : theta negatif  |  biais = -1.24",
                            size=22), 0, -3.1)
        self.play(FadeIn(bottom))
        self.wait(2)

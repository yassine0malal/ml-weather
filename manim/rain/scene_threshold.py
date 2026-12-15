"""Scene 4 - Le seuil de decision et les metriques."""
from style import *


class ThresholdScene(Scene):
    def construct(self):
        setup(self)
        self.add(make_title("Du seuil a la decision"))

        m = load_metrics()
        line = NumberLine(x_range=[0, 1, 0.1], length=10).shift(DOWN * 0.6)
        self.play(Create(line))
        labels = VGroup(
            MathTex("0").next_to(line.n2p(0), DOWN, buff=0.3),
            MathTex("1").next_to(line.n2p(1), DOWN, buff=0.3),
        )
        self.play(FadeIn(labels))

        threshold = 0.49
        tick = Line(line.n2p(threshold) + UP * 0.25, line.n2p(threshold) + DOWN * 0.25,
                    color=GOOD, stroke_width=5)
        t_label = MathTex("seuil = 0.49", font_size=28, color=GOOD).next_to(tick, UP, buff=0.35)
        self.play(Create(tick), FadeIn(t_label))

        wet = Dot(line.n2p(0.6548), color=MAIN, radius=0.11)
        wet_label = MathTex("0.65 \\rightarrow pluie", font_size=26, color=MAIN).next_to(wet, UP, buff=0.45)
        dry = Dot(line.n2p(0.0097), color=ACCENT, radius=0.11)
        dry_label = MathTex("0.01 \\rightarrow sec", font_size=26, color=ACCENT).next_to(dry, DOWN, buff=0.5)
        self.play(FadeIn(wet), FadeIn(wet_label))
        self.play(FadeIn(dry), FadeIn(dry_label))

        rule = at(fit(MathTex(r"rain = p \geq seuil", font_size=52), 11.0), 0, 2.0)
        metrics = at(caption(
            f"precision {m['precision']}  |  recall {m['recall']}  |  F1 {m['f1']}  |  AUC {m['roc_auc']}",
            size=24, color=GOOD), 0, -3.1)
        self.play(Write(rule))
        self.play(FadeIn(metrics))
        self.wait(2)

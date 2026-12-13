"""Scène 1 - Données et variables (à présenter par le membre A).

Rendu : manim -pql scene_data.py DataFeatures
"""
from style import *


class DataFeatures(Scene):
    def construct(self):
        setup(self)
        self.add(make_title("Données : météo de Berkane"))

        # --- Colonne de gauche : les variables d'entrée ---
        names = ["wsavg  (vent moyen)", "rhavg  (humidité)", "rs  (rayonnement)",
                 "prcp  (pluie)", "doy_sin", "doy_cos"]
        rows = VGroup(*[Text(n, font_size=26, color=MAIN) for n in names])
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.3).to_edge(LEFT, buff=0.8).shift(DOWN * 0.3)
        header_x = Text("Variables X", font_size=30, color=WHITE).next_to(rows, UP, aligned_edge=LEFT)

        # --- Cible ---
        target = Text("Cible y :  tavg (température moyenne)", font_size=28, color=GOOD)
        target.to_edge(DOWN, buff=0.6)

        self.play(Write(header_x))
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.3) for r in rows], lag_ratio=0.25))
        self.play(Write(target))
        self.wait(1)

        # --- Cercle des saisons : doy_sin et doy_cos ---
        circle = Circle(radius=1.5, color=MUTED).to_edge(RIGHT, buff=1.3).shift(UP * 0.2)
        angle = ValueTracker(0)
        center = circle.get_center()

        dot = always_redraw(lambda: Dot(
            center + 1.5 * np.array([np.cos(angle.get_value()), np.sin(angle.get_value()), 0]),
            color=ACCENT))
        radius_line = always_redraw(lambda: Line(
            center, dot.get_center(), color=ACCENT))
        sin_line = always_redraw(lambda: Line(
            dot.get_center(), np.array([dot.get_center()[0], center[1], 0]), color=GOOD))
        cos_line = always_redraw(lambda: Line(
            center, np.array([dot.get_center()[0], center[1], 0]), color=MAIN))

        season_tex = MathTex(
            r"\text{doy\_sin}=\sin\!\left(\frac{2\pi\,\text{jour}}{365{,}25}\right)",
            font_size=30).next_to(circle, DOWN, buff=0.4)
        season_tex2 = MathTex(
            r"\text{doy\_cos}=\cos\!\left(\frac{2\pi\,\text{jour}}{365{,}25}\right)",
            font_size=30).next_to(season_tex, DOWN, buff=0.2)
        why = caption("Le 31 déc. et le 1er janv. deviennent voisins", size=22)
        why.next_to(season_tex2, DOWN, buff=0.25)

        self.play(Create(circle), FadeIn(dot), Create(radius_line))
        self.add(sin_line, cos_line)
        self.play(Write(season_tex), Write(season_tex2))
        self.play(angle.animate.set_value(2 * PI), run_time=5, rate_func=linear)
        self.play(FadeIn(why))
        self.wait(2)

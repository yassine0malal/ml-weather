"""Scène 1 - Données et variables (à présenter par le membre A).

Rendu : manim -pql scene_data.py DataFeatures

Mise en page : gauche = variables + cible, droite = cercle des saisons.
"""
from style import *


class DataFeatures(Scene):
    def construct(self):
        setup(self)
        self.add(make_title("Données : météo de Berkane"))

        # ---------------- Zone gauche : variables et cible ----------------
        header = at(Text("Variables d'entrée  X", font_size=32, color=WHITE), -3.4, 2.35)
        names = ["wsavg  (vent moyen)", "rhavg  (humidité)", "rs  (rayonnement)",
                 "prcp  (pluie)", "doy_sin  (saison)", "doy_cos  (saison)"]
        rows = VGroup(*[Text(n, font_size=28, color=MAIN) for n in names])
        rows.arrange(DOWN, aligned_edge=LEFT, buff=0.22)
        at(rows, -3.4, 0.0)

        tbox = RoundedRectangle(corner_radius=0.15, width=5.8, height=1.1,
                                stroke_color=GOOD, stroke_width=2,
                                fill_color=GOOD, fill_opacity=0.08)
        ttxt = VGroup(Text("Cible  y", font_size=28, color=GOOD),
                      Text("tavg : température moyenne", font_size=24, color=WHITE)
                      ).arrange(DOWN, buff=0.1)
        target = VGroup(tbox, ttxt)
        ttxt.move_to(tbox)
        at(target, -3.4, -2.7)

        self.play(Write(header))
        self.play(LaggedStart(*[FadeIn(r, shift=RIGHT * 0.3) for r in rows], lag_ratio=0.25))
        self.play(FadeIn(target, shift=UP * 0.2))
        self.wait(1)

        # ---------------- Zone droite : cercle des saisons ----------------
        center = np.array([3.5, 0.9, 0.0])
        R = 1.4
        circle = Circle(radius=R, color=MUTED).move_to(center)
        angle = ValueTracker(0)

        dot = always_redraw(lambda: Dot(
            center + R * np.array([np.cos(angle.get_value()), np.sin(angle.get_value()), 0]),
            color=ACCENT))
        radius_line = always_redraw(lambda: Line(center, dot.get_center(), color=ACCENT))
        sin_line = always_redraw(lambda: Line(
            dot.get_center(), np.array([dot.get_center()[0], center[1], 0]), color=GOOD))
        cos_line = always_redraw(lambda: Line(
            center, np.array([dot.get_center()[0], center[1], 0]), color=MAIN))

        season_tex = fit(MathTex(
            r"\text{doy\_sin}=\sin\!\left(\frac{2\pi\,\text{jour}}{365{,}25}\right)",
            font_size=30, color=GOOD), 6.0)
        season_tex2 = fit(MathTex(
            r"\text{doy\_cos}=\cos\!\left(\frac{2\pi\,\text{jour}}{365{,}25}\right)",
            font_size=30, color=MAIN), 6.0)
        at(season_tex, 3.5, -1.15)
        at(season_tex2, 3.5, -2.0)
        why = at(caption("31 déc. et 1er janv. : points voisins", size=22, width=6.0), 3.5, -2.85)

        self.play(Create(circle), FadeIn(dot), Create(radius_line))
        self.add(sin_line, cos_line)
        self.play(Write(season_tex), Write(season_tex2))
        self.play(angle.animate.set_value(2 * PI), run_time=5, rate_func=linear)
        self.play(FadeIn(why))
        self.wait(2)

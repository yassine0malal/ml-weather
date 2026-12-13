"""Scène 6 - Évaluation : R², RMSE, MAE  (membre A).

Rendu : manim -pql scene_eval.py EvaluationScene
Utilise metrics.json (exporté par le notebook) pour les vraies valeurs.

Mise en page (zones fixes pour éviter tout chevauchement) :
  y ≈ +3.4  titre
  y ≈ +2.1  formule (réduite)
  y ≈ +0.8  valeur de R² qui suit le curseur
  y ≈  0.0  jauge 0 -> 1
  y ≈ -1.3  légendes de la jauge
  y ≈ -2.7  cartes RMSE / MAE
"""
from style import *


class EvaluationScene(Scene):
    def construct(self):
        setup(self)
        self.add(make_title("Évaluation du modèle"))
        m = load_metrics()
        r2_val = float(m["r2"])
        r2v = max(0.0, min(1.0, r2_val))

        # ---------- 1. Formule de R², numérateur / dénominateur colorés ----------
        left = MathTex(r"R^2 \;=\; 1\;-", font_size=46)
        num = MathTex(r"\sum_i \left(y_i-\hat{y}_i\right)^2", font_size=46, color=ACCENT)
        den = MathTex(r"\sum_i \left(y_i-\bar{y}\right)^2", font_size=46, color=MUTED)
        frac_line = Line(LEFT, RIGHT, color=WHITE, stroke_width=3)
        frac = VGroup(num, frac_line, den).arrange(DOWN, buff=0.18)
        frac_line.set_width(frac.width + 0.2)
        form = VGroup(left, frac).arrange(RIGHT, buff=0.3)
        form.move_to(UP * 0.6 + LEFT * 2.6)

        self.play(Write(left), run_time=0.8)
        self.play(Write(num), Create(frac_line), Write(den), run_time=1.5)

        # Étiquettes à droite, reliées par des flèches
        lab_num = Text("erreurs du modèle", font_size=26, color=ACCENT)
        lab_den = Text("erreurs si on prédit la moyenne", font_size=26, color=MUTED)
        lab_num.next_to(form, RIGHT, buff=0.9).align_to(num, UP)
        lab_den.next_to(form, RIGHT, buff=0.9).align_to(den, DOWN)
        lab_num.set_y(num.get_y())
        lab_den.set_y(den.get_y())
        arr_num = Arrow(lab_num.get_left(), num.get_right(), buff=0.15, stroke_width=3,
                        color=ACCENT, max_tip_length_to_length_ratio=0.25)
        arr_den = Arrow(lab_den.get_left(), den.get_right(), buff=0.15, stroke_width=3,
                        color=MUTED, max_tip_length_to_length_ratio=0.25)
        self.play(FadeIn(lab_num, shift=LEFT * 0.2), GrowArrow(arr_num))
        self.play(FadeIn(lab_den, shift=LEFT * 0.2), GrowArrow(arr_den))
        self.wait(1.5)

        # On range les explications, la formule monte en haut
        self.play(FadeOut(VGroup(lab_num, lab_den, arr_num, arr_den)))
        self.play(form.animate.scale(0.7).move_to(UP * 2.1), run_time=1)

        # ---------- 2. Jauge de 0 à 1 ----------
        BAR_W = 9.0
        bar = Rectangle(width=BAR_W, height=0.32, stroke_width=0, fill_opacity=1)
        bar.set_fill(color=[ACCENT, YELLOW, GOOD], opacity=1)
        bar.move_to(DOWN * 0.1)
        frame = SurroundingRectangle(bar, buff=0, color=MUTED, stroke_width=2)

        x0 = bar.get_left()[0]
        bar_y = bar.get_center()[1]

        def pos(v):
            return np.array([x0 + v * BAR_W, bar_y, 0])

        ticks = VGroup()
        for v, txt in [(0, "0"), (0.5, "0,5"), (1, "1")]:
            t = Text(txt, font_size=22, color=MUTED).next_to(pos(v), DOWN, buff=0.35)
            tick = Line(pos(v) + DOWN * 0.16, pos(v) + DOWN * 0.26, color=MUTED, stroke_width=2)
            ticks.add(tick, t)

        cap_l = Text("pas mieux que la moyenne", font_size=22, color=MUTED)
        cap_r = Text("prédiction parfaite", font_size=22, color=MUTED)
        cap_l.next_to(bar, DOWN, buff=0.95).align_to(bar, LEFT)
        cap_r.next_to(bar, DOWN, buff=0.95).align_to(bar, RIGHT)

        self.play(FadeIn(bar), Create(frame), run_time=1)
        self.play(FadeIn(ticks), FadeIn(cap_l), FadeIn(cap_r))

        # Curseur + valeur qui le suit
        tr = ValueTracker(0.0)
        marker = Triangle(color=WHITE, fill_opacity=1, stroke_width=0).scale(0.17).rotate(PI)
        marker.add_updater(lambda mk: mk.move_to(pos(tr.get_value()) + UP * 0.34))

        value = VGroup(MathTex(r"R^2 =", font_size=40, color=GOOD),
                       DecimalNumber(0, num_decimal_places=3, font_size=40, color=GOOD))

        def update_value(g):
            g[1].set_value(tr.get_value())
            g.arrange(RIGHT, buff=0.15).next_to(marker, UP, buff=0.2)

        value.add_updater(update_value)
        self.add(marker, value)
        self.play(tr.animate.set_value(r2v), run_time=2.5, rate_func=smooth)
        self.play(Indicate(value, color=GOOD, scale_factor=1.15))
        self.wait(0.5)

        # ---------- 3. Erreurs en degrés ----------
        def card(title, val, sub, color):
            box = RoundedRectangle(corner_radius=0.2, width=5.2, height=1.5,
                                   stroke_color=color, stroke_width=2,
                                   fill_color=color, fill_opacity=0.08)
            big = MathTex(rf"\text{{{title}}} = {val:.2f}\,^\circ C", font_size=40, color=color)
            small = Text(sub, font_size=20, color=MUTED)
            VGroup(big, small).arrange(DOWN, buff=0.15).move_to(box)
            return VGroup(box, big, small)

        c1 = card("RMSE", float(m["rmse"]), "erreur typique (les grosses erreurs pèsent plus)", MAIN)
        c2 = card("MAE", float(m["mae"]), "erreur absolue moyenne", MAIN)
        cards = VGroup(c1, c2).arrange(RIGHT, buff=0.6).move_to(DOWN * 2.85)

        self.play(FadeIn(c1, shift=UP * 0.25))
        self.play(FadeIn(c2, shift=UP * 0.25))
        self.wait(3)

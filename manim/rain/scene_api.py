"""Scene 5 - Le branchement API et frontend (partie de Nasr)."""
from style import *


class ApiFlowScene(Scene):
    def construct(self):
        setup(self)
        self.add(make_title("De la donnee au resultat"))

        items = [
            ("1  Frontend", "RainForm : 6 valeurs + date", MAIN),
            ("2  API", "POST /predict/rain -> RainRequest", MAIN),
            ("3  Modele", "predict : scaler, theta, seuil 0.49", GOOD),
            ("4  Resultat", "rain true | probability 0.6548", GOOD),
        ]

        parts = []
        for k, (label, detail, color) in enumerate(items):
            y = 2.15 - k * 1.35
            box = RoundedRectangle(
                corner_radius=0.12, width=9.6, height=0.95,
                color=color, stroke_width=3,
            ).move_to(np.array([0, y, 0]))
            title = Text(label, font_size=26, color=color).move_to(
                np.array([-4.2, y, 0]), aligned_edge=LEFT)
            desc = Text(detail, font_size=23, color=MUTED).move_to(
                np.array([-1.6, y, 0]), aligned_edge=LEFT)
            parts.append(VGroup(box, title, desc))
            if k < 3:
                parts.append(Arrow(
                    np.array([0, y - 0.55, 0]), np.array([0, y - 1.02, 0]),
                    buff=0, color=GOOD, stroke_width=3,
                ))

        self.play(LaggedStart(*[FadeIn(p, shift=UP * 0.2) for p in parts], lag_ratio=0.2))

        note = at(caption(
            "Nasr : schemas.py, routes/rain.py, registry.py, 2 lignes dans main.py",
            size=22), 0, -3.05)
        note2 = at(caption("10 tests verts sur l'API et le modele", size=22, color=GOOD), 0, -3.5)
        self.play(FadeIn(note), FadeIn(note2))
        self.wait(2)

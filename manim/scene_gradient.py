"""Scène 4 - Le gradient (dérivation pas à pas)  (membre A).

Rendu : manim -pql scene_gradient.py GradientScene

Mise en page (3 zones empilées, jamais superposées) :
  y = +2.2  étiquette de l'étape
  y = +0.7  équation
  y = -1.3  explication
"""
from style import *


def step_label(text):
    return at(Text(text, font_size=30, color=MAIN), 0, 2.2)


def note(text):
    return at(caption(text, size=28, width=12.0), 0, -1.3)


class GradientScene(Scene):
    def construct(self):
        setup(self)
        self.add(make_title("Le gradient de J"))

        # ---- Étape 1 : la fonction coût ----
        s1 = step_label("Étape 1 : la fonction coût")
        l1 = at(MathTex(r"J(\theta)=\frac{1}{2m}\,\|X\theta-y\|^2", font_size=56), 0, 0.7)
        n1 = note("On veut trouver le theta qui rend J le plus petit possible")
        self.play(FadeIn(s1), Write(l1))
        self.play(FadeIn(n1))
        self.wait(2)

        # ---- Étape 2 : dérivée par rapport à theta_j ----
        s2 = step_label("Étape 2 : on dérive par rapport à un poids")
        l2 = at(fit(MathTex(
            r"\frac{\partial J}{\partial \theta_j}"
            r"=\frac{1}{2m}\sum_{i=1}^{m} 2\,(\hat{y}_i-y_i)\,\frac{\partial \hat{y}_i}{\partial \theta_j}",
            font_size=40), 12.0), 0, 0.7)
        n2 = note("Dérivation en chaîne : le 2 tombe et annule le 1/2")
        self.play(ReplacementTransform(s1, s2), ReplacementTransform(l1, l2),
                  ReplacementTransform(n1, n2))
        self.wait(2.5)

        # ---- Étape 3 : on remplace la dérivée de y_hat ----
        s3 = step_label("Étape 3 : on simplifie")
        l3 = at(MathTex(
            r"\frac{\partial J}{\partial \theta_j}"
            r"=\frac{1}{m}\sum_{i=1}^{m}(\hat{y}_i-y_i)\,x_{ij}", font_size=48), 0, 0.7)
        n3 = at(MathTex(
            r"\hat{y}_i=\sum_j \theta_j x_{ij}\;\Rightarrow\;"
            r"\frac{\partial \hat{y}_i}{\partial \theta_j}=x_{ij}",
            font_size=36, color=MUTED), 0, -1.3)
        self.play(ReplacementTransform(s2, s3), ReplacementTransform(l2, l3),
                  ReplacementTransform(n2, n3))
        self.wait(2.5)

        # ---- Étape 4 : forme vectorielle ----
        s4 = step_label("Étape 4 : tous les poids d'un coup")
        l4 = at(MathTex(r"\nabla J(\theta)=\frac{1}{m}\,X^{T}\,(X\theta-y)",
                        font_size=60, color=ACCENT), 0, 0.7)
        n4 = note("C'est exactement la fonction grad du notebook")
        self.play(ReplacementTransform(s3, s4), ReplacementTransform(l3, l4),
                  ReplacementTransform(n3, n4))
        self.play(Indicate(l4, color=ACCENT))
        self.wait(1.5)

        # ---- Dimensions ----
        s5 = step_label("Les dimensions")
        self.play(FadeOut(n4), ReplacementTransform(s4, s5),
                  l4.animate.scale(0.8).move_to(np.array([0, 1.4, 0])))
        dims = at(MathTex(
            r"\underbrace{X^{T}}_{7\times m}\;\underbrace{(X\theta-y)}_{m\times 1}"
            r"\;=\;\underbrace{\nabla J}_{7\times 1}", font_size=48), 0, -0.4)
        n5 = at(caption("7 poids : 7 dérivées partielles calculées en une seule opération",
                        size=26, width=12.0), 0, -2.6)
        self.play(Write(dims))
        self.play(FadeIn(n5))
        self.wait(3)

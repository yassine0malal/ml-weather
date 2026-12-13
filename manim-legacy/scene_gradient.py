"""Scène 4 - Le gradient (dérivation pas à pas)  (membre A).

Rendu : manim -pql scene_gradient.py GradientScene
"""
from style import *


class GradientScene(Scene):
    def construct(self):
        setup(self)
        self.add(make_title("Le gradient de J"))

        l1 = MathTex(r"J(\theta)=\frac{1}{2m}\,\|X\theta-y\|^2", font_size=44)
        self.play(Write(l1))
        self.wait(1)

        l2 = MathTex(
            r"\frac{\partial J}{\partial \theta_j}"
            r"=\frac{1}{2m}\sum_{i=1}^{m} 2\,(\hat{y}_i-y_i)\,\frac{\partial \hat{y}_i}{\partial \theta_j}",
            font_size=38)
        self.play(ReplacementTransform(l1, l2))
        note2 = caption("Règle de dérivation en chaîne : le 2 tombe, le carré disparaît", size=24)
        note2.to_edge(DOWN, buff=0.7)
        self.play(FadeIn(note2))
        self.wait(2)

        l3 = MathTex(
            r"\frac{\partial J}{\partial \theta_j}"
            r"=\frac{1}{m}\sum_{i=1}^{m}(\hat{y}_i-y_i)\,x_{ij}",
            font_size=42)
        note3 = caption("Car  ŷᵢ = Σ θⱼ xᵢⱼ  donc  ∂ŷᵢ/∂θⱼ = xᵢⱼ", size=24).to_edge(DOWN, buff=0.7)
        self.play(ReplacementTransform(l2, l3), ReplacementTransform(note2, note3))
        self.wait(2)

        l4 = MathTex(r"\nabla J(\theta)=\frac{1}{m}\,X^{T}\,(X\theta-y)", font_size=52, color=ACCENT)
        note4 = caption("Forme vectorielle : tous les θⱼ d'un seul coup (fonction grad du notebook)",
                        size=24).to_edge(DOWN, buff=0.7)
        self.play(ReplacementTransform(l3, l4), ReplacementTransform(note3, note4))
        self.play(Indicate(l4, color=ACCENT))
        self.wait(1)

        # Dimensions : X^T (7 x m)  .  (m x 1)  ->  (7 x 1)
        self.play(l4.animate.shift(UP * 1.2).scale(0.8))
        dims = MathTex(
            r"\underbrace{X^{T}}_{7\times m}\;\underbrace{(X\theta-y)}_{m\times 1}"
            r"\;\Rightarrow\;\underbrace{\nabla J}_{7\times 1}",
            font_size=44).next_to(l4, DOWN, buff=0.9)
        self.play(Write(dims))
        self.wait(2.5)

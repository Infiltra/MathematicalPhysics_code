import numpy as np
from manim import Axes, BLUE, Create, GREEN, Scene, Text
class PerturbationTheory(Scene):
    def construct(self):
        axes = Axes(x_range=[0, 1], y_range=[0, 3], x_length=6, y_length=4)
        base = axes.plot(lambda e: 1 + 0 * e, color=BLUE)
        shift = axes.plot(lambda e: 1 + 0.5 * e, color=GREEN)
        self.play(Create(axes), Create(base), Create(shift), Create(Text("lambda(epsilon)=lambda₀+epsilon lambda₁").scale(0.38).to_edge([0, 1, 0])))
        self.wait(2)

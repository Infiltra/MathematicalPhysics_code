import numpy as np
from manim import Axes, BLUE, Create, Scene, Text

class HypergeometricIntegral(Scene):
    def construct(self):
        axes = Axes(x_range=[0, 1], y_range=[0, 2], x_length=6, y_length=4)
        integrand = axes.plot(lambda x: 1 / (1 - 0.3 * x), color=BLUE)
        self.play(Create(axes), Create(integrand), Create(Text("Euler integral: area gives 2F1").scale(0.42).to_edge([0, 1, 0])))
        self.wait(2)

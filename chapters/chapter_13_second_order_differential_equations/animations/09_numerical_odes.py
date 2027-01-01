import numpy as np
from manim import Axes, BLUE, Create, GREEN, Scene, Text

class NumericalOdes(Scene):
    def construct(self):
        axes = Axes(x_range=[0, 1], y_range=[0, 3], x_length=6, y_length=4)
        exact = axes.plot(lambda x: np.exp(x), color=GREEN)
        euler = axes.plot(lambda x: (1 + 0.1) ** int(x / 0.1), color=BLUE)
        self.play(Create(axes), Create(exact), Create(euler), Create(Text("Euler method versus exact solution").scale(0.42).to_edge([0, 1, 0])))
        self.wait(2)

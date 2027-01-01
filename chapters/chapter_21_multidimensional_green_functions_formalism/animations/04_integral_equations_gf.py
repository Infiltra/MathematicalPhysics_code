import numpy as np
from manim import Axes, BLUE, Create, GREEN, Scene, Text
class IntegralEquationsGf(Scene):
    def construct(self):
        axes = Axes(x_range=[0, 1], y_range=[0, 1], x_length=6, y_length=4)
        forcing = axes.plot(lambda x: np.sin(np.pi * x), color=BLUE)
        solution = axes.plot(lambda x: np.sin(np.pi * x) / np.pi**2, color=GREEN)
        self.play(Create(axes), Create(forcing), Create(solution), Create(Text("u = G*f").scale(0.55).to_edge([0, 1, 0])))
        self.wait(2)

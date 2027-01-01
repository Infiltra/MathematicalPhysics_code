import numpy as np
from manim import Axes, BLUE, Create, Scene, Text
class Calculation(Scene):
    def construct(self):
        axes = Axes(x_range=[0, 1], y_range=[0, 0.3], x_length=7, y_length=3.5)
        curve = axes.plot(lambda x: np.minimum(x, 0.4) * (1 - np.maximum(x, 0.4)), color=BLUE)
        self.play(Create(axes), Create(curve), Create(Text("Dirichlet Green function G(x,xi)").scale(0.45).to_edge([0, 1, 0])))
        self.wait(2)

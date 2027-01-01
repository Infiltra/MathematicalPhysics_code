import numpy as np
from manim import Axes, BLUE, Create, Scene, Text
class EigenfunctionExpansion(Scene):
    def construct(self):
        axes = Axes(x_range=[0, np.pi], y_range=[0, 0.6], x_length=7, y_length=3.5)
        curve = axes.plot(lambda x: sum(2 / np.pi * np.sin(n * x) * np.sin(n) / n**2 for n in range(1, 16)), color=BLUE)
        self.play(Create(axes), Create(curve), Create(Text("Green function from sine modes").scale(0.45).to_edge([0, 1, 0])))
        self.wait(2)

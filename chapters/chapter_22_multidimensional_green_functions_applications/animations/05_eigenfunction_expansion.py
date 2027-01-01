import numpy as np
from manim import Axes, BLUE, Create, Scene, Text
class EigenfunctionExpansion(Scene):
    def construct(self):
        axes = Axes(x_range=[0, np.pi], y_range=[-1, 1], x_length=7, y_length=3.5)
        curve = axes.plot(lambda x: sum(np.sin(n * x) / n for n in range(1, 8)), color=BLUE)
        self.play(Create(axes), Create(curve), Create(Text("solution reconstructed from eigenmodes").scale(0.42).to_edge([0, 1, 0])))
        self.wait(2)

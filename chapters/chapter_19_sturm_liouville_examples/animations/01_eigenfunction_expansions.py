import numpy as np
from manim import Axes, BLUE, Create, GREEN, Scene, Text
class EigenfunctionExpansions(Scene):
    def construct(self):
        axes = Axes(x_range=[0, np.pi], y_range=[0, 3.5], x_length=7, y_length=4)
        target = axes.plot(lambda x: x, color=GREEN)
        partial = axes.plot(lambda x: sum(2 / np.pi * (-1)**(n + 1) * np.sin(n * x) / n**2 for n in range(1, 10)), color=BLUE)
        self.play(Create(axes), Create(target), Create(partial), Create(Text("sine eigenfunction expansion").scale(0.45).to_edge([0, 1, 0])))
        self.wait(2)

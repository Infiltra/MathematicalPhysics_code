import numpy as np
from manim import Axes, BLUE, Create, GREEN, Scene, Text
class Orthogonality(Scene):
    def construct(self):
        axes = Axes(x_range=[0, 2 * np.pi], y_range=[-1, 1], x_length=7, y_length=3.5)
        first = axes.plot(lambda x: np.cos(x), color=BLUE)
        second = axes.plot(lambda x: np.cos(2 * x), color=GREEN)
        self.play(Create(axes), Create(first), Create(second), Create(Text("different characters are orthogonal").scale(0.45).to_edge([0, 1, 0])))
        self.wait(2)

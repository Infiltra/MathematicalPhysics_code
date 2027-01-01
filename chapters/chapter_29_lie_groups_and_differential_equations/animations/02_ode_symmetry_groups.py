import numpy as np
from manim import Axes, BLUE, Create, GREEN, Scene, Text
class OdeSymmetryGroups(Scene):
    def construct(self):
        axes = Axes(x_range=[0, 2], y_range=[0, 8], x_length=6, y_length=4)
        first = axes.plot(lambda x: np.exp(x), color=BLUE)
        second = axes.plot(lambda x: np.exp(x + 0.4), color=GREEN)
        self.play(Create(axes), Create(first), Create(second), Create(Text("time translations preserve y'=y").scale(0.42).to_edge([0, 1, 0])))
        self.wait(2)

import numpy as np
from manim import Axes, BLUE, Create, Scene, Text
class EllipticEquations(Scene):
    def construct(self):
        axes = Axes(x_range=[0, 1], y_range=[0, 1], x_length=6, y_length=4)
        curve = axes.plot(lambda x: x * (1 - x), color=BLUE)
        self.play(Create(axes), Create(curve), Create(Text("elliptic boundary-value solution").scale(0.45).to_edge([0, 1, 0])))
        self.wait(2)

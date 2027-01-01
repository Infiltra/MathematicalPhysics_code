import numpy as np
from manim import Axes, BLUE, Create, GREEN, Scene, Text, Write

class AdjointOperators(Scene):
    def construct(self):
        axes = Axes(x_range=[0, 1], y_range=[0, 0.3], x_length=6, y_length=3)
        u = axes.plot(lambda x: x * (1 - x), color=BLUE)
        v = axes.plot(lambda x: x**2 * (1 - x), color=GREEN)
        self.play(Create(axes), Create(u), Create(v), Write(Text("boundary terms vanish").scale(0.45).to_edge([0, 1, 0])))
        self.wait(2)

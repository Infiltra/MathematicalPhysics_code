import numpy as np
from manim import Axes, BLUE, Create, Scene, Text

class IntegralDifferentialOperators(Scene):
    def construct(self):
        axes = Axes(x_range=[0, 1], y_range=[0, 0.6], x_length=6, y_length=3.5)
        curve = axes.plot(lambda x: x - x**2 / 2, color=BLUE)
        self.play(Create(axes), Create(curve), Create(Text("Green operator maps input to solution").scale(0.42).to_edge([0, 1, 0])))
        self.wait(2)

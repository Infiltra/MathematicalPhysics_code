import numpy as np
from manim import Axes, BLUE, Create, Scene, Text
class ParabolicEquations(Scene):
    def construct(self):
        axes = Axes(x_range=[0, 2], y_range=[0, 1], x_length=6, y_length=4)
        curve = axes.plot(lambda t: np.exp(-t), color=BLUE)
        self.play(Create(axes), Create(curve), Create(Text("heat mode decays as exp(-k²t)").scale(0.45).to_edge([0, 1, 0])))
        self.wait(2)

import numpy as np
from manim import Axes, BLUE, Create, Scene, Text

class ComplexSecondOrder(Scene):
    def construct(self):
        axes = Axes(x_range=[0, 2], y_range=[0, 1.2], x_length=6, y_length=3.5)
        mode = axes.plot(lambda x: np.exp(-x), color=BLUE)
        self.play(Create(axes), Create(mode), Create(Text("mode y=e^{-x}").scale(0.45).to_edge([0, 1, 0])))
        self.wait(2)

import numpy as np
from manim import Axes, BLUE, Create, Scene, Text

class CompactResolvent(Scene):
    def construct(self):
        axes = Axes(x_range=[1, 10], y_range=[0, 1], x_length=7, y_length=3.5)
        curve = axes.plot(lambda n: 1 / (1 + (np.pi * n) ** 2), color=BLUE)
        self.play(Create(axes), Create(curve), Create(Text("resolvent singular values decay to zero").scale(0.42).to_edge([0, 1, 0])))
        self.wait(2)

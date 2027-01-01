import numpy as np
from manim import Axes, BLUE, Create, GREEN, Scene, Text

class CompactOperators(Scene):
    def construct(self):
        axes = Axes(x_range=[1, 20], y_range=[0, 1], x_length=7, y_length=3.5)
        singular = axes.plot(lambda n: 1 / n, color=BLUE)
        self.play(Create(axes), Create(singular), Create(Text("finite-rank tails shrink to zero").scale(0.42).to_edge([0, 1, 0])))
        self.wait(2)

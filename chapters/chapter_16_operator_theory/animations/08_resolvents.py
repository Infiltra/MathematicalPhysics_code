import numpy as np
from manim import Axes, BLUE, Create, Scene, Text

class Resolvents(Scene):
    def construct(self):
        axes = Axes(x_range=[3.2, 6], y_range=[0, 2], x_length=7, y_length=4)
        curve = axes.plot(lambda z: 1 / (z - 3), color=BLUE)
        self.play(Create(axes), Create(curve), Create(Text("resolvent norm grows near the spectrum").scale(0.42).to_edge([0, 1, 0])))
        self.wait(2)

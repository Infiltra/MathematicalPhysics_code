import numpy as np
from manim import Axes, BLUE, Create, Scene, Text
class CylindricalSeparation(Scene):
    def construct(self):
        axes = Axes(x_range=[0, 1], y_range=[-1, 1], x_length=6, y_length=3.5)
        radial = axes.plot(lambda r: r, color=BLUE)
        self.play(Create(axes), Create(radial), Create(Text("R(r) times cos(m theta)").scale(0.45).to_edge([0, 1, 0])))
        self.wait(2)

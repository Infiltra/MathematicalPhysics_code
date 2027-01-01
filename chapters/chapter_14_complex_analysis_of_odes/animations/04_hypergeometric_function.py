import numpy as np
from manim import Axes, BLUE, Create, GREEN, Scene, Text

class HypergeometricFunction(Scene):
    def construct(self):
        axes = Axes(x_range=[0, 0.9], y_range=[1, 3], x_length=6, y_length=4)
        curve = axes.plot(lambda z: -np.log(1 - z) / z, color=BLUE, discontinuities=[0])
        reference = axes.plot(lambda z: 1 + z / 2, color=GREEN)
        self.play(Create(axes), Create(curve), Create(reference), Create(Text("2F1 power series").scale(0.45).to_edge([0, 1, 0])))
        self.wait(2)

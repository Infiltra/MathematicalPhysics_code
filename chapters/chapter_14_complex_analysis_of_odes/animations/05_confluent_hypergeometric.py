import numpy as np
from manim import Axes, BLUE, Create, Scene, Text

class ConfluentHypergeometric(Scene):
    def construct(self):
        axes = Axes(x_range=[0, 2], y_range=[1, 4], x_length=6, y_length=4)
        curve = axes.plot(lambda z: (np.exp(z) - 1) / z, color=BLUE, discontinuities=[0])
        self.play(Create(axes), Create(curve), Create(Text("1F1 confluent limit").scale(0.45).to_edge([0, 1, 0])))
        self.wait(2)

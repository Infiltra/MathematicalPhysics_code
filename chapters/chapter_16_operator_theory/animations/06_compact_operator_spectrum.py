import numpy as np
from manim import Axes, Create, Dot, RED, Scene, Text

class CompactOperatorSpectrum(Scene):
    def construct(self):
        axes = Axes(x_range=[0, 10], y_range=[0, 1.1], x_length=7, y_length=3.5)
        dots = [Dot(axes.c2p(n, 1 / n), color=RED) for n in range(1, 11)]
        self.play(Create(axes), *[Create(dot) for dot in dots], Create(Text("nonzero eigenvalues accumulate at 0").scale(0.42).to_edge([0, 1, 0])))
        self.wait(2)

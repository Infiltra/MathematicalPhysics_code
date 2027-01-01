import numpy as np
from manim import Axes, BLUE, Create, Dot, Scene, Text

class CompactSets(Scene):
    def construct(self):
        axes = Axes(x_range=[0, 1], y_range=[0, 1], x_length=6, y_length=4)
        dots = [Dot(axes.c2p(x, 0.5 + 0.45 * np.sin(8 * x)), color=BLUE) for x in np.linspace(0, 1, 25)]
        self.play(Create(axes), *[Create(dot) for dot in dots], Create(Text("bounded sequences have convergent subsequences").scale(0.38).to_edge([0, 1, 0])))
        self.wait(2)

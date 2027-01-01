import numpy as np
from manim import Axes, BLUE, Create, Scene, Text
class ExteriorCalculus(Scene):
    def construct(self):
        axes = Axes(x_range=[0, 2 * np.pi], y_range=[-1, 1], x_length=7, y_length=3.5)
        form = axes.plot(lambda x: np.cos(x), color=BLUE)
        self.play(Create(axes), Create(form), Create(Text("exterior derivative df").scale(0.5).to_edge([0, 1, 0])))
        self.wait(2)

import numpy as np
from manim import Axes, BLUE, Create, Scene, Text
class MultidimensionalDelta(Scene):
    def construct(self):
        axes = Axes(x_range=[-2, 2], y_range=[0, 4], x_length=6, y_length=4)
        peak = axes.plot(lambda x: np.exp(-x*x / 0.08), color=BLUE)
        self.play(Create(axes), Create(peak), Create(Text("normalized Gaussian concentrates at delta").scale(0.42).to_edge([0, 1, 0])))
        self.wait(2)

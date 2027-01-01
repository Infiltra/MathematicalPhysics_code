import math
import numpy as np
from manim import Axes, BLUE, Create, GREEN, Scene, Text

class PowerSeriesSolutions(Scene):
    def construct(self):
        axes = Axes(x_range=[0, 2], y_range=[0, 8], x_length=6, y_length=4)
        exact = axes.plot(lambda x: np.exp(x), color=GREEN)
        series = axes.plot(lambda x: sum(x**n / math.factorial(n) for n in range(6)), color=BLUE)
        self.play(Create(axes), Create(exact), Create(series), Create(Text("Taylor series approaches exp(x)").scale(0.45).to_edge([0, 1, 0])))
        self.wait(2)

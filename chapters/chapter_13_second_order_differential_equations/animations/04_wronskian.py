import numpy as np
from manim import Axes, BLUE, Create, GREEN, Scene, Text, Write

class Wronskian(Scene):
    def construct(self):
        axes = Axes(x_range=[-1, 1], y_range=[-3, 3], x_length=6, y_length=4)
        first = axes.plot(lambda x: np.exp(x), color=BLUE)
        second = axes.plot(lambda x: np.exp(-x), color=GREEN)
        self.play(Create(axes), Create(first), Create(second), Write(Text("independent solutions").scale(0.45).to_edge([0, 1, 0])))
        self.wait(2)

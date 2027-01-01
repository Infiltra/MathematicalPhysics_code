import numpy as np
from manim import Axes, BLUE, Create, GREEN, Scene, Text

class Classification(Scene):
    def construct(self):
        axes = Axes(x_range=[0, 1], y_range=[0, 1.2], x_length=6, y_length=4)
        volterra = axes.plot(lambda x: x, color=BLUE)
        fredholm = axes.plot(lambda x: 0.5, color=GREEN)
        self.play(Create(axes), Create(volterra), Create(fredholm), Create(Text("Volterra: [0,x]   Fredholm: [a,b]").scale(0.42).to_edge([0, 1, 0])))
        self.wait(2)

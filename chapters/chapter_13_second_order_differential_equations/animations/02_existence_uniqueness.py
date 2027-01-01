import numpy as np
from manim import Axes, BLUE, Create, GREEN, Scene, Text, Write

class ExistenceUniqueness(Scene):
    def construct(self):
        axes = Axes(x_range=[0, 1], y_range=[0, 3], x_length=6, y_length=4)
        title = Text("Picard iterates converge to the unique solution").scale(0.42).to_edge([0, 1, 0])
        exact = axes.plot(lambda x: np.exp(x), color=GREEN)
        iterate = axes.plot(lambda x: 1 + x + x**2 / 2 + x**3 / 6, color=BLUE)
        self.play(Create(axes), Create(title), Create(exact), Create(iterate), Write(Text("y'=y, y(0)=1").scale(0.4)))
        self.wait(2)

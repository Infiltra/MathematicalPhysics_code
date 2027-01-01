import numpy as np
from manim import Axes, BLUE, Create, GREEN, Scene, Text
class GreenFunctionsOdes(Scene):
    def construct(self):
        axes = Axes(x_range=[0, 1], y_range=[0, 0.15], x_length=7, y_length=3.5)
        solution = axes.plot(lambda x: x * (1 - x) / 2, color=GREEN)
        source = axes.plot(lambda x: 0.5, color=BLUE)
        self.play(Create(axes), Create(solution), Create(source), Create(Text("y=G*f solves -y''=f").scale(0.45).to_edge([0, 1, 0])))
        self.wait(2)

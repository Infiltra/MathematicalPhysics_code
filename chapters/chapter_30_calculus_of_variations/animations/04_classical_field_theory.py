import numpy as np
from manim import Axes, BLUE, Create, Scene, Text
class ClassicalFieldTheory(Scene):
    def construct(self):
        axes = Axes(x_range=[0, 2 * np.pi], y_range=[-1, 1], x_length=7, y_length=3.5)
        field = axes.plot(lambda x: np.sin(x), color=BLUE)
        self.play(Create(axes), Create(field), Create(Text("field configurations are varied in the action").scale(0.4).to_edge([0, 1, 0])))
        self.wait(2)

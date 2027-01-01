import numpy as np
from manim import Axes, BLUE, Create, GREEN, Scene, Text
class CartesianSeparation(Scene):
    def construct(self):
        axes = Axes(x_range=[0, 1], y_range=[0, 4], x_length=6, y_length=4)
        x_factor = axes.plot(lambda x: np.sin(np.pi * x), color=BLUE)
        y_factor = axes.plot(lambda x: np.sinh(np.pi * x), color=GREEN)
        self.play(Create(axes), Create(x_factor), Create(y_factor), Create(Text("u(x,y)=X(x)Y(y)").scale(0.5).to_edge([0, 1, 0])))
        self.wait(2)

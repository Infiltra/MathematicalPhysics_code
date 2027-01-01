import numpy as np
from manim import Axes, BLUE, Create, GREEN, Scene, Text

class SturmLiouvilleProperties(Scene):
    def construct(self):
        axes = Axes(x_range=[0, np.pi], y_range=[-1.2, 1.2], x_length=7, y_length=3.5)
        first = axes.plot(lambda x: np.sin(x), color=BLUE)
        second = axes.plot(lambda x: np.sin(2 * x), color=GREEN)
        self.play(Create(axes), Create(first), Create(second), Create(Text("orthogonal modes under the weighted inner product").scale(0.38).to_edge([0, 1, 0])))
        self.wait(2)

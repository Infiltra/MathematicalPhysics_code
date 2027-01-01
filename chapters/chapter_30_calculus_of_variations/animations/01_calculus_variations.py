import numpy as np
from manim import Axes, BLUE, Create, GREEN, Scene, Text
class CalculusVariations(Scene):
    def construct(self):
        axes = Axes(x_range=[0, 1], y_range=[0, 1.3], x_length=6, y_length=4)
        straight = axes.plot(lambda x: x, color=GREEN)
        perturbed = axes.plot(lambda x: x + 0.1 * np.sin(np.pi * x), color=BLUE)
        self.play(Create(axes), Create(straight), Create(perturbed), Create(Text("stationary action selects the straight path").scale(0.4).to_edge([0, 1, 0])))
        self.wait(2)

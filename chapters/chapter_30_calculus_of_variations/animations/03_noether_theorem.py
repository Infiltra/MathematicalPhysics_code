import numpy as np
from manim import Axes, BLUE, Create, Scene, Text
class NoetherTheorem(Scene):
    def construct(self):
        axes = Axes(x_range=[0, 2 * np.pi], y_range=[0, 1.2], x_length=7, y_length=3.5)
        energy = axes.plot(lambda t: 0.5 + 0 * t, color=BLUE)
        self.play(Create(axes), Create(energy), Create(Text("time symmetry → conserved energy").scale(0.5).to_edge([0, 1, 0])))
        self.wait(2)

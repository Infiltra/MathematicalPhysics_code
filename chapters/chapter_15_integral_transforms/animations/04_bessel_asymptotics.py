import numpy as np
from manim import Axes, BLUE, Create, GREEN, Scene, Text

class BesselAsymptotics(Scene):
    def construct(self):
        axes = Axes(x_range=[5, 50], y_range=[-0.5, 0.5], x_length=7, y_length=3.5)
        exact = axes.plot(lambda z: np.sqrt(2 / (np.pi * z)) * np.cos(z - 3 * np.pi / 4), color=BLUE)
        envelope = axes.plot(lambda z: np.sqrt(2 / (np.pi * z)), color=GREEN)
        self.play(Create(axes), Create(exact), Create(envelope), Create(Text("oscillation with decaying envelope").scale(0.42).to_edge([0, 1, 0])))
        self.wait(2)

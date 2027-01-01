import numpy as np
from manim import Axes, BLUE, Create, Scene, Text
class SphericalSeparation(Scene):
    def construct(self):
        axes = Axes(x_range=[0, np.pi], y_range=[-1, 1], x_length=7, y_length=3.5)
        harmonic = axes.plot(lambda theta: np.cos(theta), color=BLUE)
        self.play(Create(axes), Create(harmonic), Create(Text("Y₁₀(theta) proportional to cos(theta)").scale(0.42).to_edge([0, 1, 0])))
        self.wait(2)

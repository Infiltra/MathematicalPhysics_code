import numpy as np
from manim import Axes, BLUE, Create, Scene, Text
class KnownPdes(Scene):
    def construct(self):
        axes = Axes(x_range=[0, 2 * np.pi], y_range=[-1, 1], x_length=7, y_length=3.5)
        wave = axes.plot(lambda x: np.sin(x), color=BLUE)
        self.play(Create(axes), Create(wave), Create(Text("traveling waves solve transport PDEs").scale(0.42).to_edge([0, 1, 0])))
        self.wait(2)

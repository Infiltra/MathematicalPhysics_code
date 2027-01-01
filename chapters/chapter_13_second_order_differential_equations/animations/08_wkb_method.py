import numpy as np
from manim import Axes, BLUE, Create, Scene, Text

class WkbMethod(Scene):
    def construct(self):
        axes = Axes(x_range=[0, 4], y_range=[-1.5, 1.5], x_length=7, y_length=3.5)
        wave = axes.plot(lambda x: np.sin(2 * (x + 0.1)**1.5 / 3) / (x + 0.1)**0.25, color=BLUE)
        self.play(Create(axes), Create(wave), Create(Text("WKB: changing phase and amplitude").scale(0.42).to_edge([0, 1, 0])))
        self.wait(2)

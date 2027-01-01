import numpy as np
from manim import Axes, BLUE, Create, Scene, Text
class KnownOdes(Scene):
    def construct(self):
        axes = Axes(x_range=[0, 1], y_range=[0, 6], x_length=6, y_length=4)
        flow = axes.plot(lambda x: 2 * np.exp(x), color=BLUE)
        self.play(Create(axes), Create(flow), Create(Text("ODE flow y(t)=y₀ exp(t)").scale(0.45).to_edge([0, 1, 0])))
        self.wait(2)

import numpy as np
from manim import Axes, BLUE, Create, Scene, Text
class CovariantGeodesics(Scene):
    def construct(self):
        axes = Axes(x_range=[-1.5, 1.5], y_range=[-1.5, 1.5], x_length=5, y_length=5)
        path = axes.plot_parametric_curve(lambda t: [np.cos(t), np.sin(t)], t_range=[0, np.pi], color=BLUE)
        self.play(Create(axes), Create(path), Create(Text("geodesic: intrinsic acceleration vanishes").scale(0.4).to_edge([0, 1, 0])))
        self.wait(2)

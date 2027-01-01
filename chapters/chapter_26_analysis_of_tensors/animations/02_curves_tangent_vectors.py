import numpy as np
from manim import Axes, BLUE, Create, Arrow, Scene, Text
class CurvesTangentVectors(Scene):
    def construct(self):
        axes = Axes(x_range=[-1.5, 1.5], y_range=[-1.5, 1.5], x_length=5, y_length=5)
        curve = axes.plot_parametric_curve(lambda t: [np.cos(t), np.sin(t)], t_range=[0, 2 * np.pi], color=BLUE)
        tangent = Arrow(axes.c2p(1, 0), axes.c2p(1, 1), color='#ff0000')
        self.play(Create(axes), Create(curve), Create(tangent), Create(Text("tangent vector gamma dot").scale(0.45).to_edge([0, 1, 0])))
        self.wait(2)

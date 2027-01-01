import numpy as np
from manim import Axes, BLUE, Create, Scene, Text

class AnalyticComplexOdes(Scene):
    def construct(self):
        axes = Axes(x_range=[-2, 2], y_range=[-2, 2], x_length=6, y_length=4)
        spiral = axes.plot_parametric_curve(lambda t: [np.exp(0.15 * t) * np.cos(t), np.exp(0.15 * t) * np.sin(t)], t_range=[-5, 5], color=BLUE)
        self.play(Create(axes), Create(spiral), Create(Text("complex exponential flow").scale(0.45).to_edge([0, 1, 0])))
        self.wait(2)

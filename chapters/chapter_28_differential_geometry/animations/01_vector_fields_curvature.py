import numpy as np
from manim import Axes, BLUE, Create, Scene, Text
class VectorFieldsCurvature(Scene):
    def construct(self):
        axes = Axes(x_range=[-2, 2], y_range=[-2, 2], x_length=5, y_length=5)
        circle = axes.plot_parametric_curve(lambda t: [np.cos(t), np.sin(t)], t_range=[0, 2 * np.pi], color=BLUE)
        self.play(Create(axes), Create(circle), Create(Text("curvature bends the tangent field").scale(0.45).to_edge([0, 1, 0])))
        self.wait(2)

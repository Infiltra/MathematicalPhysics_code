import numpy as np
from manim import Axes, BLUE, Create, Scene, Text
class LieGroupsAlgebras(Scene):
    def construct(self):
        axes = Axes(x_range=[-1, 1], y_range=[-1, 1], x_length=5, y_length=4)
        circle = axes.plot_parametric_curve(lambda t: [np.cos(t), np.sin(t)], t_range=[0, 2 * np.pi], color=BLUE)
        self.play(Create(axes), Create(circle), Create(Text("exp maps the algebra to the group").scale(0.45).to_edge([0, 1, 0])))
        self.wait(2)

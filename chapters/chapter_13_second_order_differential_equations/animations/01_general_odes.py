import numpy as np
from manim import Axes, BLUE, Create, MathTex, Scene, Text, Write

class GeneralOdes(Scene):
    def construct(self):
        axes = Axes(x_range=[-2, 2], y_range=[-2, 2], x_length=6, y_length=4)
        title = Text("Second-order ODE as a phase-space system").scale(0.45).to_edge([0, 1, 0])
        curve = axes.plot_parametric_curve(lambda t: [np.cos(t), -np.sin(t)], t_range=[0, 2 * np.pi], color=BLUE)
        self.play(Create(axes), Create(title), Create(curve), Write(MathTex(r"Y'=AY")))
        self.wait(2)

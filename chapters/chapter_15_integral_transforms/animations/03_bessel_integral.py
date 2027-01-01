import numpy as np
from manim import Axes, BLUE, Create, Scene, Text

class BesselIntegral(Scene):
    def construct(self):
        axes = Axes(x_range=[0, np.pi], y_range=[-1.2, 1.2], x_length=7, y_length=3.5)
        integrand = axes.plot(lambda t: np.cos(t - 2 * np.sin(t)), color=BLUE)
        self.play(Create(axes), Create(integrand), Create(Text("J₁(2) as an oscillatory integral").scale(0.42).to_edge([0, 1, 0])))
        self.wait(2)

import numpy as np
from manim import Axes, BLUE, Create, MathTex, Scene, Text, Write

class SecondOrderLinear(Scene):
    def construct(self):
        axes = Axes(x_range=[0, 2 * np.pi], y_range=[-1.2, 1.2], x_length=7, y_length=3.5)
        wave = axes.plot(lambda t: np.cos(2 * t), color=BLUE)
        self.play(Create(axes), Create(wave), Write(MathTex(r"y''+\omega^2y=0")), Create(Text("constant energy").scale(0.4).to_edge([0, 1, 0])))
        self.wait(2)

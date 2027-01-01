from manim import Axes, Create, Dot, RED, Scene, Text

class OperatorSpectra(Scene):
    def construct(self):
        axes = Axes(x_range=[0, 4], y_range=[-1, 1], x_length=6, y_length=3)
        dots = [Dot(axes.c2p(value, 0), color=RED) for value in (2, 3)]
        self.play(Create(axes), *[Create(dot) for dot in dots], Create(Text("spectrum: values where the resolvent fails").scale(0.42).to_edge([0, 1, 0])))
        self.wait(2)

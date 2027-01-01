from manim import Axes, Create, Dot, RED, Scene, Text

class FuchsianEquations(Scene):
    def construct(self):
        axes = Axes(x_range=[-1, 2], y_range=[-1, 2], x_length=6, y_length=4)
        singular = Dot(axes.c2p(0, 0), color=RED)
        self.play(Create(axes), Create(singular), Create(Text("regular singular point x=0").scale(0.45).to_edge([0, 1, 0])))
        self.wait(2)

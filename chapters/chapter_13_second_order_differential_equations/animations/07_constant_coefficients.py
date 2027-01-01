from manim import Axes, BLUE, Create, Dot, RED, Scene, Text

class ConstantCoefficients(Scene):
    def construct(self):
        axes = Axes(x_range=[-3, 1], y_range=[-3, 3], x_length=6, y_length=4)
        roots = [Dot(axes.c2p(-1, 2), color=RED), Dot(axes.c2p(-1, -2), color=RED)]
        self.play(Create(axes), *[Create(dot) for dot in roots], Create(Text("roots of r²+2r+5=0").scale(0.45).to_edge([0, 1, 0])))
        self.wait(2)

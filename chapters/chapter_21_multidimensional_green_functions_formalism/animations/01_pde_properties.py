from manim import Axes, Create, Dot, RED, Scene, Text
class PdeProperties(Scene):
    def construct(self):
        axes = Axes(x_range=[-2, 2], y_range=[-2, 2], x_length=6, y_length=4)
        points = [Dot(axes.c2p(-1, 1), color=RED), Dot(axes.c2p(0, 0), color=RED), Dot(axes.c2p(1, -1), color=RED)]
        self.play(Create(axes), *[Create(point) for point in points], Create(Text("elliptic / parabolic / hyperbolic classes").scale(0.4).to_edge([0, 1, 0])))
        self.wait(2)

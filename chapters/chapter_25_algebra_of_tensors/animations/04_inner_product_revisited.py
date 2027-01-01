from manim import Arrow, BLUE, Create, GREEN, Scene, Text
class InnerProductRevisited(Scene):
    def construct(self):
        first = Arrow([-2, 0, 0], [1, 1, 0], color=BLUE)
        second = Arrow([-2, 0, 0], [1, -1, 0], color=GREEN)
        self.play(Create(first), Create(second), Create(Text("metric-dependent inner product").scale(0.48).to_edge([0, 1, 0])))
        self.wait(2)

from manim import Arrow, BLUE, Create, Scene, Text
class DifferentialMap(Scene):
    def construct(self):
        arrow = Arrow([-2, -1, 0], [2, 1, 0], color=BLUE)
        self.play(Create(arrow), Create(Text("dFₚ maps tangent vectors linearly").scale(0.48).to_edge([0, 1, 0])))
        self.wait(2)

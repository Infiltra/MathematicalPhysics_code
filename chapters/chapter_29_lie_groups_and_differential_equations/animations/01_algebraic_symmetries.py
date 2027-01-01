from manim import Arrow, BLUE, Create, Scene, Text
class AlgebraicSymmetries(Scene):
    def construct(self):
        arrow = Arrow([-2, 0, 0], [2, 0, 0], color=BLUE)
        self.play(Create(arrow), Create(Text("scaling maps solutions to solutions").scale(0.48).to_edge([0, 1, 0])))
        self.wait(2)

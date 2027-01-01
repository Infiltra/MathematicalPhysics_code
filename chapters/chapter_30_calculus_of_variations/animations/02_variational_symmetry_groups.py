from manim import Arrow, BLUE, Create, Scene, Text
class VariationalSymmetryGroups(Scene):
    def construct(self):
        arrow = Arrow([-2, 0, 0], [2, 0, 0], color=BLUE)
        self.play(Create(arrow), Create(Text("translation leaves the free-particle Lagrangian unchanged").scale(0.38).to_edge([0, 1, 0])))
        self.wait(2)

from manim import Create, Line, Scene, Text
class ExteriorAlgebra(Scene):
    def construct(self):
        first = Line([-1, 0, 0], [1, 0, 0])
        second = Line([0, -1, 0], [0, 1, 0])
        self.play(Create(first), Create(second), Create(Text("v wedge w changes sign when v and w swap").scale(0.4).to_edge([0, 1, 0])))
        self.wait(2)

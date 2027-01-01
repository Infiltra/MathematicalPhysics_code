from manim import Create, Line, Scene, Text
class TensorSymmetries(Scene):
    def construct(self):
        lines = [Line([-2, -1, 0], [2, 1, 0]), Line([-2, 1, 0], [2, -1, 0])]
        self.play(*[Create(line) for line in lines], Create(Text("symmetric + antisymmetric parts").scale(0.48).to_edge([0, 1, 0])))
        self.wait(2)

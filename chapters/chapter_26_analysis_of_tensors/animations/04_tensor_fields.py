from manim import Arrow, BLUE, Create, Scene, Text
class TensorFields(Scene):
    def construct(self):
        arrows = [Arrow([-2 + i, -1, 0], [-2 + i, 1, 0], color=BLUE) for i in range(5)]
        self.play(*[Create(arrow) for arrow in arrows], Create(Text("a tensor assigns data at every point").scale(0.45).to_edge([0, 1, 0])))
        self.wait(2)

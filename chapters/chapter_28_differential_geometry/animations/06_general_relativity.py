from manim import Arrow, BLUE, Create, Scene, Text
class GeneralRelativity(Scene):
    def construct(self):
        arrows = [Arrow([-3 + i * 1.5, -1, 0], [-3 + i * 1.5, 1, 0], color=BLUE) for i in range(5)]
        self.play(*[Create(arrow) for arrow in arrows], Create(Text("matter curves spacetime").scale(0.5).to_edge([0, 1, 0])))
        self.wait(2)

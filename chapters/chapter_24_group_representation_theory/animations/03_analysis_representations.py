from manim import Arrow, BLUE, Create, Scene, Text
class AnalysisRepresentations(Scene):
    def construct(self):
        arrows = [Arrow([-3, y, 0], [0, y, 0], color=BLUE) for y in (1, 0, -1)]
        self.play(*[Create(arrow) for arrow in arrows], Create(Text("V = direct sum of invariant components").scale(0.45).to_edge([0, 1, 0])))
        self.wait(2)

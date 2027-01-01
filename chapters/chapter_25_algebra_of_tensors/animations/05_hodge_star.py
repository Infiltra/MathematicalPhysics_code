from manim import Create, Line, Scene, Text
class HodgeStar(Scene):
    def construct(self):
        lines = [Line([-1, 0, 0], [1, 0, 0]), Line([0, -1, 0], [0, 1, 0])]
        self.play(*[Create(line) for line in lines], Create(Text("star maps 1-forms to oriented 2-forms").scale(0.42).to_edge([0, 1, 0])))
        self.wait(2)

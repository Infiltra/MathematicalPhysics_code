from manim import Arrow, BLUE, Create, Scene, Text, Write
class FormalConsiderations(Scene):
    def construct(self):
        arrow = Arrow([-3, 0, 0], [3, 0, 0], color=BLUE)
        self.play(Create(arrow), Write(Text("L⁻¹ = G").scale(0.7).to_edge([0, 1, 0])))
        self.wait(2)

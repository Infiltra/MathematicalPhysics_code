from manim import Arrow, BLUE, Create, Scene, Text, Write

class CompactSpectralTheorem(Scene):
    def construct(self):
        arrows = [Arrow([-2 + i * 1.4, 0, 0], [-2 + i * 1.4, value, 0], color=BLUE) for i, value in enumerate([2.5, 1.7, 0.9])]
        self.play(*[Create(arrow) for arrow in arrows], Write(Text("A = Σ λₙ |n><n|").scale(0.55).to_edge([0, 1, 0])))
        self.wait(2)

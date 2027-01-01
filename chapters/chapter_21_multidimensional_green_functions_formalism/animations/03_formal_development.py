from manim import Arrow, BLUE, Create, Scene, Text, Write
class FormalDevelopment(Scene):
    def construct(self):
        arrows = [Arrow([-3 + 3 * i, 0, 0], [-1.5 + 3 * i, 0, 0], color=BLUE) for i in range(2)]
        self.play(*[Create(arrow) for arrow in arrows], Write(Text("L G = delta,   G = L⁻¹").scale(0.55).to_edge([0, 1, 0])))
        self.wait(2)

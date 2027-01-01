from manim import Arrow, BLUE, Create, Scene, Text, Write

class FredholmEquations(Scene):
    def construct(self):
        arrows = [Arrow([-3, y, 0], [3, y + shift, 0], color=BLUE) for y, shift in [(1, 0.5), (0, -0.2), (-1, 0.4)]]
        self.play(*[Create(arrow) for arrow in arrows], Write(Text("(I − λK)u = f").scale(0.6).to_edge([0, 1, 0])))
        self.wait(2)

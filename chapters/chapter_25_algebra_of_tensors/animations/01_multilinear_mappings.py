from manim import Arrow, BLUE, Create, Scene, Text
class MultilinearMappings(Scene):
    def construct(self):
        arrows = [Arrow([-3, 1 - i, 0], [0, 0, 0], color=BLUE) for i in range(2)]
        self.play(*[Create(arrow) for arrow in arrows], Create(Text("T(v,w) is linear in each slot").scale(0.48).to_edge([0, 1, 0])))
        self.wait(2)

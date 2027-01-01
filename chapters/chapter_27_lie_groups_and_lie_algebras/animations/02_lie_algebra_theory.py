from manim import Arrow, BLUE, Create, Scene, Text
class LieAlgebraTheory(Scene):
    def construct(self):
        arrows = [Arrow([-3, 1, 0], [0, 0, 0], color=BLUE), Arrow([-3, -1, 0], [0, 0, 0], color=BLUE)]
        self.play(*[Create(arrow) for arrow in arrows], Create(Text("[X,Y]=XY-YX").scale(0.6).to_edge([0, 1, 0])))
        self.wait(2)

from manim import Arrow, BLUE, Create, Scene, Text
class LieAlgebraRepresentations(Scene):
    def construct(self):
        arrows = [Arrow([-3, 1, 0], [0, 0, 0], color=BLUE), Arrow([-3, -1, 0], [0, 0, 0], color=BLUE)]
        self.play(*[Create(arrow) for arrow in arrows], Create(Text("rho([X,Y])=[rho(X),rho(Y)]").scale(0.45).to_edge([0, 1, 0])))
        self.wait(2)

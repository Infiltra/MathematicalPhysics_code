from manim import Circle, Create, Dot, Scene, Text
class CompactLieRepresentations(Scene):
    def construct(self):
        self.play(Create(Circle(radius=1.6)), Create(Dot([1.6, 0, 0], color='#ff0000')), Create(Text("unitary representation stays on the circle").scale(0.42).to_edge([0, 1, 0])))
        self.wait(2)

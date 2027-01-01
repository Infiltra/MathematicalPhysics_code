from manim import Create, Dot, Scene, Text
class CentralTheorems(Scene):
    def construct(self):
        dots = [Dot([-2 + i * 1.3, 0, 0], color='#ff0000') for i in range(4)]
        self.play(*[Create(dot) for dot in dots], Create(Text("group averaging produces an invariant").scale(0.45).to_edge([0, 1, 0])))
        self.wait(2)

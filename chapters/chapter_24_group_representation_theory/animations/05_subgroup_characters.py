from manim import Create, Dot, Scene, Text
class SubgroupCharacters(Scene):
    def construct(self):
        dots = [Dot([-2 + i * 2, 0, 0]) for i in range(2)]
        self.play(*[Create(dot) for dot in dots], Create(Text("restricting a character to H").scale(0.5).to_edge([0, 1, 0])))
        self.wait(2)

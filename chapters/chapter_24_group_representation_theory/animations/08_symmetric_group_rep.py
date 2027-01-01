from manim import Create, Dot, Scene, Text
class SymmetricGroupRep(Scene):
    def construct(self):
        dots = [Dot([-2 + i * 2, 0, 0]) for i in range(3)]
        self.play(*[Create(dot) for dot in dots], Create(Text("permutation representation of S₃").scale(0.45).to_edge([0, 1, 0])))
        self.play(dots[0].animate.move_to(dots[1].get_center()), dots[1].animate.move_to(dots[0].get_center()))
        self.wait(2)

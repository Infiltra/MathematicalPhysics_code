from manim import BLUE, Create, Dot, Line, Scene, Text
class Subgroups(Scene):
    def construct(self):
        outer = [Dot([1.5 * __import__('math').cos(k * __import__('math').pi / 2), 1.5 * __import__('math').sin(k * __import__('math').pi / 2), 0], color=BLUE) for k in range(4)]
        inner = [Dot([0.75 * __import__('math').cos(k * __import__('math').pi), 0.75 * __import__('math').sin(k * __import__('math').pi), 0], color='#ff0000') for k in range(2)]
        self.play(*[Create(dot) for dot in outer + inner], Create(Text("H={e,r²} is a subgroup of C₄").scale(0.45).to_edge([0, 1, 0])))
        self.wait(2)

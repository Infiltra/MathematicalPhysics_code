from manim import Create, Square, Scene, Text
class GroupAlgebra(Scene):
    def construct(self):
        squares = [Square(side_length=1).shift([-2 + i * 2, 0, 0]) for i in range(3)]
        self.play(*[Create(square) for square in squares], Create(Text("linear combinations of group elements").scale(0.42).to_edge([0, 1, 0])))
        self.wait(2)

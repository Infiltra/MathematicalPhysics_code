from manim import BLUE, Create, MathTex, Matrix, Scene, RIGHT


class MatrixOperations(Scene):
    def construct(self):
        matrix = Matrix([["2", "1"], ["1", "3"]], color=BLUE)
        label = MathTex("Av").next_to(matrix, RIGHT)
        self.play(Create(matrix), Create(label))
        self.wait(2)


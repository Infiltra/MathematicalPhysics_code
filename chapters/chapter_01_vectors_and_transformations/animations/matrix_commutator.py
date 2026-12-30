from manim import BLUE, GREEN, Create, MathTex, Scene, Square


class MatrixCommutator(Scene):
    def construct(self):
        left = Square(side_length=1.5, color=BLUE)
        right = Square(side_length=1.5, color=GREEN).shift([2.5, 0, 0])
        label = MathTex("AB-BA=[A,B]")
        self.play(Create(left), Create(right), Create(label))
        self.wait(2)


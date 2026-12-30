from manim import BLUE, GREEN, Create, MathTex, Scene, Square


class SpectralDecomposition(Scene):
    def construct(self):
        component_a = Square(side_length=1.5, color=BLUE).shift([-1.2, 0, 0])
        component_b = Square(side_length=1.0, color=GREEN).shift([1.2, 0, 0])
        self.play(Create(component_a), Create(component_b))
        self.play(Create(MathTex("A=\\sum_i \\lambda_i P_i")))
        self.wait(2)


from manim import BLUE, GREEN, Create, MathTex, NumberPlane, Scene, Arrow, ORIGIN


class IndependenceAndBasis(Scene):
    def construct(self):
        plane = NumberPlane(x_range=[-3, 4], y_range=[-3, 4], background_line_style={"stroke_opacity": 0.3})
        u = Arrow(ORIGIN, [1, 1, 0], buff=0, color=BLUE)
        v = Arrow(ORIGIN, [1, -1, 0], buff=0, color=GREEN)
        self.play(Create(plane), Create(u), Create(v))
        self.play(Create(MathTex("c_1u+c_2v")))
        self.wait(2)


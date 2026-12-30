from manim import BLUE, RED, Circle, Create, Dot, MathTex, Scene


class ResiduePoles(Scene):
    def construct(self):
        pole = Dot(color=RED)
        circle = Circle(radius=1.5, color=BLUE)
        self.play(Create(pole), Create(circle), Create(MathTex("Res(f,z_0)")))
        self.wait(2)


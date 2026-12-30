from manim import BLUE, GREEN, RED, Circle, Create, Dot, MathTex, Scene


class ResidueContour(Scene):
    def construct(self):
        circle = Circle(radius=2, color=BLUE)
        pole = Dot(color=RED)
        label = MathTex("\\oint_\\gamma f(z)dz = 2\\pi i\\,Res(f, z_0)")
        self.play(Create(circle), Create(pole))
        self.play(Create(label))
        self.wait(2)


from manim import BLUE, GREEN, Create, MathTex, NumberPlane, Scene


class LegendrePolynomials(Scene):
    def construct(self):
        axes = NumberPlane(x_range=[-3, 3], y_range=[-2, 3], background_line_style={"stroke_opacity": 0.25})
        p0 = axes.plot(lambda x: 1, x_range=[-2, 2], color=BLUE)
        p1 = axes.plot(lambda x: x, x_range=[-2, 2], color=GREEN)
        self.play(Create(axes), Create(p0))
        self.play(Create(p1), Create(MathTex("P_0(x)=1,\\quad P_1(x)=x")))
        self.wait(2)


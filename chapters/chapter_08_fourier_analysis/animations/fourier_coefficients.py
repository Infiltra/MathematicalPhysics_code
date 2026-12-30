from manim import BLUE, Create, MathTex, NumberPlane, Scene


class FourierCoefficients(Scene):
    def construct(self):
        axes = NumberPlane(x_range=[-3, 3], y_range=[-2, 2], background_line_style={"stroke_opacity": 0.25})
        curve = axes.plot(lambda x: x*x/2, x_range=[-2, 2], color=BLUE)
        self.play(Create(axes), Create(curve), Create(MathTex("a_n=\\frac{1}{\\pi}\\int f(x)\\cos(nx)dx")))
        self.wait(2)


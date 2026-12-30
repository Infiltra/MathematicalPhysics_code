from manim import BLUE, Create, MathTex, NumberPlane, Scene


class RealIntegral(Scene):
    def construct(self):
        axes = NumberPlane(x_range=[-4, 4], y_range=[-1, 3], background_line_style={"stroke_opacity": 0.25})
        curve = axes.plot(lambda x: 1/(1+x*x), x_range=[-3.5, 3.5], color=BLUE)
        self.play(Create(axes), Create(curve), Create(MathTex("\\int_{-\\infty}^{\\infty}\\frac{dx}{x^2+a^2}=\\frac{\\pi}{a}")))
        self.wait(2)


from manim import BLUE, GREEN, Create, MathTex, NumberPlane, Scene


class TaylorSeries(Scene):
    def construct(self):
        axes = NumberPlane(x_range=[-3, 3], y_range=[-1, 6], background_line_style={"stroke_opacity": 0.25})
        exact = axes.plot(lambda x: __import__('math').exp(x), x_range=[-2, 1.5], color=BLUE)
        quadratic = axes.plot(lambda x: 1+x+x*x/2, x_range=[-2, 1.5], color=GREEN)
        self.play(Create(axes), Create(exact), Create(quadratic), Create(MathTex("e^x=\\sum_{n=0}^\\infty x^n/n!")))
        self.wait(2)


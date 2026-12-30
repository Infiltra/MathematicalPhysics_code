from manim import BLUE, GREEN, Create, MathTex, NumberPlane, Scene


class L2InnerProduct(Scene):
    def construct(self):
        axes = NumberPlane(x_range=[-3, 3], y_range=[-1, 3], background_line_style={"stroke_opacity": 0.25})
        first = axes.plot(lambda x: __import__('math').exp(-x*x), x_range=[-2.5, 2.5], color=BLUE)
        second = axes.plot(lambda x: x*__import__('math').exp(-x*x), x_range=[-2.5, 2.5], color=GREEN)
        self.play(Create(axes), Create(first), Create(second), Create(MathTex("\\langle f,g\\rangle")))
        self.wait(2)


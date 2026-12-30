from manim import BLUE, GREEN, Create, MathTex, NumberPlane, Scene


class LegendreExpansion(Scene):
    def construct(self):
        axes = NumberPlane(x_range=[-3, 3], y_range=[-2, 4], background_line_style={"stroke_opacity": 0.25})
        target = axes.plot(lambda x: __import__('math').exp(x/2), x_range=[-2, 2], color=BLUE)
        approximation = axes.plot(lambda x: 1 + x/2 + x*x/8, x_range=[-2, 2], color=GREEN)
        self.play(Create(axes), Create(target), Create(approximation), Create(MathTex("f=\\sum_n c_nP_n")))
        self.wait(2)


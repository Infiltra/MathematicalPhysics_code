from manim import BLUE, Create, MathTex, NumberPlane, Scene


class ContinuousIndex(Scene):
    def construct(self):
        axes = NumberPlane(x_range=[-3, 3], y_range=[-1, 2], background_line_style={"stroke_opacity": 0.25})
        curve = axes.plot(lambda x: __import__('math').exp(-x*x), x_range=[-2.5, 2.5], color=BLUE)
        self.play(Create(axes), Create(curve), Create(MathTex("|f\\rangle=\\int f(x)|x\\rangle dx")))
        self.wait(2)


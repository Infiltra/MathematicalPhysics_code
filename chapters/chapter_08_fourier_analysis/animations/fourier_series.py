from manim import BLUE, Create, MathTex, NumberPlane, Scene


class FourierSeries(Scene):
    def construct(self):
        axes = NumberPlane(x_range=[-4, 4], y_range=[-2, 2], background_line_style={"stroke_opacity": 0.25})
        first = axes.plot(lambda x: 4 / 3.14159 * __import__('math').sin(x), x_range=[-3.5, 3.5], color=BLUE)
        third = axes.plot(lambda x: 4 / 3.14159 * (__import__('math').sin(x) + __import__('math').sin(3*x)/3), x_range=[-3.5, 3.5], color=BLUE)
        self.play(Create(axes), Create(first))
        self.play(Create(third), Create(MathTex("f(x)=\\sum_n b_n\\sin(nx)")))
        self.wait(2)


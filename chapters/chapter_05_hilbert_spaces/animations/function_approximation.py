from manim import BLUE, GREEN, Create, MathTex, NumberPlane, Scene


class FunctionApproximation(Scene):
    def construct(self):
        axes = NumberPlane(x_range=[-4, 4], y_range=[-2, 3], background_line_style={"stroke_opacity": 0.25})
        target = axes.plot(lambda x: 1.2 - 0.12 * x**2, color=BLUE, x_range=[-3.5, 3.5])
        approximation = axes.plot(lambda x: 1.2 - 0.12 * x**2 + 0.12 * x**4 / 8, color=GREEN, x_range=[-3.5, 3.5])
        self.play(Create(axes), Create(target))
        self.play(Create(approximation), Create(MathTex("f \\approx \\sum c_n \\phi_n")))
        self.wait(2)


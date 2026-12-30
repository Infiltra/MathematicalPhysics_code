from manim import BLUE, GREEN, Create, MathTex, NumberPlane, Scene


class DistributionalDerivative(Scene):
    def construct(self):
        axes = NumberPlane(x_range=[-3, 3], y_range=[-1, 3], background_line_style={"stroke_opacity": 0.25})
        step = axes.plot(lambda x: 0.5*(1+__import__('math').tanh(2*x)), x_range=[-2.5, 2.5], color=BLUE)
        derivative = axes.plot(lambda x: 1/(2*__import__('math').cosh(2*x)**2), x_range=[-2.5, 2.5], color=GREEN)
        self.play(Create(axes), Create(step), Create(derivative), Create(MathTex("D H=\\delta")))
        self.wait(2)


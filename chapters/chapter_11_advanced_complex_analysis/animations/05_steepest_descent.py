from manim import BLUE, GREEN, Create, MathTex, Axes, Scene

class SteepestDescent(Scene):
    def construct(self):
        axes = Axes(x_range=[-3, 3], y_range=[0, 5, 1], axis_config={"include_numbers": True})
        broad = axes.plot(lambda x: 2.5*__import__('math').exp(-x*x), x_range=[-2.5, 2.5], color=BLUE)
        narrow = axes.plot(lambda x: 4*__import__('math').exp(-5*x*x), x_range=[-2.5, 2.5], color=GREEN)
        self.play(Create(axes), Create(broad), Create(narrow), Create(MathTex(r"e^{-\\lambda\\phi(x)}")))
        self.wait(2)


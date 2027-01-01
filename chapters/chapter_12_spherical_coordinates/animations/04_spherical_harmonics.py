from manim import BLUE, GREEN, Create, MathTex, Axes, Scene

class SphericalHarmonics(Scene):
    def construct(self):
        axes = Axes(x_range=[-3.2, 3.2], y_range=[-1.2, 1.2], axis_config={"include_numbers": True})
        y10 = axes.plot(lambda t: __import__('math').cos(t), x_range=[-3.1, 3.1], color=BLUE)
        y11 = axes.plot(lambda t: __import__('math').sin(t), x_range=[-3.1, 3.1], color=GREEN)
        self.play(Create(axes), Create(y10), Create(y11), Create(MathTex(r"\\langle Y_{10},Y_{11}\\rangle=0")))
        self.wait(2)


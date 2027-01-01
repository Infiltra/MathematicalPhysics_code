from manim import BLUE, Create, MathTex, Axes, Scene

class AngularLaplacian(Scene):
    def construct(self):
        axes = Axes(x_range=[-3.2, 3.2], y_range=[-1.2, 1.2], axis_config={"include_numbers": True})
        curve = axes.plot(lambda t: __import__('math').cos(t), x_range=[-3.1, 3.1], color=BLUE)
        self.play(Create(axes), Create(curve), Create(MathTex(r"\\Delta_\\Omega Y_{10}=-2Y_{10}")))
        self.wait(2)


from manim import BLUE, GREEN, Create, MathTex, Axes, Scene

class AnalyticContinuation(Scene):
    def construct(self):
        axes = Axes(x_range=[0, 1.5, .5], y_range=[0, 6, 2], axis_config={"include_numbers": True})
        exact = axes.plot(lambda x: 1/(1-x), x_range=[0, .8], color=GREEN)
        partial = axes.plot(lambda x: sum(x**n for n in range(5)), x_range=[0, .8], color=BLUE)
        self.play(Create(axes), Create(partial), Create(exact), Create(MathTex(r"\\sum z^n=1/(1-z)")))
        self.wait(2)


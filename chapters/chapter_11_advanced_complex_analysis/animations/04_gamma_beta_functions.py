from manim import BLUE, Create, MathTex, Axes, Scene

class GammaBetaFunctions(Scene):
    def construct(self):
        axes = Axes(x_range=[0, 1, .5], y_range=[0, 3, 1], axis_config={"include_numbers": True})
        curve = axes.plot(lambda t: t**1.5*(1-t)**2, x_range=[.001, .999], color=BLUE)
        self.play(Create(axes), Create(curve), Create(MathTex(r"B(x,y)=\\int_0^1 t^{x-1}(1-t)^{y-1}dt")))
        self.wait(2)


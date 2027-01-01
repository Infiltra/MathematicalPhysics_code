from manim import BLUE, Create, MathTex, Axes, Scene

class PdesOfMathematicalPhysics(Scene):
    def construct(self):
        axes = Axes(x_range=[.2, 3, 1], y_range=[0, 5, 1], axis_config={"include_numbers": True})
        curve = axes.plot(lambda r: 1/r, x_range=[.2, 3], color=BLUE)
        self.play(Create(axes), Create(curve), Create(MathTex(r"\\nabla^2(1/r)=0\\quad(r\\ne0)")))
        self.wait(2)

